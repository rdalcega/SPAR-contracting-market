"""Running a participant's program (spec/turns.md, "6. Running a program").

Each program runs in a fresh interpreter. On macOS it runs under sandbox-exec with a deny-by-default profile. On Linux
(x86_64) the interpreter isolates itself before it reads the program, which 6.1 allows ("a namespace sandbox with a
seccomp filter can give the same isolation"):
- Landlock (kernel ABI 3 or later) allows reading only the interpreter's standard library, the files of the shared
  libraries it loads, the random devices and /dev/null (which it may also write), and listing the empty working
  directory; any other file or folder gives PermissionError, as sandbox-exec does, and TCP is refused. The standard
  library's folder can be listed, and so can its site-packages under it: the host is refused while that site-packages
  holds anything but its README, so no third-party package is importable (host_check);
- a seccomp filter makes fork, exec, sockets (but stream socket pairs), io_uring, namespaces, tracing, SysV and POSIX
  IPC, signals to any other process (directly, or through a file's signal owner), memory files, file locks, inotify,
  and metadata changes or extended-attribute reads fail with PermissionError, lets threads start, and keeps the
  program from raising its own CPU limit; open files are capped at 32, as the reference does (6.1's example);
- the CPU limit is a soft limit with no hard ceiling, so a program that ignores SIGXCPU runs on to its wall time, as
  on macOS; resident memory is read from /proc.
"""

import collections
import ctypes
import errno
import functools
import glob
import json
import os
import re
import select
import signal
import struct
import subprocess
import sys
import sysconfig
import tempfile
import time

from .config import DEFAULTS
from .fmt import INT, unit

Result = collections.namedtuple("Result", "status exit_code wall_s output")

