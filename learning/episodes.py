"""Running the episodes of a generation, each with its firms' instructions, and a run's spend across invocations.

Each episode gets a run name of its own (`s<seed>_p<play>`) inside the generation's folder, so `hook` can give it
its own instructions while episodes run at the same time. Episodes run through the market's own `run_episode`,
which also resumes an episode from its checkpoint and leaves an episode that is already ok as it is.

An episode that does not end ok is run again (from its checkpoint) up to `retries` times. One stopped by the cost
cap is not retried.

A provider failure pauses the run (`Paused`). When a model call still fails after the market's own retries, and
the failure is an outage (the network, a timeout, an endpoint down or overloaded) or needs a person (a login, a
permission, a model gone: failure_kind), the call does not become a lost turn or a missing summary. The run's
tracker is marked paused and the episode stops through the market's cost-cap stop, the one stop that keeps its
checkpoint, so its summary reads `aborted_cost_cap` with an error text that says it paused. Every other episode of
the run stops at its next call, the writer too, and no new one starts. The run then raises `Paused`, with what
happened and how to resume. Running the same command again resumes each paused episode from its last completed day,
whose views the agents already had; the unfinished day is played again. No episode is set aside or mixed with an
outage. A failure the request itself caused (an HTTP 400, a summary cut short) is the market's own rule at work, as
in any replay that reached it: the turn is lost or the summary skipped, and the episode stands.

A log that holds such a failure anyway (one played before the pause existed, as pilot 8's were, or on a backend
the pause does not wrap) is still caught after the episode (`connection_lost`): an outage's episode is moved to
`<out_dir>/_set_aside/` and played again from the start, within `retries`; one that needs a person is set aside and
stops the run (`NeedsPerson`).

Episodes still not ok are returned to the caller, which pauses the run (learning/loop.py). A `limiter` (a
semaphore shared by every run in one process, learning/launch.py) caps the episodes running at once across runs.

An operator can pause every run of the process the same way (`pause_all`, for a supervisor stopping a run on purpose:
cloud/run.py): each episode stops at its last completed day and the run raises `Paused`.
"""

import contextlib
import fcntl
import json
import os
import re
import threading
import weakref
from concurrent.futures import ThreadPoolExecutor, as_completed

from market import config, models, run, sandbox

from . import hook


def episode_name(seed, play):
    return f"s{seed}_p{play}"


@contextlib.contextmanager
def only_one(folder):
    """Hold an exclusive lock on `folder` (its .lock file) while the block runs: a second process, or thread, on the
    same run, pilot or check stops here, before it reads any state or spends anything. The lock goes with the
    process, so a run that crashed leaves none behind."""
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, ".lock"), "w") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError(f"{folder} is in use by another process (or another run of the same launch): let it "
                               f"finish or stop it before running this again") from None
        yield


def episode_folder(out_dir, seed, play):
    return os.path.join(out_dir, episode_name(seed, play), f"seed_{seed}")


class CostCapReached(RuntimeError):
    pass


class NeedsPerson(RuntimeError):
    """A provider failure that waiting will not fix: the run stops until someone fixes it, then resumes."""


class Paused(models.CostCapReached):
    """A provider failure outlasted the retries: every episode of the run stopped at its last completed day. A
    cost-cap stop to the market, which keeps the episode's checkpoint for the resume."""


_PAUSE_CAUSE = {"outage": "a provider outage outlasted the model layer's retries",
                "needs_person": "a provider failure needs a person (a login, a permission or a model gone)",
                "operator": "an operator paused the run"}
_LIVE = weakref.WeakSet()  # every RunTracker of this process, for pause_all
_OPERATOR_PAUSE = []  # pause_all's reason, for trackers made after it (a pause asked for while the run starts)


def pause_kind(error):
    """Which cause (a key of _PAUSE_CAUSE) a Paused error's text names, or None."""
    return next((kind for kind, cause in _PAUSE_CAUSE.items() if f"paused: {cause}" in str(error)), None)


def pause_all(reason):
    """Pause every run of this process as a provider failure would (RunTracker.pause), for an operator: each
    episode stops at its last completed day, its run raises Paused, and the same command resumes it."""
    _OPERATOR_PAUSE.append(reason)
    for tracker in list(_LIVE):
        tracker.pause("operator", reason)


