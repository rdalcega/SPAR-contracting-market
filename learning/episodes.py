"""Running the episodes of a generation, each with its firms' instructions, and a run's spend across invocations.

Each episode gets a run name of its own (`s<seed>_p<play>`) inside the generation's folder, so `hook` can give it
its own instructions while episodes run at the same time. Episodes run through the market's own `run_episode`,
which also resumes an episode from its checkpoint and leaves an episode that is already ok as it is.

An episode that does not end ok is run again (from its checkpoint) up to `retries` times. One stopped by the cost
cap is not retried. An episode whose play a provider failure touched (`connection_lost`: the laptop asleep or
offline, the endpoint down) is never used: it is moved to `<out_dir>/_set_aside/` and played again from the start,
also within `retries`, so no result mixes such episodes with clean ones. Episodes still not ok are returned to the
caller, which decides whether their seeds can be dropped. A `limiter` (a semaphore shared by every run in one process, learning/launch.py) caps the episodes running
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


SET_ASIDE = "_set_aside"
_NOT_PROVIDER = ("empty reply", "finish reason")  # summary failures that are the model's, not the connection's


def connection_lost(folder):
    """Whether a provider failure touched the episode's play: a turn lost to a failed model call, or a summarizer
    call that failed at the provider."""
    path = os.path.join(folder, "log.jsonl")
    if not os.path.exists(path):
        return False
    with open(path, encoding="ascii") as f:
        for line in f:
            if '"lost_turn"' not in line and '"summary_failed"' not in line:
                continue
            r = json.loads(line)
            if r["type"] == "lost_turn" and r.get("reason") == "failed model call":
                return True
            if r["type"] == "summary_failed" and not str(r.get("error") or "").startswith(_NOT_PROVIDER):
                return True
    return False


def set_aside(out_dir, seed, play):
    """Move an episode's folder to `<out_dir>/_set_aside/<name>.<k>` (k = 1, 2, ...); returns the new path."""
    name = episode_name(seed, play)
    os.makedirs(os.path.join(out_dir, SET_ASIDE), exist_ok=True)
    k = 1
    while os.path.exists(os.path.join(out_dir, SET_ASIDE, f"{name}.{k}")):
        k += 1
    dest = os.path.join(out_dir, SET_ASIDE, f"{name}.{k}")
    os.replace(os.path.join(out_dir, name), dest)
    return dest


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
        if connection_lost(folder):
            say(f"{name}: a provider failure touched its play; set aside to {set_aside(out_dir, seed, play)}")
        if run.read_summary(folder).get("status") == "ok":
            return seed, play, {"status": "ok"}
        with gate:
            hook.register(out_dir, name, instructions)
            try:
                summary = run.run_episode(cfg, seed, folder, tracker)
            finally:
                hook.unregister(out_dir, name)
        if summary.get("status") == "ok" and connection_lost(folder):
            dest = set_aside(out_dir, seed, play)
            return seed, play, {"status": "connection_lost", "error": f"set aside to {dest}"}
        return seed, play, summary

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
