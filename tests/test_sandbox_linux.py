"""The Linux sandbox's seccomp filter (market/sandbox.py), run in a small BPF interpreter so it is checked on any host.
The Linux sandbox as a whole runs the same tests as macOS's (test_sandbox.py, tests/blind/test_sandbox_blind.py) on a
Linux host."""

import errno
import json
import os
import re
import struct
import sys

import pytest

from market import sandbox

PID = 4242
CLONE_THREAD, CLONE_VM, SIGCHLD = 0x10000, 0x100, 17
RLIMIT_CPU, RLIMIT_NOFILE = 0, 7
ALLOW, KILL = 0x7FFF0000, 0x80000000
EPERM, ENOSYS = 0x00050000 | errno.EPERM, 0x00050000 | errno.ENOSYS
NR = {**sandbox._REFUSED_CALLS, "read": 0, "write": 1, "openat": 257, "mmap": 9, "clone": 56, "clone3": 435,
      "kill": 62, "tgkill": 234, "setrlimit": 160, "prlimit64": 302, "socketpair": 53, "getpid": 39,
      "landlock_restrict_self": 446, "fcntl": 72, "ioctl": 16}
AF_UNIX, SOCK_STREAM, SOCK_DGRAM, SOCK_CLOEXEC = 1, 1, 2, 0x80000
LD, RET, JEQ, JGE, JSET = 0x20, 0x06, 0x15, 0x35, 0x45  # the kernel's opcodes, not sandbox.py's


def verdict(name, *args, arch=sandbox._AUDIT_ARCH_X86_64, nr=None):
    """What the filter returns for one system call: struct seccomp_data, then classic BPF as the kernel runs it."""
    rows = sandbox._seccomp()
    words = [a & (2**64 - 1) for a in args] + [0] * (6 - len(args))
    data = struct.pack("<iIQ6Q", NR[name] if nr is None else nr, arch, 0, *words)
    pc, acc = 0, 0
    while True:
        code, jt, jf, k = rows[pc]
        k = PID if k == "pid" else k
        if code == LD:
            acc, pc = struct.unpack_from("<I", data, k)[0], pc + 1
        elif code == RET:
            return k
        else:
            taken = {JEQ: acc == k, JGE: acc >= k, JSET: bool(acc & k)}[code]
            pc += 1 + (jt if taken else jf)


def test_the_program_is_well_formed():
    rows = sandbox._seccomp()
    assert rows[-1][0] == sandbox._RET and len(rows) < 4096
    for i, (code, jt, jf, k) in enumerate(rows):
        struct.pack("<HBBI", code, jt, jf, PID if k == "pid" else k)  # fits the kernel's struct sock_filter
        if code not in (LD, RET):
            assert i + 1 + max(jt, jf) < len(rows)
    json.dumps(rows)  # travels to the runner as JSON


@pytest.mark.parametrize("name", sorted(sandbox._REFUSED_CALLS))
def test_refused_calls_fail_with_eperm(name):
    assert verdict(name) == EPERM


@pytest.mark.parametrize("name", ["read", "write", "openat", "mmap", "getpid", "landlock_restrict_self"])
def test_ordinary_calls_are_allowed(name):
    assert verdict(name) == ALLOW


def test_a_file_cannot_be_made_to_signal_another_process():
    F_GETFD, F_SETFD, F_GETFL, F_SETFL, F_DUPFD_CLOEXEC, F_SETOWN, F_SETOWN_EX = 1, 2, 3, 4, 1030, 8, 15
    for cmd in (F_GETFD, F_SETFD, F_GETFL, F_SETFL, F_DUPFD_CLOEXEC):  # what Python itself uses
        assert verdict("fcntl", 3, cmd, 0) == ALLOW
    for cmd in (F_SETOWN, F_SETOWN_EX, F_SETOWN + 2**32):
        assert verdict("fcntl", 3, cmd, 1) == EPERM
    TCGETS, FIONREAD, FIOSETOWN, SIOCSPGRP = 0x5401, 0x541B, 0x8901, 0x8902
    assert verdict("ioctl", 1, TCGETS, 0) == verdict("ioctl", 3, FIONREAD, 0) == ALLOW
    assert verdict("ioctl", 3, FIOSETOWN, 0) == verdict("ioctl", 3, SIOCSPGRP, 0) == EPERM


def test_file_flags_and_locks_cannot_be_set():
    assert verdict("ioctl", 3, 0x40086602, 0) == EPERM  # FS_IOC_SETFLAGS
    assert verdict("fcntl", 3, 6, 0) == verdict("fcntl", 3, 7, 0) == verdict("fcntl", 3, 37, 0) == EPERM


