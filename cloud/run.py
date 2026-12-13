"""One learning run on the experiment VM, as the supervisor starts it (cloud/supervisor.py):

    python -m cloud.run SPEC.yaml --parallel-file FILE --outcome FILE [--slots N --slots-dir DIR]

It is learning/loop.py's run_loop with three additions:
- the episodes running at once are capped by the number in --parallel-file, read again while the run goes on, so the
  supervisor can lower or raise it without stopping the run (episodes already running finish; the spec's own
  `parallel` stays the most it can reach). It is passed as run_loop's `limiter`, the argument through which
  learning/launch.py shares a semaphore between runs, so the run plays exactly what it would under learning.loop;
- with --slots, at most N agents' programs run at once across every run process of the VM (HostSlots): a program
  waits for a free slot before the sandbox starts it and its clocks, so a busy host cannot push a program past its
  wall-time limit and change its result. The wait changes when a program starts, never what it does or reads;
- SIGTERM pauses the run as an operator pause (learning.episodes.pause_all; outcome "operator", exit 7): every
  episode stops at its last completed day, as in an outage pause, and the same command resumes it.

The process ends with a status the supervisor acts on (EXIT), and writes --outcome as JSON: {"outcome": its name,
"error": the stop's text}. Every start appends the code's commit to the run's CODE.txt, so a run's code is on record.
"""

import argparse
import contextlib
import fcntl
import json
import os
import random
import signal
import subprocess
import sys
import threading
import time

import yaml

from learning.episodes import CostCapReached, NeedsPerson, Paused, pause_all, pause_kind
from learning.loop import NotOk, run_loop
from market import models, sandbox

EXIT = {"done": 0, "error": 1, "outage": 3, "needs_person": 4, "cost_cap": 5, "not_ok": 6, "operator": 7, "busy": 8}


class FileLimiter:
    """At most the number in `path` of episodes at once (at least 1), read again every `poll` seconds while an
    episode waits, so a change takes effect without a restart. An unreadable file keeps the last number read."""

    def __init__(self, path, poll=5.0):
        self.path, self.poll, self.active = path, poll, 0
        self.cond = threading.Condition()
        self.last = self._read()
        if self.last is None:
            raise ValueError(f"{path} holds no number of episodes")

    def _read(self):
        try:
            with open(self.path, encoding="utf-8") as f:
                return max(1, int(f.read().strip()))
        except (OSError, ValueError):
            return None

    def cap(self):
        self.last = self._read() or self.last
        return self.last

    def __enter__(self):
        with self.cond:
            while self.active >= self.cap():
                self.cond.wait(self.poll)
            self.active += 1

    def __exit__(self, *exc):
        with self.cond:
            self.active -= 1
            self.cond.notify_all()


def outcome(error):
    """The name in EXIT of how run_loop ended: None (it finished) or the exception it raised."""
    if error is None:
        return "done"
    if isinstance(error, Paused):
        return pause_kind(error) or "outage"
    if isinstance(error, NeedsPerson):
        return "needs_person"
    if isinstance(error, NotOk):
        return "not_ok"
    if isinstance(error, (CostCapReached, models.CostCapReached)):
        return "cost_cap"
    if isinstance(error, RuntimeError) and "is in use by another process" in str(error):
        return "busy"
    return "error"


def _commit():
    try:
        done = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, timeout=30)
        return done.stdout.strip() or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


class HostSlots:
    """At most `n` holders at once across processes: one lock file per slot in `folder` (flock, released when its
    file is closed, so a process that dies frees its slot)."""

    def __init__(self, folder, n, poll_s=0.05):
        os.makedirs(folder, exist_ok=True)
        self.paths, self.poll_s = [os.path.join(folder, f"slot{i}.lock") for i in range(n)], poll_s

    @contextlib.contextmanager
    def held(self):
        while True:
            for path in random.sample(self.paths, len(self.paths)):
                fd = os.open(path, os.O_RDWR | os.O_CREAT | os.O_CLOEXEC, 0o644)
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    os.close(fd)
                    continue
                try:
                    yield
                finally:
                    os.close(fd)
                return
            time.sleep(self.poll_s)

    def wrap(self, run_program):
        def run(code, compute):
            with self.held():
                return run_program(code, compute)
        return run


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m cloud.run")
    parser.add_argument("spec")
    parser.add_argument("--parallel-file", required=True)
    parser.add_argument("--outcome", required=True)
    parser.add_argument("--slots", type=int)
    parser.add_argument("--slots-dir")
    args = parser.parse_args(argv)
    if args.slots:  # market/run.py looks sandbox.run_program up at each episode's start
        sandbox.run_program = HostSlots(args.slots_dir, args.slots).wrap(sandbox.run_program)
    with open(args.spec, encoding="utf-8") as f:
        spec = yaml.safe_load(f)
    folder = os.path.join(spec["out"], spec["name"])
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "CODE.txt"), "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} started with commit {_commit()}\n")
    # In a thread: the handler runs between the main thread's bytecodes, maybe while it holds a tracker's lock.
    signal.signal(signal.SIGTERM, lambda *_: threading.Thread(
        target=pause_all, args=("stopped by the supervisor (SIGTERM)",), daemon=True).start())
    error = None
    try:
        run_loop(spec, limiter=FileLimiter(args.parallel_file))
    except Exception as e:  # recorded in the run's ALERTS.txt by run_loop
        error = e
    name = outcome(error)
    with open(args.outcome, "w", encoding="utf-8") as f:
        json.dump({"outcome": name, "error": None if error is None else f"{type(error).__name__}: {error}"}, f)
    if name == "busy":
        with open(os.path.join(folder, "CODE.txt"), "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} that start found the run in use by another process: "
                    f"it played nothing\n")
    print(f"{spec['name']}: {name}" + ("" if error is None else f": {error}"), flush=True)
    return EXIT[name]


if __name__ == "__main__":
    sys.exit(main())