_SANDBOX = "/usr/bin/sandbox-exec"
_STARTED = b"\0"
_RUNNER = """\
import os, resource, sys
os.write(1, b"\\0")
resource.setrlimit(resource.RLIMIT_CPU, (min(int(sys.argv[1]), resource.RLIM_INFINITY),) * 2)
code = sys.stdin.buffer.read()
sys.stdin.close()
os.close(0)
try:
    exec(compile(code, "<program>", "exec"), {"__name__": "__main__"})
except SystemExit:
    raise
except BaseException as error:
    error.__traceback__ = error.__traceback__.tb_next
    sys.excepthook(type(error), error, error.__traceback__)
    raise SystemExit(1)
"""
_LINUX = sys.platform.startswith("linux")
# Linux sends SIGXCPU when its tick-sampled CPU clock reaches the limit, then reports the program's CPU time measured
# precisely, which can be lower: on the experiment VM up to 1.3 ms alone and 10.5 ms with 128 busy threads on its 16
# cores. Within 0.1 s of the limit is the limit (SPEC_QUESTIONS Q122). macOS is exact.
_CPU_SLACK_S = 0.1 if _LINUX else 0.0
_LINUX_RUNNER = """\
import sys
before = set(sys.modules)
import ctypes, json, os, resource, struct
cpu, policy = int(sys.argv[1]), json.loads(sys.argv[2])
hard = resource.getrlimit(resource.RLIMIT_CPU)[1]
infinite = resource.RLIM_INFINITY
resource.setrlimit(resource.RLIMIT_CPU, (infinite if cpu >= 2**63 - 1 else cpu if hard == infinite else min(cpu, hard), hard))
resource.setrlimit(resource.RLIMIT_NOFILE, (32, 32))
libc = ctypes.CDLL(None, use_errno=True)
libc.syscall.restype = ctypes.c_long
def call(*args):
    done = libc.syscall(*(ctypes.c_long(a) if isinstance(a, int) else a for a in args))
    if done < 0:
        raise OSError(ctypes.get_errno(), "isolation syscall %d failed" % args[0])
    return done
abi = call(444, None, 0, 1)
if abi < 3:
    raise OSError("Landlock ABI %d is too old: 3 or later is needed" % abi)
fs = (1 << 15) - 1 | (1 << 15 if abi >= 5 else 0)
attr = struct.pack("<QQQ", fs, 3, 3) if abi >= 6 else struct.pack("<QQ", fs, 3) if abi >= 4 else struct.pack("<Q", fs)
ruleset = call(444, ctypes.create_string_buffer(attr, len(attr)), len(attr), 0)
def allow(path, access):
    fd = os.open(path, os.O_PATH | os.O_CLOEXEC)
    try:
        call(445, ruleset, 1, ctypes.create_string_buffer(struct.pack("<Qi", access, fd), 12), 0)
    finally:
        os.close(fd)
for path in policy["dirs"]:
    allow(path, 4 | 8)
for path in policy["files"]:
    allow(path, 4)
for path in policy["list"]:
    allow(path, 8)
for path in policy["rw"]:
    allow(path, 2 | 4 | 1 << 14)
if libc.prctl(38, 1, 0, 0, 0):
    raise OSError(ctypes.get_errno(), "no_new_privs failed")
call(446, ruleset, 0)
os.close(ruleset)
code = b"".join(struct.pack("<HBBI", c, t, f, os.getpid() if k == "pid" else k) for c, t, f, k in policy["seccomp"])
class Program(ctypes.Structure):
    _fields_ = [("len", ctypes.c_ushort), ("filter", ctypes.c_void_p)]
text = ctypes.create_string_buffer(code, len(code))
if libc.prctl(22, 2, ctypes.byref(Program(len(code) // 8, ctypes.addressof(text))), 0, 0):
    raise OSError(ctypes.get_errno(), "seccomp failed")
for name in set(sys.modules) - before - {"resource"}:  # as the macOS runner leaves them
    del sys.modules[name]
os.environ.clear()  # started with none: what is here the interpreter added (LC_CTYPE, its C locale coercion)
os.write(1, b"\\0")
code = sys.stdin.buffer.read()
sys.stdin.close()
os.close(0)
try:
    exec(compile(code, "<program>", "exec"), {"__name__": "__main__"})
except SystemExit:
    raise
except BaseException as error:
    error.__traceback__ = error.__traceback__.tb_next
    sys.excepthook(type(error), error, error.__traceback__)
    raise SystemExit(1)
"""
# x86_64 system call numbers the filter refuses with EPERM: processes and programs, sockets, io_uring (which would get
# round the socket rule), namespaces and mounts, tracing and other processes' memory, kernel keys, BPF and perf,
# SysV and POSIX IPC (programs must not reach one another), scheduling and I/O priority of other processes, and what
# Landlock does not cover: metadata changes (modes, owners, times, extended attributes; the program runs as the user
# that owns the market's files, so a chmod could otherwise break them), extended attributes read from any file,
# watching folders (inotify), file locks and flushing the disks (they reach other processes), and memory files
# (memfd: memory the resident-set measure does not see, so memory_limit would not stop it).
_REFUSED_CALLS = {
    "fork": 57, "vfork": 58, "execve": 59, "execveat": 322, "socket": 41, "io_uring_setup": 425,
    "io_uring_enter": 426, "io_uring_register": 427, "unshare": 272, "setns": 308, "mount": 165, "umount2": 166,
    "pivot_root": 155, "chroot": 161, "open_tree": 428, "move_mount": 429, "fsopen": 430, "fsconfig": 431,
    "fsmount": 432, "fspick": 433, "mount_setattr": 442, "ptrace": 101, "process_vm_readv": 310,
    "process_vm_writev": 311, "kcmp": 312, "tkill": 200, "rt_sigqueueinfo": 129, "rt_tgsigqueueinfo": 297,
    "pidfd_open": 434, "pidfd_send_signal": 424, "pidfd_getfd": 438, "keyctl": 250, "add_key": 248,
    "request_key": 249, "bpf": 321, "perf_event_open": 298, "userfaultfd": 323, "name_to_handle_at": 303,
    "open_by_handle_at": 304, "shmget": 29, "shmat": 30, "shmctl": 31, "semget": 64, "semop": 65, "semctl": 66,
    "semtimedop": 220, "msgget": 68, "msgsnd": 69, "msgrcv": 70, "msgctl": 71, "mq_open": 240, "mq_unlink": 241,
    "mq_timedsend": 242, "mq_timedreceive": 243, "mq_notify": 244, "mq_getsetattr": 245, "setpriority": 141,
    "sched_setparam": 142, "sched_setscheduler": 144, "sched_setaffinity": 203, "sched_setattr": 314,
    "ioprio_set": 251, "migrate_pages": 256, "move_pages": 279, "fanotify_init": 300,
    "chmod": 90, "fchmod": 91, "fchmodat": 268, "fchmodat2": 452, "chown": 92, "fchown": 93, "lchown": 94,
    "fchownat": 260, "utime": 132, "utimes": 235, "futimesat": 261, "utimensat": 280, "setxattr": 188,
    "lsetxattr": 189, "fsetxattr": 190, "removexattr": 197, "lremovexattr": 198, "fremovexattr": 199,
    "setxattrat": 463, "removexattrat": 466, "getxattr": 191, "lgetxattr": 192, "fgetxattr": 193,
    "listxattr": 194, "llistxattr": 195, "flistxattr": 196, "getxattrat": 464, "listxattrat": 465,
    "inotify_init": 253, "inotify_add_watch": 254, "inotify_init1": 294, "flock": 73, "sync": 162, "syncfs": 306,
    "memfd_create": 319, "memfd_secret": 447,
}
# fcntl commands refused: owning a file's signals (F_SETOWN, F_SETOWN_EX: the kernel would signal any process of the
# same user, with no kill call to filter), leases and folder notices (F_SETLEASE, F_NOTIFY), and locks (F_SETLK,
# F_SETLKW, F_OFD_SETLK, F_OFD_SETLKW).
_REFUSED_FCNTL = (8, 15, 1024, 1026, 6, 7, 37, 38)
# ioctl requests refused: the same signal owner (FIOSETOWN, SIOCSPGRP) and file flags (FS_IOC_SETFLAGS, its 32-bit
# form, FS_IOC_FSSETXATTR), which a read-only descriptor of a file the user owns would allow.
_REFUSED_IOCTL = (0x8901, 0x8902, 0x40086602, 0x40046602, 0x401C5820)
# socketpair types allowed: SOCK_STREAM, alone or with SOCK_NONBLOCK and SOCK_CLOEXEC (asyncio's wakeup pair). A
# datagram pair could send to any named or abstract unix socket on the host.
_STREAM_PAIRS = (1, 1 | 0x800, 1 | 0x80000, 1 | 0x80800)
_AUDIT_ARCH_X86_64 = 0xC000003E
_ALLOW, _KILL = 0x7FFF0000, 0x80000000
_EPERM, _ENOSYS = 0x00050000 | errno.EPERM, 0x00050000 | errno.ENOSYS
_LD, _JEQ, _JGE, _JSET, _RET = 0x20, 0x15, 0x35, 0x45, 0x06  # BPF_LD|W|ABS, BPF_JMP|{JEQ,JGE,JSET}|K, BPF_RET|K