SET_ASIDE = "_set_aside"
_NOT_PROVIDER = ("empty reply", "finish reason")  # summary failures that are the model's, not the provider's
_SAME_EVERY_TIME = ("cannot start a conversation", "cannot continue a conversation", "carries no functions",
                    "takes system messages of text only", "is not finite")  # the request or the spec: no outage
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
    if error.startswith(_NOT_PROVIDER) or any(w in error for w in _SAME_EVERY_TIME):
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
    Raises CostCapReached when the cost cap stopped an episode, Paused when a provider failure paused the run
    (a market CostCapReached, not this module's) and NeedsPerson when an older log shows one that needs a person."""
    refused = sandbox.host_check()
    if refused:
        raise RuntimeError(refused)
    hook.install()
    install_pause()
    gate = limiter or contextlib.nullcontext()

    def one(seed, play, instructions):
        name = episode_name(seed, play)
        cfg = config.resolve({**market_raw, "name": name, "seeds": [seed], "output_dir": out_dir})
        folder = episode_folder(out_dir, seed, play)
        if connection_lost(folder):
            say(f"{name}: a provider failure touched its play; set aside to {set_aside(out_dir, seed, play)}")
        if run.read_summary(folder).get("status") == "ok":
            return seed, play, {"status": "ok"}
        if getattr(tracker, "paused", None):  # nothing new starts once the run is paused
            return seed, play, {"status": "not_started", "error": tracker.paused}
        with gate:
            if getattr(tracker, "paused", None):
                return seed, play, {"status": "not_started", "error": tracker.paused}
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
        waiting = sum(status == "not_started" for status, _ in failed.values())
        if getattr(tracker, "paused", None) and not tracker.reached():  # the cap, if reached too, is the one to report
            raise Paused(f"{tracker.paused}. Paused episodes: "
                         f"{', '.join(episode_name(*k) for k in sorted(stopped)) or 'none'}, each at its last "
                         f"completed day" + (f"; {waiting} not started" if waiting else "") + ". Fix the cause or "
                         f"wait for the provider, then run the same command again to resume.")
        if stopped or waiting:
            cap = next((e for k in stopped if not (e := failed[k][1] or "").startswith("paused:")), "")
            raise CostCapReached(f"the cost cap stopped episodes {sorted(stopped)}: "
                                 f"{cap or f'cost cap ${tracker.cap} reached'}")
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
    `path` and saves the new total after every charge, so a resumed run keeps counting against the same cap. It also
    holds the run's pause: once a call has paused it, its check stops every turn, summary and writer call."""

    def __init__(self, cap, path):
        super().__init__(cap)
        self.path = path
        self.total, self.unknown = read_spend(path), read_unknown(path)
        self._save_lock = threading.Lock()
        self.paused = None  # why the run paused (the first cause), or None
        self._pausing = threading.Event()
        _LIVE.add(self)
        if _OPERATOR_PAUSE:
            self.pause("operator", _OPERATOR_PAUSE[0])

    def pause(self, kind, error):
        with self._lock:
            if self.paused is None:
                self.paused = f"paused: {_PAUSE_CAUSE[kind]}: {str(error)[:500]}"
        self._pausing.set()

    def sleep(self, seconds):
        """The model layer's wait between retries, cut short when the run pauses: a call already retrying stops
        then, instead of retrying on for the rest of its schedule."""
        if self._pausing.wait(seconds):
            raise Paused(self.paused)

    def check(self):
        super().check()
        if self.paused:
            raise Paused(self.paused)

    def add(self, dollars, known=True):
        super().add(dollars, known)
        with self._save_lock:
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump({"dollars": self.total, "unknown_cost_replies": self.unknown}, f)
            os.replace(tmp, self.path)


class _Pausing:
    """A backend whose failed call pauses its run (RunTracker.pause) when the failure is an outage or needs a
    person (failure_kind), instead of reaching the market as a lost turn or a missing summary. A failure the request
    caused reaches the market as it is."""

    def __init__(self, backend, tracker):
        self._backend, self._tracker = backend, tracker

    def __getattr__(self, name):
        return getattr(self._backend, name)

    def call(self, *args, **kwargs):
        if self._tracker.paused:  # the cap is the market's to check, at its own points
            raise Paused(self._tracker.paused)
        try:
            return self._backend.call(*args, **kwargs)
        except models.CallFailed as failed:
            kind = failure_kind(failed.error)
            if kind is None:
                raise
            self._tracker.pause(kind, failed.error)
            raise Paused(self._tracker.paused) from None


def install_pause():
    """Wrap the market's backend factory (idempotent), as hook.install wraps its prompt builder: a backend built
    with a RunTracker pauses its run (_Pausing) and waits between retries on the run's pause (RunTracker.sleep),
    so a pause also stops calls that are retrying; any other is the market's own."""
    with _install_lock:
        if getattr(models.backend, "pausing", False):
            return
        original = models.backend

        def backend(spec, llm, tracker, **kwargs):
            if not isinstance(tracker, RunTracker):
                return original(spec, llm, tracker, **kwargs)
            return _Pausing(original(spec, llm, tracker, **{"sleep": tracker.sleep, **kwargs}), tracker)

        backend.pausing = True
        models.backend = backend


_install_lock = threading.Lock()


def read_spend(path):
    if not os.path.exists(path):
        return 0.0
    with open(path, encoding="utf-8") as f:
        return float(json.load(f)["dollars"])


def read_unknown(path):
    """The replies of unknown cost counted so far (0 for a spend file from before they were kept across resumes)."""
    if not os.path.exists(path):
        return 0
    with open(path, encoding="utf-8") as f:
        return int(json.load(f).get("unknown_cost_replies", 0))
