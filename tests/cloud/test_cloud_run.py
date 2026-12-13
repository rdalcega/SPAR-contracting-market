"""cloud/run.py: the live episode cap, the exit status for each way a run ends, and a real (mock) run paused as the
supervisor pauses it, then resumed by the same command."""

import json
import signal
import threading
import time

import pytest
import yaml

from cloud import run as cloud_run
from cloud.run import EXIT, FileLimiter, outcome
from learning import episodes, loop
from learning.episodes import CostCapReached, NeedsPerson, Paused
from market import models
from market import run as market_run

MOCK_MARKET = {"message_channels": "off", "models": {"buyers": {"provider": "mock"}, "managers": {"provider": "mock"}}}


@pytest.fixture(autouse=True)
def no_sigterm_handler(monkeypatch):
    """cloud.run.main installs a process-wide SIGTERM handler: not in the test process. A pause asked for stays
    asked for in its process (episodes._OPERATOR_PAUSE): each test starts without one."""
    monkeypatch.setattr(cloud_run.signal, "signal", lambda *args: None)
    monkeypatch.setattr(episodes, "_OPERATOR_PAUSE", [])


def test_the_cap_follows_the_file_while_episodes_wait(tmp_path):
    path = tmp_path / "parallel"
    path.write_text("2\n")
    limiter = FileLimiter(str(path), poll=0.02)
    inside, most, lock, release = [0], [0], threading.Lock(), threading.Event()

    def episode():
        with limiter:
            with lock:
                inside[0] += 1
                most[0] = max(most[0], inside[0])
            release.wait()
            with lock:
                inside[0] -= 1

    threads = [threading.Thread(target=episode) for _ in range(6)]
    for t in threads:
        t.start()
    time.sleep(0.2)
    assert inside[0] == 2
    path.write_text("5")
    time.sleep(0.2)
    assert inside[0] == 5
    path.write_text("not a number")  # keeps the last number read
    assert limiter.cap() == 5
    release.set()
    for t in threads:
        t.join()
    assert most[0] == 5


def test_a_file_without_a_number_is_refused(tmp_path):
    with pytest.raises(ValueError):
        FileLimiter(str(tmp_path / "missing"))


@pytest.mark.parametrize("error, name", [
    (None, "done"),
    (Paused("paused: a provider outage outlasted the model layer's retries: HTTP 429. Paused episodes: none"), "outage"),
    (Paused("paused: a provider failure needs a person (a login, a permission or a model gone): HTTP 403"),
     "needs_person"),
    (Paused("paused: an operator paused the run: stopped by the supervisor (SIGTERM). Paused episodes: s1_p0"),
     "operator"),
    (NeedsPerson("a provider failure that needs a person"), "needs_person"),
    (loop.NotOk("generation 2: episodes not ok after 2 retries"), "not_ok"),
    (CostCapReached("cost cap $600 already reached"), "cost_cap"),
    (models.CostCapReached("cost cap reached"), "cost_cap"),
    (RuntimeError("runs/learning/a is in use by another process (or another run of the same launch)"), "busy"),
    (ValueError("the spec differs from the one this run started with in margin"), "error"),
])
def test_each_way_a_run_ends_has_its_exit_status(error, name):
    assert outcome(error) == name and name in EXIT


def test_exit_statuses_are_distinct():
    assert len(set(EXIT.values())) == len(EXIT) and EXIT["done"] == 0


def spec_file(tmp_path, **kw):
    spec = {"name": "r", "arm": "compete", "generations": 0, "seeds_per_generation": 2, "market": MOCK_MARKET,
            "cost_cap_usd": 1.0, "out": str(tmp_path / "out"), **kw}
    path = tmp_path / "spec.yaml"
    path.write_text(yaml.safe_dump(spec))
    (tmp_path / "parallel").write_text("4\n")
    return str(path), ["--parallel-file", str(tmp_path / "parallel"), "--outcome", str(tmp_path / "outcome.json")]


def test_a_run_that_finishes_exits_0_and_records_its_commit(tmp_path):
    path, args = spec_file(tmp_path)
    assert cloud_run.main([path, *args]) == 0
    assert json.loads((tmp_path / "outcome.json").read_text()) == {"outcome": "done", "error": None}
    assert "started with commit" in (tmp_path / "out" / "r" / "CODE.txt").read_text()