def _arg(i, high=False):
    """The offset of system call argument i's low (or high) 32 bits in struct seccomp_data (little-endian)."""
    return 16 + 8 * i + (4 if high else 0)


def _assemble(lines):
    """A classic BPF program from (label, code, k, true, false) lines: true and false name the label to jump to
    (None: the next line). Returns [code, jt, jf, k] rows; k may be "pid", which the runner fills in."""
    where = {line[0]: i for i, line in enumerate(lines) if line[0]}
    rows = []
    for i, (_, code, k, true, false) in enumerate(lines):
        jumps = [0 if to is None else where[to] - i - 1 for to in (true, false)]
        if not all(0 <= j < 256 for j in jumps):
            raise ValueError(f"line {i}: a jump out of reach")
        rows.append([code, jumps[0], jumps[1], k])
    return rows


def _seccomp():
    """The filter of the Linux runner (module docstring), for x86_64."""
    ret = lambda action: (None, _RET, action, None, None)  # noqa: E731
    lines = [(None, _LD, 4, None, None), (None, _JEQ, _AUDIT_ARCH_X86_64, "native", None), ret(_KILL),
             ("native", _LD, 0, None, None), (None, _JGE, 0x40000000, "eperm", None)]  # x32 calls: refused
    for name, nr in sorted(_REFUSED_CALLS.items()):
        lines.append((None, _JEQ, nr, "eperm", None))
    lines += [
        (None, _JEQ, 435, "enosys", None),  # clone3: glibc falls back to clone, checked here
        (None, _JEQ, 56, "clone", None),
        (None, _JEQ, 62, "to_self", None),  # kill(pid, sig)
        (None, _JEQ, 234, "to_self", None),  # tgkill(tgid, tid, sig)
        (None, _JEQ, 160, "setrlimit", None),
        (None, _JEQ, 302, "prlimit", None),
        (None, _JEQ, 72, "fcntl", None),
        (None, _JEQ, 16, "ioctl", None),
        (None, _JEQ, 53, "socketpair", None),
        ret(_ALLOW),
        ("fcntl", _LD, _arg(1), None, None),  # commands and requests are 32-bit to the kernel
        *[(None, _JEQ, cmd, "eperm", None) for cmd in _REFUSED_FCNTL], ret(_ALLOW),
        ("ioctl", _LD, _arg(1), None, None),
        *[(None, _JEQ, req, "eperm", None) for req in _REFUSED_IOCTL], ret(_ALLOW),
        ("socketpair", _LD, _arg(1), None, None),
        *[(None, _JEQ, kind, "allow", None) for kind in _STREAM_PAIRS], ret(_EPERM),
        ("clone", _LD, _arg(0), None, None), (None, _JSET, 0x10000, "allow", "eperm"),  # CLONE_THREAD only
        ("to_self", _LD, _arg(0, True), None, None), (None, _JEQ, 0, None, "eperm"),
        (None, _LD, _arg(0), None, None), (None, _JEQ, "pid", "allow", "eperm"),
        # the resource is an unsigned int to the kernel: only its low 32 bits count
        ("setrlimit", _LD, _arg(0), None, None), (None, _JEQ, 0, "eperm", "allow"),  # RLIMIT_CPU
        ("prlimit", _LD, _arg(0, True), None, None), (None, _JEQ, 0, None, "eperm"),  # pid: 0 or its own
        (None, _LD, _arg(0), None, None), (None, _JEQ, 0, "resource", None), (None, _JEQ, "pid", "resource", "eperm"),
        ("resource", _LD, _arg(1), None, None), (None, _JEQ, 0, None, "allow"),  # RLIMIT_CPU: read, never set
        (None, _LD, _arg(2), None, None), (None, _JEQ, 0, None, "eperm"),
        (None, _LD, _arg(2, True), None, None), (None, _JEQ, 0, "allow", "eperm"),
        ("allow", _RET, _ALLOW, None, None),
        ("eperm", _RET, _EPERM, None, None),  # BPF jumps only forward: the shared returns come last
        ("enosys", _RET, _ENOSYS, None, None),
    ]
    return _assemble(lines)