def test_only_stream_socket_pairs_are_allowed():
    assert verdict("socketpair", AF_UNIX, SOCK_STREAM, 0) == ALLOW
    assert verdict("socketpair", AF_UNIX, SOCK_STREAM | SOCK_CLOEXEC, 0) == ALLOW
    assert verdict("socketpair", AF_UNIX, SOCK_DGRAM, 0) == EPERM
    assert verdict("socketpair", AF_UNIX, SOCK_DGRAM | SOCK_CLOEXEC, 0) == EPERM
    assert verdict("socketpair", AF_UNIX, 5, 0) == EPERM  # SOCK_SEQPACKET


def test_threads_start_but_processes_do_not():
    assert verdict("clone", CLONE_VM | CLONE_THREAD | 0x3D0F00) == ALLOW  # glibc's pthread_create flags
    assert verdict("clone", SIGCHLD) == EPERM  # fork
    assert verdict("clone", CLONE_VM | 0x4000 | SIGCHLD) == EPERM  # posix_spawn's CLONE_VM | CLONE_VFORK
    assert verdict("clone3") == ENOSYS  # so glibc falls back to clone, whose flags the filter can read


def test_signals_reach_only_the_program_itself():
    assert verdict("kill", PID, 9) == ALLOW
    for pid in (1, PID + 1, 0, -1, -PID, PID + 2**32):
        assert verdict("kill", pid, 0) == EPERM, pid
    assert verdict("tgkill", PID, PID + 3, 6) == ALLOW
    assert verdict("tgkill", PID + 1, PID + 1, 6) == EPERM


def test_the_cpu_limit_can_be_read_but_not_changed():
    assert verdict("prlimit64", 0, RLIMIT_CPU, 0, 0x7FFF0000) == ALLOW
    assert verdict("prlimit64", PID, RLIMIT_CPU, 0, 0x7FFF0000) == ALLOW
    assert verdict("prlimit64", 0, RLIMIT_CPU, 0x7FFF0000, 0) == EPERM
    assert verdict("prlimit64", 0, RLIMIT_CPU, 2**40, 0) == EPERM
    assert verdict("prlimit64", 0, RLIMIT_NOFILE, 0x7FFF0000, 0) == ALLOW
    assert verdict("prlimit64", 0, RLIMIT_CPU + 2**32, 0x7FFF0000, 0) == EPERM  # the kernel reads 32 bits
    assert verdict("setrlimit", RLIMIT_CPU + 2**32, 0x7FFF0000) == EPERM
    assert verdict("prlimit64", PID + 1, RLIMIT_NOFILE, 0, 0x7FFF0000) == EPERM  # another process's limits
    assert verdict("setrlimit", RLIMIT_CPU, 0x7FFF0000) == EPERM
    assert verdict("setrlimit", RLIMIT_NOFILE, 0x7FFF0000) == ALLOW


def test_other_architectures_and_x32_calls_are_refused():
    assert verdict("read", arch=0x40000003) == KILL  # i386 through int 0x80
    assert verdict("read", nr=0x40000000) == EPERM
    assert verdict("read", nr=0x40000000 | 59) == EPERM


@pytest.mark.skipif(not os.path.exists("/usr/include/x86_64-linux-gnu/asm/unistd_64.h"), reason="no kernel headers")
def test_call_numbers_match_the_kernel_headers():
    with open("/usr/include/x86_64-linux-gnu/asm/unistd_64.h", encoding="ascii") as f:
        known = {m[1]: int(m[2]) for m in re.finditer(r"#define __NR_(\w+) (\d+)", f.read())}
    present = [name for name in NR if name in known]  # headers older than the newest calls lack a few
    assert len(present) >= len(NR) - 4
    assert {name: known[name] for name in present} == {name: NR[name] for name in present}


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="the Linux sandbox's policy")
def test_the_policy_reads_only_the_standard_library_and_the_libraries_it_loads():
    exe, policy = sandbox._interpreter()
    rules = json.loads(policy)
    assert rules["dirs"] == [os.path.realpath(__import__("sysconfig").get_path("stdlib"))]
    assert rules["rw"] == ["/dev/null"]
    assert any(os.path.basename(f).startswith("libc.so") for f in rules["files"])
    assert not any("site-packages" in f or f.startswith(os.path.expanduser("~") + "/.venv") for f in rules["files"])


def test_the_linux_runner_compiles_and_reads_its_policy_before_anything_else():
    compile(sandbox._LINUX_RUNNER, "<runner>", "exec")
    before_started = sandbox._LINUX_RUNNER.split('os.write(1, b"\\0")')[0]
    for step in ("setrlimit", "call(446", "prctl(22"):  # CPU limit, Landlock, seccomp: all before the started byte
        assert step in before_started