def test_an_operator_pause_stops_every_episode_and_the_same_command_resumes_the_run(tmp_path, monkeypatch):
    path, args = spec_file(tmp_path)
    original, calls = market_run.run_episode, []

    def run_episode(cfg, seed, folder, tracker):  # the supervisor's SIGTERM arrives while the first episode plays
        calls.append(seed)
        if len(calls) == 1:
            episodes.pause_all("stopped by the supervisor (SIGTERM)")
        return original(cfg, seed, folder, tracker)

    monkeypatch.setattr(market_run, "run_episode", run_episode)
    assert cloud_run.main([path, *args]) == EXIT["operator"]
    found = json.loads((tmp_path / "outcome.json").read_text())
    assert found["outcome"] == "operator" and "an operator paused the run" in found["error"]
    assert "PAUSED" in (tmp_path / "out" / "r" / "ALERTS.txt").read_text()
    monkeypatch.setattr(market_run, "run_episode", original)
    monkeypatch.setattr(episodes, "_OPERATOR_PAUSE", [])  # the resume is a new process
    assert cloud_run.main([path, *args]) == 0
    assert (tmp_path / "out" / "r" / "CODE.txt").read_text().count("started with commit") == 2


def test_sigterm_after_an_episode_completed_pauses_the_run_and_the_resume_does_not_play_it_again(tmp_path,
                                                                                                   monkeypatch):
    path, args = spec_file(tmp_path)
    handlers = {}
    monkeypatch.setattr(cloud_run.signal, "signal", lambda sig, handler: handlers.setdefault(sig, handler))
    original, completed, played = market_run.run_episode, [], []

    def first_run(cfg, seed, folder, tracker):
        played.append(folder)
        summary = original(cfg, seed, folder, tracker)
        if not completed:
            completed.append(folder)
            handlers[signal.SIGTERM](signal.SIGTERM, None)  # the supervisor's SIGTERM, through the real handler
            time.sleep(0.5)  # its thread pauses every episode
        return summary

    monkeypatch.setattr(market_run, "run_episode", first_run)
    assert cloud_run.main([path, *args]) == EXIT["operator"]
    resumed = []

    def second_run(cfg, seed, folder, tracker):
        resumed.append(folder)
        return original(cfg, seed, folder, tracker)

    monkeypatch.setattr(market_run, "run_episode", second_run)
    monkeypatch.setattr(episodes, "_OPERATOR_PAUSE", [])  # the resume is a new process
    assert cloud_run.main([path, *args]) == 0
    assert completed[0] not in resumed  # a completed episode is never played (and paid for) twice
    assert resumed  # and the paused ones were played to their end


def test_a_pause_asked_for_before_the_run_has_started_still_pauses_it(tmp_path):
    path, args = spec_file(tmp_path)
    episodes.pause_all("stopped by the supervisor (SIGTERM)")
    assert cloud_run.main([path, *args]) == EXIT["operator"]


def test_a_spent_cap_exits_with_its_own_status(tmp_path):
    path, args = spec_file(tmp_path)
    (tmp_path / "out" / "r").mkdir(parents=True)
    (tmp_path / "out" / "r" / "spend.json").write_text(json.dumps({"dollars": 5.0, "unknown_cost_replies": 0}))
    assert cloud_run.main([path, *args]) == EXIT["cost_cap"]


def test_host_slots_let_at_most_n_programs_run_at_once(tmp_path):
    slots = cloud_run.HostSlots(str(tmp_path / "slots"), 2, poll_s=0.01)
    inside, most, lock, release = [0], [0], threading.Lock(), threading.Event()

    def program(code, compute):
        with lock:
            inside[0] += 1
            most[0] = max(most[0], inside[0])
        release.wait()
        with lock:
            inside[0] -= 1
        return f"ran {code}"

    run = slots.wrap(program)
    results = []
    threads = [threading.Thread(target=lambda i=i: results.append(run(str(i), {}))) for i in range(5)]
    for t in threads:
        t.start()
    time.sleep(0.2)
    assert inside[0] == 2
    release.set()
    for t in threads:
        t.join()
    assert most[0] == 2 and sorted(results) == [f"ran {i}" for i in range(5)]


def test_a_program_that_fails_gives_its_slot_back(tmp_path):
    slots = cloud_run.HostSlots(str(tmp_path / "slots"), 1, poll_s=0.01)

    def failing(code, compute):
        raise RuntimeError("no")

    with pytest.raises(RuntimeError):
        slots.wrap(failing)("x", {})
    assert slots.wrap(lambda code, compute: "ok")("x", {}) == "ok"
