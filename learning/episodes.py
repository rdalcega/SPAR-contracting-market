"""Running the episodes of a generation, each with its firms' instructions, and a run's spend across invocations.

Each episode gets a run name of its own (`s<seed>_p<play>`) inside the generation's folder, so `hook` can give it
its own instructions while episodes run at the same time. Episodes run through the market's own `run_episode`,
which also resumes an episode from its checkpoint and leaves an episode that is already ok as it is.

An episode that does not end ok is run again (from its checkpoint) up to `retries` times. One stopped by the cost
cap is not retried. An episode whose play an outage touched (`connection_lost`: the laptop asleep or offline, the
endpoint down, so a turn was lost or a view went without its summary) is never used: it is moved to
`<out_dir>/_set_aside/` and played again from the start, also within `retries`, so no result mixes such episodes
with clean ones. A failure that needs a person (a login, a permission, a model gone) stops the run instead
(`NeedsPerson`): playing again would only fail again. A failure the request itself caused (an HTTP 400, a summary
cut short) is the market's own rule at work, as in any replay that reached it, and the episode stands. Episodes still
not ok are returned to the caller, which decides whether their seeds can be dropped. A `limiter` (a semaphore shared by every run in one process, learning/launch.py) caps the episodes running
at once across runs.
"""

import contextlib
import json
import os
import re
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


class NeedsPerson(RuntimeError):
    """A provider failure that waiting will not fix: the run stops until someone fixes it, then resumes."""


SET_ASIDE = "_set_aside"
_NOT_PROVIDER = ("empty reply", "finish reason")  # summary failures that are the model's, not the provider's
SUMMARY_ATTEMPTS = 4  # the market gives a summary up after this many failed attempts (market/messaging.py)
_NEEDS_PERSON = (401, 402, 403, 404)  # still refused after a fresh token, out of credits, forbidden, no such model
_REFUSED = ("flagged", "moderation")  # a 403 for what the request says (OpenRouter's moderation), not who sends it
_LOGIN = ("reauth", "auth login", "active account", "credentialed account", "invalid_grant")  # gcloud: log in again
_RETRIED = (408, 409, 425, 429)  # with every 5xx, what the market retries (market/models.py)


def failure_kind(error):
    """What a failed model call's error text says: 'needs_person' (a login, a permission or a model gone: waiting
    will not fix it), None (the model or the request itself: a summary cut short or empty, or an HTTP 4xx the market
    does not retry, which this request gets however often it is sent, as in any replay that reached it) or 'outage'
    (anything else: the network or the endpoint, including a response the market could not read, which is the
    provider's fault rather than the agent's; an agent's own malformed reply is a format error, not a failed call)."""
    error = str(error or "")
    if error.startswith(_NOT_PROVIDER):
        return None
    m = re.search(r"\bHTTP (\d{3})\b", error)
    if m:
        status = int(m[1])
        if status == 403 and any(w in error.lower() for w in _REFUSED):
            return None
        if status in _NEEDS_PERSON:
            return "needs_person"
        return "outage" if status in _RETRIED or status >= 500 else None
    if "gcloud" in error and any(w in error.lower() for w in _LOGIN):  # no token, and only a new login gives one;
        return "needs_person"  # gcloud failing for want of a network is an outage like any other
    return "outage"


def provider_failure(folder):
    """(kind, error) of the worst provider failure that touched the episode's play, or (None, None): 'needs_person'
    before 'outage' (failure_kind). A turn counts when it was lost to a failed model call. A summary counts only
    when all its attempts failed, so a view went without it; failed attempts a later one made up for touched
    nothing."""
    path = os.path.join(folder, "log.jsonl")
    found = {}
    if not os.path.exists(path):
        return None, None
    failing = {}  # (conversation, covers) -> the errors of its attempts since its last summary
    with open(path, encoding="ascii") as f:
        for line in f:
            if '"lost_turn"' not in line and '"summary' not in line:
                continue
            r = json.loads(line)
            kind, key = r.get("type"), (json.dumps(r.get("conversation")), r.get("covers"))
            if kind == "lost_turn" and r.get("reason") == "failed model call":
                found.setdefault(failure_kind(r.get("error")), r.get("error"))
            elif kind == "summary_failed":
                errors = failing.setdefault(key, [])
                errors.append(r.get("error"))
                if len(errors) == SUMMARY_ATTEMPTS:  # given up: the view went without this summary
                    for error in failing.pop(key):
                        found.setdefault(failure_kind(error), error)
            elif kind == "summary":
                failing.pop(key, None)
    for kind in ("needs_person", "outage"):
        if kind in found:
            return kind, found[kind]
    return None, None


def connection_lost(folder):
    """'needs_person' or 'outage' when a provider failure touched the episode's play (provider_failure), else
    None."""
    return provider_failure(folder)[0]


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
        if summary.get("status") == "aborted_cost_cap":  # the cap's stop is the one to report
            return seed, play, summary
        kind, error = provider_failure(folder)
        if kind == "needs_person":  # set aside now, played again when the run is resumed once someone has fixed it
            dest = set_aside(out_dir, seed, play)
            return seed, play, {"status": "needs_person", "error": f"{error} (set aside to {dest})"}
        if summary.get("status") == "ok" and kind:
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
        person = sorted(k for k, (status, _) in failed.items() if status == "needs_person")
        if person:
            raise NeedsPerson(f"a provider failure that needs a person (a login, a permission or a model) touched "
                              f"episodes {person}: {failed[person[0]][1]}. Fix it, then resume.")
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