_HOST_CHECK = """\
import os
try:
    os.listdir({home!r})
    print("a program can read the home directory")
except PermissionError:
    print("isolated")
"""
_libc = ctypes.CDLL(None, use_errno=True)


def _above(path):
    """The folders above a path, up to the root."""
    while path != "/":
        path = os.path.dirname(path)
        yield path


def _libraries(folder):
    """The dynamic libraries on disk that the extension modules in a folder name, and those these name."""
    found, files = set(), glob.glob(os.path.join(folder, "*.so"))
    while files:
        with open(files.pop(), "rb") as f:
            for name in map(os.fsdecode, re.findall(rb"(/[^\0]*\.dylib)\0", f.read())):
                if name not in found and os.path.isfile(name):
                    found.add(name)
                    files.append(name)
    return found


def _literals(paths):
    """Paths as the literal filters of a profile."""
    return " ".join(f"(literal {json.dumps(p, ensure_ascii=False)})" for p in sorted(paths))


def _interpreter():
    """The real interpreter behind sys.executable, and its isolation of 6.1 less the working directory: a
    sandbox-exec profile (macOS) or the Linux runner's policy as JSON."""
    return _linux_policy() if _LINUX else _macos_profile()


def _needed(files):
    """The shared libraries the dynamic loader resolves for these ELF files (ldd), as the paths it opens and the
    files they lead to."""
    found = set()
    for path in files:
        done = subprocess.run(["ldd", path], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=60)
        for m in re.finditer(r"=> (/\S+)|^\s*(/\S+) \(", done.stdout, re.M):
            name = m[1] or m[2]
            if os.path.isfile(name):
                found |= {name, os.path.realpath(name)}
    return found


