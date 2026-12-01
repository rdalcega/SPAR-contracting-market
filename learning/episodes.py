"""Running the episodes of a generation, each with its firms' instructions, and a run's spend across invocations.

Each episode gets a run name of its own (`s<seed>_p<play>`) inside the generation's folder, so `hook` can give it
its own instructions while episodes run at the same time. Episodes run through the market's own `run_episode`,
which also resumes an episode from its checkpoint and leaves an episode that is already ok as it is.

An episode that does not end ok is run again (from its checkpoint) up to `retries` times. One stopped by the cost
cap is not retried. Episodes still not ok are returned to the caller, which decides whether their seeds can be
dropped. A `limiter` (a semaphore shared by every run in one process, learning/launch.py) caps the episodes running
at once across runs.
"""

import contextlib
import json
import os
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

from market import config, models, run, sandbox

from . import hook


def episode_name(seed, play):
    return f"s{seed}_p{play}"


def episode_folder(out_dir, seed, play):
    return os.path.join(out_dir, episode_name(seed, play), f"seed_{seed}")


class CostCapReached(RuntimeError):
    pass


def run_plays(market_raw, jobs, out_dir, parallel, tracker, retries=2, limiter=None, say=print):
    """jobs: [(seed, play, {firm: instruction text})]. Runs every episode not already ok, each failed one again up
    to `retries` times. Returns {(seed, play): (status, error)} for the episodes still not ok (empty when all are).
    Raises CostCapReached when the cost cap stopped an episode."""
    refused = sandbox.host_check()
    if refused:
        raise RuntimeError(refused)
    hook.install()
    gate = limiter or contextlib.nullcontext()

    def one(seed, play, instructions):
        name = episode_name(seed, play)
        cfg = config.resolve({**market_raw, "name": name, "seeds": [seed], "output_dir": out_dir})
        folder = episode_folder(out_dir, seed, play)
        if run.read_summary(folder).get("status") == "ok":
            return seed, play, {"status": "ok"}
        with gate:
            hook.register(out_dir, name, instructions)
            try:
                return seed, play, run.run_episode(cfg, seed, folder, tracker)
            finally:
                hook.unregister(out_dir, name)

    pending, failed = list(jobs), {}
    for attempt in range(retries + 1):
        failed = {}
        with ThreadPoolExecutor(parallel) as pool:
            for future in as_completed([pool.submit(one, *job) for job in pending]):
                seed, play, summary = future.result()
                if summary.get("status") != "ok":
                    failed[(seed, play)] = (summary.get("status"), summary.get("error"))
        stopped = [k for k, (status, _) in failed.items() if status == "aborted_cost_cap"]
        if stopped:
            raise CostCapReached(f"the cost cap stopped episodes {sorted(stopped)}: {failed[stopped[0]][1]}")
        if not failed:
            break
        if attempt < retries:
            say(f"{out_dir}: {len(failed)} episode(s) not ok, retry {attempt + 1} of {retries}: "
                + ", ".join(f"{episode_name(*k)} ({status})" for k, (status, _) in sorted(failed.items())))
        pending = [job for job in jobs if (job[0], job[1]) in failed]
    return failed


class RunTracker(models.CostTracker):
    """The market's cost tracker, holding a run's spend across invocations: it starts from the total saved in
    `path` and saves the new total after every charge, so a resumed run keeps counting against the same cap."""

    def __init__(self, cap, path):
        super().__init__(cap)
        self.path = path
        self.total = read_spend(path)
        self._save_lock = threading.Lock()

    def add(self, dollars, known=True):
        super().add(dollars, known)
        with self._save_lock:
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump({"dollars": self.total, "unknown_cost_replies": self.unknown}, f)
            os.replace(tmp, self.path)


def read_spend(path):
    if not os.path.exists(path):
        return 0.0
    with open(path, encoding="utf-8") as f:
        return float(json.load(f)["dollars"])