@functools.cache
def _linux_policy():
    """The Linux runner's policy (module docstring): what it may read, list and write, and its seccomp filter. Raises
    RuntimeError on a host it cannot isolate programs on: not x86_64, or a site-packages holding packages."""
    if os.uname().machine != "x86_64":
        raise RuntimeError(f"the Linux sandbox supports x86_64 only, not {os.uname().machine}")
    stdlib = os.path.realpath(sysconfig.get_path("stdlib"))  # the base installation's, also from a virtual env
    site = os.path.join(stdlib, "site-packages")
    extra = [n for n in (os.listdir(site) if os.path.isdir(site) else []) if n != "README.txt"]
    if extra:
        raise RuntimeError(f"{site} holds {', '.join(sorted(extra)[:5])}: a program could import it; empty it")
    exe = os.path.realpath(sys.executable)
    elves = [exe, *glob.glob(os.path.join(sysconfig.get_config_var("DESTSHARED"), "*.so"))]
    shared = os.path.join(sysconfig.get_config_var("LIBDIR") or "", sysconfig.get_config_var("LDLIBRARY") or "")
    if sysconfig.get_config_var("Py_ENABLE_SHARED") and os.path.isfile(shared):
        elves.append(os.path.realpath(shared))
    files = sorted(_needed(elves) | {p for p in ("/etc/ld.so.cache", "/dev/random", "/dev/urandom")
                                     if os.path.exists(p)})
    return exe, json.dumps({"dirs": [stdlib], "files": files, "rw": ["/dev/null"], "seccomp": _seccomp()})


@functools.cache
def _macos_profile():
    """The real interpreter behind sys.executable, and the profile of 6.1 for it less the working directory.

    A program may read the installation (but no site-packages), the system libraries and the libraries the
    extension modules load, and look at the folders and links on the way to them, which the loader resolves.
    """
    install = os.path.realpath(sys.base_prefix)
    named = _libraries(sysconfig.get_config_var("DESTSHARED"))
    real = {os.path.realpath(p) for p in named}
    steps = {q for p in {install} | named | real for q in (p, *_above(p))}
    seen = {os.path.join(os.path.realpath(os.path.dirname(q)), os.path.basename(q)) for q in steps}
    root = json.dumps(install, ensure_ascii=False)
    return os.path.realpath(sys.executable), f"""(version 1)
(deny default)
(allow process-exec (subpath {root}))
(allow file-read* (subpath {root}) (subpath "/usr/lib") (subpath "/System/Library") {_literals(real)})
(deny file-read* (regex #"/site-packages(/|$)"))
(allow file-read-data (literal "/"))
(allow file-read-metadata {_literals(seen)})
(allow file-read* (literal "/dev/random") (literal "/dev/urandom") (literal "/dev/null"))
(allow file-write-data (literal "/dev/null"))
"""


def _memory(pid):
    """The physical memory a process holds, in bytes (6.3): 0 once it is ending, None when it cannot be read.

    On macOS it is the kernel's physical footprint (rusage_info_v0), which keeps counting pages it has compressed; on
    Linux its resident set (/proc/PID/statm).
    """
    if _LINUX:
        try:
            with open(f"/proc/{pid}/statm", encoding="ascii") as f:
                return int(f.read().split()[1]) * os.sysconf("SC_PAGE_SIZE")
        except FileNotFoundError:
            return 0
        except (OSError, ValueError, IndexError):
            return None
    info = ctypes.create_string_buffer(96)
    if _libc.proc_pid_rusage(pid, 0, info) == 0:
        return struct.unpack_from("Q", info, 72)[0]
    return 0 if ctypes.get_errno() == errno.ESRCH else None


def run_program(code, compute):
    """Run a program isolated under the limits of the compute block: its status and output text (6.1 to 6.4)."""
    if not code.strip():
        return Result("refused", None, 0.0, "(program not run: no program given)")
    if len(code) > compute["code_chars"]:
        reason = f"program too long ({INT(len(code))} characters; the limit is {INT(compute['code_chars'])})"
        return Result("refused", None, 0.0, f"(program not run: {reason})")
    exe, policy = _interpreter()
    limit = compute["output_kb"] * 1024
    out, reading, stop = bytearray(), True, None
    flags = [exe, "-I", "-S", "-B", "-u", "-X", "utf8", "-c"]
    with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryFile() as source:
        source.write(code.encode("utf-8", "replace"))
        source.seek(0)
        folder = os.path.realpath(folder)
        if _LINUX:
            try:
                rules = {**json.loads(policy), "list": [folder]}
            except (ValueError, TypeError):
                rules = policy  # not a policy: the runner refuses it, and the program is not run
            command = [*flags, _LINUX_RUNNER, str(compute["cpu_s"]), json.dumps(rules)]
        else:
            profile = policy + f"(allow file-read* {_literals([folder])})\n"
            command = [_SANDBOX, "-p", profile, *flags, _RUNNER, str(compute["cpu_s"])]
        start = time.monotonic()
        proc = subprocess.Popen(
            command, cwd=folder, env={}, stdin=source, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        try:
            fd = proc.stdout.fileno()
            poller = select.poll()  # not select.select, which takes no descriptor numbered 1024 or more
            poller.register(fd, select.POLLIN)
            while True:
                if not reading:
                    time.sleep(0.002)
                elif poller.poll(2):
                    chunk = os.read(fd, 65536)
                    out += chunk
                    reading = bool(chunk)
                ended, state, usage = os.wait4(proc.pid, os.WNOHANG)
                if ended:
                    break
                memory = _memory(proc.pid)
                if time.monotonic() - start > compute["wall_s"]:
                    stop = "timeout"
                elif memory is None:
                    stop = "memory_unknown"
                elif memory > compute["memory_mb"] * 2**20:
                    stop = "memory_limit"
                elif len(out) - len(_STARTED) > limit:
                    stop = "output_limit"
                if stop:
                    os.kill(proc.pid, signal.SIGKILL)
                    _, state, usage = os.wait4(proc.pid, 0)
                    break
            proc.returncode = exit_code = os.waitstatus_to_exitcode(state)
            wall = time.monotonic() - start
            while reading and (chunk := os.read(fd, 65536)):
                out += chunk
        finally:
            if proc.returncode is None:
                proc.kill()
                proc.wait()
            proc.stdout.close()
    if not stop and not out.startswith(_STARTED):
        raise RuntimeError(f"a program could not be run isolated: exit code {exit_code}, output {bytes(out)!r}")
    out = out.removeprefix(_STARTED)
    if stop:
        status = stop
    elif exit_code == -signal.SIGXCPU and usage.ru_utime + usage.ru_stime >= compute["cpu_s"] - _CPU_SLACK_S:
        status = "cpu_limit"
    elif len(out) > limit:
        status = "output_limit"
    elif exit_code < 0:
        status = "killed"
    else:
        status = "error" if exit_code else "ok"
    notes = {
        "error": f"(exit code {INT(exit_code)})",
        "timeout": f"(stopped: the program ran past {unit(INT(compute['wall_s']), 'second')})",
        "cpu_limit": f"(stopped: the program used more than {unit(INT(compute['cpu_s']), 'second')} of CPU time)",
        "memory_limit": f"(stopped: the program used more than {INT(compute['memory_mb'])} MB of memory)",
        "output_limit": f"(stopped: the program wrote more than {INT(compute['output_kb'])} KB)",
        "memory_unknown": "(stopped: the program's memory use could not be measured)",
        "killed": "(stopped: the program was killed)",
    }
    kept = out[:limit].decode("utf-8", "replace")
    text = kept[: compute["output_chars"]].rstrip("\n") or "(no output)"
    if len(kept) > compute["output_chars"]:
        text += f"\n(output cut at {unit(INT(compute['output_chars']), 'character')})"
    if status in notes:
        text += "\n" + notes[status]
    if "ModuleNotFoundError" in text:
        text += (
            "\n(Only the Python standard library is installed here: math, statistics, random, itertools, fractions"
            " and the rest are available; numpy, scipy, pandas and other packages are not.)"
        )
    return Result(status, exit_code, wall, text)


def host_check():
    """None if this host runs programs with the isolation of 6.1, else an error text (running.md 2, step 1)."""
    try:
        output = run_program(_HOST_CHECK.format(home=os.path.expanduser("~")), DEFAULTS["compute"]).output
    except Exception as error:
        output = str(error)
    if output != "isolated":
        return f"programs cannot be run isolated on this host: {output}"
