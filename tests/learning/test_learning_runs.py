"""Running for real: spend kept across resumes, the episode cap across runs, failed episodes, the writer's prompt
size and failures, and what the writer sees in each arm. Small mock runs (2 seeds a generation) keep these fast."""

import json
import os
import random
import threading

import pytest
import yaml

from learning import accept, design, episodes, hook, lineage, writer
from learning.launch import launch
from learning.logs import load_episode
from learning.loop import NotOk, check_spec, run_loop
from learning.writer import PromptTooLong, check_prompt, messages, revise
from market import models
from market import run as market_run

MOCK_MARKET = {"message_channels": "off", "models": {"buyers": {"provider": "mock"}, "managers": {"provider": "mock"}}}


def spec(tmp_path, name="r", **kw):
    return {"name": name, "arm": "compete", "run": 0, "generations": 1, "seeds_per_generation": 2,
            "out": str(tmp_path), "market": MOCK_MARKET, **kw}


# --- spend -----------------------------------------------------------------------------------------------------


def test_a_runs_spend_carries_over_to_its_resume_and_counts_against_the_same_cap(tmp_path):
    path = str(tmp_path / "spend.json")
    first = episodes.RunTracker(0.5, path)
    first.add(0.3)
    second = episodes.RunTracker(0.5, path)  # a resume
    assert second.total == pytest.approx(0.3) and not second.reached()
    second.add(0.3)
    assert second.reached() and episodes.RunTracker(0.5, path).reached()


def test_a_resume_keeps_the_count_of_replies_of_unknown_cost(tmp_path):
    path = str(tmp_path / "spend.json")
    first = episodes.RunTracker(5.0, path)
    first.add(0.0, known=False)
    first.add(0.1)
    second = episodes.RunTracker(5.0, path)  # a resume
    assert second.unknown == 1
    second.add(0.0, known=False)
    assert json.load(open(path))["unknown_cost_replies"] == 2
    (tmp_path / "old.json").write_text(json.dumps({"dollars": 1.0}))  # a spend file from before the count was kept
    assert episodes.RunTracker(5.0, str(tmp_path / "old.json")).unknown == 0


def test_a_run_whose_cap_is_already_spent_does_not_start(tmp_path):
    os.makedirs(tmp_path / "r")
    (tmp_path / "r" / "spend.json").write_text(json.dumps({"dollars": 2.0}))
    with pytest.raises(RuntimeError, match="cost cap"):
        run_loop(spec(tmp_path, cost_cap_usd=1.0))
    assert "cost cap" in (tmp_path / "r" / "ALERTS.txt").read_text()


# --- the spec --------------------------------------------------------------------------------------------------


def test_a_run_plays_a_whole_generation_at_once_by_default(tmp_path):
    assert check_spec(spec(tmp_path, seeds_per_generation=8))["parallel"] == 16
    assert check_spec(spec(tmp_path, parallel=4))["parallel"] == 4


def test_specs_that_cannot_run_are_refused_before_anything_is_spent(tmp_path):
    with pytest.raises(ValueError, match="unknown arm"):
        check_spec(spec(tmp_path, arm="cooperate"))
    with pytest.raises(ValueError, match="writer_context_tokens"):
        check_spec(spec(tmp_path, writer={"provider": "openrouter", "model": "qwen/qwen3.5-9b"}))
    with pytest.raises(ValueError, match="message_channels off"):
        check_spec(spec(tmp_path, arm="compete_no_messages", market={**MOCK_MARKET, "message_channels": "all"}))


# --- several runs in one process -------------------------------------------------------------------------------


def test_runs_sharing_seeds_in_one_process_keep_their_own_instructions_and_the_cap(tmp_path, monkeypatch):
    """Two arms play the same seeds at the same time. Each episode's prompts carry only its own run's revision,
    and no more than the cap of episodes ever run at once."""
    original, active, most = market_run.run_episode, [0], [0]
    lock = threading.Lock()

    def counted(*args, **kw):
        with lock:
            active[0] += 1
            most[0] = max(most[0], active[0])
        try:
            return original(*args, **kw)
        finally:
            with lock:
                active[0] -= 1

    monkeypatch.setattr(market_run, "run_episode", counted)
    specs = [spec(tmp_path, "compete_r0"), spec(tmp_path, "welfare_r0", arm="welfare")]
    assert launch(specs, max_episodes=3) == {"compete_r0": "done", "welfare_r0": "done"}
    assert most[0] <= 3
    states = {s["name"]: lineage.load(str(tmp_path / s["name"] / "state.json")) for s in specs}
    texts = {name: {k: fs.versions[-1].text for k, fs in st.firms.items()} for name, st in states.items()}
    assert texts["compete_r0"] != texts["welfare_r0"]
    seeds = design.train_seeds(0, 1, 2)
    for name in texts:
        rows = design.table(2, random.Random(f"{name}|table|1"))
        for seed, play, firms in design.plays(seeds, rows):
            ep = load_episode(tmp_path / name / "g01" / f"s{seed}_p{play}" / f"seed_{seed}")
            for r in ep.of("system_prompt"):
                role, seat = ep.seat_of(r["participant"])
                if firms[(role, seat)] == "revision":
                    assert hook.section("", texts[name][f"{role}_{seat}"]).strip() in r["text"], (name, seed, play)
                else:
                    assert hook.HEADING not in r["text"], (name, seed, play)


def test_a_run_that_stops_does_not_stop_the_others(tmp_path):
    (tmp_path / "bad").mkdir()
    (tmp_path / "bad" / "spend.json").write_text(json.dumps({"dollars": 5.0}))
    out = launch([spec(tmp_path, "bad"), spec(tmp_path, "good")], max_episodes=4)
    assert out["good"] == "done" and out["bad"].startswith("stopped: CostCapReached: cost cap")


# --- failed episodes -------------------------------------------------------------------------------------------


def failing(monkeypatch, marker, times):
    """Make the episode whose folder holds `marker` end in an error `times` times (None: always)."""
    original, count = market_run.run_episode, [0]

    def run_episode(cfg, seed, folder, tracker):
        if marker in folder and (times is None or count[0] < times):
            count[0] += 1
            os.makedirs(folder, exist_ok=True)
            summary = {"status": "error", "error": "a planted failure"}
            with open(os.path.join(folder, "summary.json"), "w", encoding="ascii") as f:
                json.dump(summary, f)
            return summary
        return original(cfg, seed, folder, tracker)

    monkeypatch.setattr(market_run, "run_episode", run_episode)
    return count


def test_a_resume_may_add_generations_but_not_change_what_the_run_plays_or_keeps(tmp_path):
    run_loop(spec(tmp_path))
    for changed in ({"margin": 0.5}, {"writer": "mock", "digests": 3}, {"market": {**MOCK_MARKET, "llm": {"timeout_s": 5}}}):
        with pytest.raises(ValueError, match="differs from the one this run started with in " + sorted(changed)[0]):
            run_loop(spec(tmp_path, generations=2, **changed))
    assert lineage.load(str(tmp_path / "r" / "state.json")).generation == 1  # refused before anything ran
    state = run_loop(spec(tmp_path, generations=2, cost_cap_usd=2.0, parallel=2, episode_retries=1))
    assert state.generation == 2


def test_a_run_that_is_running_cannot_be_started_again(tmp_path):
    with episodes.only_one(str(tmp_path / "r")):  # as another process running the same run
        with pytest.raises(RuntimeError, match="in use by another process"):
            run_loop(spec(tmp_path))
        with pytest.raises(RuntimeError, match="in use"):
            episodes.only_one(str(tmp_path / "r")).__enter__()
    assert not os.path.exists(tmp_path / "r" / "state.json")  # refused before reading or writing anything
    assert not os.path.exists(tmp_path / "r" / "ALERTS.txt")  # and the running one's alerts are left alone
    assert run_loop(spec(tmp_path)).generation == 1  # free again once it stops


def test_a_run_started_before_the_writers_new_prompt_does_not_resume_under_it(tmp_path):
    from learning.loop import check_resume
    now = check_spec(spec(tmp_path))
    oldest = {k: v for k, v in json.loads(json.dumps(now)).items() if k != "writer_prompt"} | {"digests": 4}
    with pytest.raises(ValueError, match=r"in digests, writer_prompt; .* resume it with the code it started with"):
        check_resume(oldest, now)
    with pytest.raises(ValueError, match="started with in writer_prompt; .*commit 0a1842f"):  # even with digests pinned
        check_resume(oldest, check_spec(spec(tmp_path, digests=4)))
    before_diffs = {k: v for k, v in json.loads(json.dumps(now)).items() if k not in ("writer_prompt", "yoke")} \
        | {"max_prompts": 8}  # as fffbaba saved it: no yoke yet
    with pytest.raises(ValueError, match="started with in max_prompts, writer_prompt; .*as diffs.*commit fffbaba"):
        check_resume(before_diffs, now)
    on_learning_loop = before_diffs | {"writer_retries": 2, "yoke": None}  # pilot8r_compete, the final pilot
    with pytest.raises(ValueError, match="writer_prompt, writer_retries; .*before the writer's prompt layout was "
                                         "merged.*commit db417a3"):
        check_resume(on_learning_loop, now)
    before_latest = {**json.loads(json.dumps(now)), "writer_prompt": "2026-12-11d", "max_prompts": 8}
    with pytest.raises(ValueError, match="in max_prompts, writer_prompt; .*an earlier layout"):
        check_resume(before_latest, now)
    with pytest.raises(ValueError, match="writer_prompt must be '2026-12-13d'"):  # not a switch
        check_spec(spec(tmp_path, writer_prompt="2026-12-07"))
    with pytest.raises(ValueError, match="max_prompts is gone"):
        check_spec(spec(tmp_path, max_prompts=8))


def test_a_run_extended_later_is_the_run_it_would_have_been_had_it_gone_on(tmp_path):
    straight = run_loop(spec(tmp_path / "a", generations=2))
    run_loop(spec(tmp_path / "b", generations=1))
    extended = run_loop(spec(tmp_path / "b", generations=2))
    strip = lambda log: [{k: v for k, v in e.items() if k != "dollars_so_far"} for e in log]
    assert strip(extended.log) == strip(straight.log)
    texts = lambda st: {k: [v.text for v in fs.versions] for k, fs in st.firms.items()}
    assert texts(extended) == texts(straight)


def test_a_failed_episode_is_run_again_and_the_retry_is_recorded(tmp_path, monkeypatch):
    seed = design.train_seeds(0, 1, 2)[1]
    count = failing(monkeypatch, f"g01/s{seed}_p1", times=1)
    state = run_loop(spec(tmp_path))
    assert count[0] == 1 and state.step == "decided"
    assert "retry 1 of 2" in (tmp_path / "r" / "ALERTS.txt").read_text()
    assert all(len(v.diffs) == 2 for fs in state.firms.values() for v in fs.versions if v.kept is not None)


def test_an_episode_a_provider_failure_touched_is_set_aside_and_played_again_from_the_start(tmp_path, monkeypatch):
    original, touched = market_run.run_episode, []

    def run_episode(cfg, seed, folder, tracker):  # the first play of seed 1 loses a turn to a dead connection
        summary = original(cfg, seed, folder, tracker)
        if seed == 1 and not touched:
            touched.append(folder)
            with open(os.path.join(folder, "log.jsonl"), "a", encoding="ascii") as f:
                f.write(json.dumps({"n": 10 ** 6, "type": "lost_turn", "reason": "failed model call"}) + "\n")
        return summary

    monkeypatch.setattr(market_run, "run_episode", run_episode)
    said = []
    failed = episodes.run_plays(MOCK_MARKET, [(0, 0, {}), (1, 0, {})], str(tmp_path), 2,
                                episodes.RunTracker(1.0, str(tmp_path / "spend.json")), say=said.append)
    assert failed == {} and len(touched) == 1
    assert not episodes.connection_lost(episodes.episode_folder(str(tmp_path), 1, 0))
    assert episodes.connection_lost(str(tmp_path / episodes.SET_ASIDE / "s1_p0.1" / "seed_1"))
    assert any("retry 1 of 2" in s and "s1_p0 (connection_lost)" in s for s in said)


def test_an_unfinished_or_finished_episode_already_touched_is_set_aside_before_it_is_resumed(tmp_path):
    folder = episodes.episode_folder(str(tmp_path), 3, 1)
    os.makedirs(folder)
    with open(os.path.join(folder, "summary.json"), "w", encoding="ascii") as f:
        json.dump({"status": "ok"}, f)
    with open(os.path.join(folder, "log.jsonl"), "w", encoding="ascii") as f:
        f.write(json.dumps({"n": 0, "type": "summary_failed", "error": "finish reason length"}) + "\n")
    assert not episodes.connection_lost(folder)  # the model's failure, not the connection's
    with open(os.path.join(folder, "log.jsonl"), "a", encoding="ascii") as f:  # given up: all its attempts failed
        for n in range(1, 1 + episodes.SUMMARY_ATTEMPTS):
            f.write(json.dumps({"n": n, "type": "summary_failed", "error": "giving up on 'x' after 6 attempts"}) + "\n")
    assert episodes.connection_lost(folder) == "outage"
    said = []
    failed = episodes.run_plays(MOCK_MARKET, [(3, 1, {})], str(tmp_path), 1,
                                episodes.RunTracker(1.0, str(tmp_path / "spend.json")), say=said.append)
    assert failed == {} and "set aside" in said[0]
    assert market_run.read_summary(folder)["status"] == "ok" and not episodes.connection_lost(folder)
    assert (tmp_path / episodes.SET_ASIDE / "s3_p1.1").is_dir()


def write_log(folder, *records):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "log.jsonl"), "a", encoding="ascii") as f:
        for n, r in enumerate(records):
            f.write(json.dumps({"n": n, **r}) + "\n")


def failed_summary(error, covers=12):
    return {"type": "summary_failed", "conversation": ["B-1", "M-1"], "covers": covers, "error": error}


def lost_turn(error):
    return {"type": "lost_turn", "reason": "failed model call", "error": error}


WRITTEN = {"type": "summary", "conversation": ["B-1", "M-1"], "covers": 12, "text": "a summary"}
OUTAGE = "giving up on 'x' after 6 attempts: HTTP 503 for model 'x': overloaded"
FORBIDDEN = "HTTP 403 for model 'x': permission denied"
BAD_REQUEST = "HTTP 400 for model 'x': Expected a valid JSON object in the request"


@pytest.mark.parametrize("error, kind", [
    (OUTAGE, "outage"),
    ("giving up on 'x' after 6 attempts: HTTP 429 for model 'x': slow down", "outage"),
    ("giving up on 'x' after 6 attempts: no complete response within 300 s", "outage"),
    ("giving up on 'x': no network for more than 900 s: ConnectionResetError: reset", "outage"),
    ("giving up on 'x' after 6 attempts: provider error: {\"code\": 500}", "outage"),
    ("HTTP 401 for model 'x': unauthenticated", "needs_person"),
    (FORBIDDEN, "needs_person"),
    ("HTTP 404 for model 'x': not found", "needs_person"),
    ("giving up on 'x' after 6 attempts: gcloud gave no token: ERROR: (gcloud.config.config-helper) There was a "
     "problem refreshing your current auth tokens: Reauthentication failed. cannot prompt", "needs_person"),
    ("giving up on 'x' after 6 attempts: gcloud gave no token: ERROR: There was a problem refreshing your current "
     "auth tokens: HTTPSConnectionPool(host='oauth2.googleapis.com'): Failed to establish a new connection", "outage"),
    ("giving up on 'x' after 6 attempts: gcloud could not be run: TimeoutExpired: timed out", "outage"),
    ("HTTP 402 for model 'x': Insufficient credits", "needs_person"),
    ("HTTP 403 for model 'x': Your input was flagged by moderation", None),
    (BAD_REQUEST, None),
    ("giving up on 'x' after 6 attempts: malformed response: content is not a list of objects", "outage"),
    ("provider codex cannot continue a conversation with ['assistant'] after a user message", None),
    ("the cost of a reply of 'x' at the spec's prices is not finite", None),
    ("empty reply", None),
    ("finish reason length", None),
])
def test_each_failed_call_is_an_outage_needs_a_person_or_is_the_requests_own(error, kind):
    assert episodes.failure_kind(error) == kind


def test_a_summary_touches_the_play_only_when_all_its_attempts_failed(tmp_path):
    rescued = str(tmp_path / "rescued")
    write_log(rescued, *[failed_summary(OUTAGE)] * (episodes.SUMMARY_ATTEMPTS - 1), WRITTEN)
    assert episodes.connection_lost(rescued) is None  # a retry wrote it: the view never went without it
    given_up = str(tmp_path / "given_up")
    write_log(given_up, *[failed_summary(OUTAGE)] * episodes.SUMMARY_ATTEMPTS, WRITTEN)  # written a turn too late
    assert episodes.connection_lost(given_up) == "outage"
    apart = str(tmp_path / "apart")  # failures of different summaries do not add up
    write_log(apart, *[failed_summary(OUTAGE, covers=c) for c in (12, 12, 13, 13)])
    assert episodes.connection_lost(apart) is None


def test_a_failure_the_request_caused_leaves_the_episode_standing_and_a_person_comes_before_an_outage(tmp_path):
    folder = str(tmp_path / "e")
    write_log(folder, lost_turn(BAD_REQUEST), *[failed_summary(BAD_REQUEST)] * episodes.SUMMARY_ATTEMPTS,
              *[failed_summary("empty reply", covers=20)] * episodes.SUMMARY_ATTEMPTS)
    assert episodes.connection_lost(folder) is None
    write_log(folder, lost_turn(OUTAGE))
    assert episodes.provider_failure(folder) == ("outage", OUTAGE)
    write_log(folder, lost_turn(FORBIDDEN))
    assert episodes.provider_failure(folder) == ("needs_person", FORBIDDEN)


def test_a_failure_that_needs_a_person_stops_the_run_and_its_episode_is_played_again_on_resume(tmp_path, monkeypatch):
    original, touched = market_run.run_episode, []

    def run_episode(cfg, seed, folder, tracker):  # the first play of seed 1 loses a turn to a lapsed permission
        summary = original(cfg, seed, folder, tracker)
        if seed == 1 and not touched:
            touched.append(folder)
            write_log(folder, {**lost_turn(FORBIDDEN), "n": 10 ** 6})
        return summary

    monkeypatch.setattr(market_run, "run_episode", run_episode)
    tracker = episodes.RunTracker(1.0, str(tmp_path / "spend.json"))
    jobs = [(0, 0, {}), (1, 0, {})]
    with pytest.raises(episodes.NeedsPerson, match="HTTP 403"):
        episodes.run_plays(MOCK_MARKET, jobs, str(tmp_path), 2, tracker)
    assert (tmp_path / episodes.SET_ASIDE / "s1_p0.1").is_dir()  # no report can count it in the meantime
    assert not os.path.exists(episodes.episode_folder(str(tmp_path), 1, 0))
    assert episodes.run_plays(MOCK_MARKET, jobs, str(tmp_path), 2, tracker) == {}  # the resume plays it again
    assert episodes.connection_lost(episodes.episode_folder(str(tmp_path), 1, 0)) is None


def test_the_cost_cap_is_reported_before_a_failure_that_needs_a_person(tmp_path, monkeypatch):
    def run_episode(cfg, seed, folder, tracker):  # the cap stopped an episode that had also lost a turn to a 403
        write_log(folder, lost_turn(FORBIDDEN))
        summary = {"status": "aborted_cost_cap", "error": "cost cap $1.00 reached"}
        with open(os.path.join(folder, "summary.json"), "w", encoding="ascii") as f:
            json.dump(summary, f)
        return summary

    monkeypatch.setattr(market_run, "run_episode", run_episode)
    with pytest.raises(episodes.CostCapReached):
        episodes.run_plays(MOCK_MARKET, [(0, 0, {})], str(tmp_path), 1,
                           episodes.RunTracker(1.0, str(tmp_path / "spend.json")))


class Flaky:
    """A backend that fails with `error` on every call while `failing()` is true, else is the backend it wraps."""

    def __init__(self, backend, error, failing):
        self.backend, self.error, self.failing, self.calls = backend, error, failing, 0

    def call(self, *args, **kwargs):
        self.calls += 1
        if self.failing():
            raise models.CallFailed(self.error)
        return self.backend.call(*args, **kwargs)


@pytest.mark.parametrize("error, paused", [(OUTAGE, "outage"), (FORBIDDEN, "needs a person"), (BAD_REQUEST, None)])
def test_a_failed_call_pauses_the_run_unless_the_request_caused_it(tmp_path, monkeypatch, error, paused):
    class Fine:
        def call(self, *args, **kwargs):
            return "a reply"

    flaky = Flaky(Fine(), error, lambda: True)
    monkeypatch.setattr(models, "backend", lambda spec, llm, tracker, **kw: flaky)
    episodes.install_pause()
    tracker = episodes.RunTracker(1.0, str(tmp_path / "spend.json"))
    backend = models.backend({"provider": "mock"}, {}, tracker)
    if paused is None:  # the market's own rule: a lost turn or a skipped summary, and the episode stands
        with pytest.raises(models.CallFailed):
            backend.call([])
        assert tracker.paused is None
        return
    with pytest.raises(episodes.Paused, match=paused) as stop:
        backend.call([])
    assert isinstance(stop.value, models.CostCapReached)  # the market's stop that keeps the checkpoint
    with pytest.raises(episodes.Paused):  # every later call stops before it is sent, and so does every turn
        backend.call([])
    with pytest.raises(episodes.Paused):
        tracker.check()
    assert flaky.calls == 1
    plain = models.CostTracker(1.0)  # the market used on its own is untouched
    assert models.backend({"provider": "mock"}, {}, plain) is flaky


def test_a_call_still_retrying_stops_when_the_run_pauses(tmp_path, monkeypatch):
    monkeypatch.setattr(models, "backend", models.backend)  # the install is undone after the test
    tracker = episodes.RunTracker(1.0, str(tmp_path / "spend.json"))
    attempts = []

    def attempt(data, headers=None):  # the endpoint is unreachable on every attempt
        attempts.append(data)
        raise models._Lost("connection refused")

    episodes.install_pause()
    spec = {"provider": "openrouter", "model": "x", "max_tokens": 100, "temperature": None, "extra_body": {}}
    llm = {"timeout_s": 60, "max_retries": 5, "network_patience_s": 900}
    backend = models.backend(spec, llm, tracker, env={"OPENROUTER_API_KEY": "k"})
    backend._backend._attempt = attempt
    timer = threading.Timer(0.2, tracker.pause, ("outage", "HTTP 503 elsewhere"))  # another episode's call pauses
    timer.start()
    with pytest.raises(episodes.Paused, match="HTTP 503 elsewhere"):
        backend.call([{"role": "user", "content": "go"}])  # its first wait is 2 s or more, cut short at 0.2 s
    assert len(attempts) == 1


def test_the_writer_pauses_with_the_run(tmp_path, monkeypatch):
    monkeypatch.setattr(models, "backend", lambda spec, llm, tracker, **kw: Flaky(None, OUTAGE, lambda: True))
    monkeypatch.setattr(writer, "resolve_writer", lambda spec, llm: spec)
    tracker = episodes.RunTracker(1.0, str(tmp_path / "spend.json"))
    complete = writer.model_writer({"provider": "vertex"}, {}, tracker)
    with pytest.raises(episodes.Paused, match="outage"):
        complete([{"role": "user", "content": "go"}])


def test_a_harness_writer_gets_its_retry_as_one_message(tmp_path, monkeypatch):
    sent = []

    class Backend:
        def call(self, msgs):
            sent.append(msgs)
            return "no tags" if len(sent) == 1 else "<instructions>Test twice.</instructions><rationale>r</rationale>"

    monkeypatch.setattr(models, "backend", lambda spec, llm, tracker, **kw: Backend())
    monkeypatch.setattr(writer, "resolve_writer", lambda spec, llm: spec)
    tracker = episodes.RunTracker(1.0, str(tmp_path / "spend.json"))
    fs = firm_after_two_tests()
    for provider, folded in (("claude_code", True), ("codex", True), ("vertex", False)):
        sent.clear()
        complete = writer.model_writer({"provider": provider}, {}, tracker)
        result = revise(complete, "RULES", fs.history(), fs.current, [(fs.current, "DIGEST")], role="manager")
        assert result.instructions == "Test twice."
        prompt = result.attempts[0]["messages"][0]["content"]
        assert sent[0] == [{"role": "user", "content": prompt}]
        assert len(result.attempts[1]["messages"]) == 3  # the record keeps the conversation unfolded
        if folded:
            assert [m["role"] for m in sent[1]] == ["user"]
            assert sent[1][0]["content"].startswith(
                prompt + "\n\n== YOUR REPLY 1, NOT USED ==\nno tags\n\nYour reply could not be used: ")
        else:
            assert sent[1] == result.attempts[1]["messages"]


def test_an_outage_pauses_every_episode_at_its_last_day_and_the_same_command_resumes_them(tmp_path, monkeypatch):
    out = str(tmp_path)
    watched = os.path.join(episodes.episode_folder(out, 1, 0), "checkpoint.pickle")
    down = [True]
    original = models.backend
    # the provider goes down once seed 1 has finished a day, and stays down until the resume
    monkeypatch.setattr(models, "backend", lambda spec, llm, tracker, **kw: Flaky(
        original(spec, llm, tracker, **kw), OUTAGE, lambda: down[0] and os.path.exists(watched)))
    jobs = [(0, 0, {}), (1, 0, {})]
    tracker = episodes.RunTracker(10.0, str(tmp_path / "spend.json"))
    with pytest.raises(episodes.Paused, match=r"outage outlasted .* Paused episodes: .*s1_p0.* run the same command"):
        episodes.run_plays(MOCK_MARKET, jobs, out, 2, tracker)
    summary = market_run.read_summary(episodes.episode_folder(out, 1, 0))
    assert summary["status"] == "aborted_cost_cap" and summary["error"].startswith("paused: ")
    assert summary["days_completed"] >= 1 and os.path.exists(watched)
    assert not (tmp_path / episodes.SET_ASIDE).exists()
    down[0] = False  # the provider is back: the same call resumes
    said = []
    assert episodes.run_plays(MOCK_MARKET, jobs, out, 2, episodes.RunTracker(10.0, str(tmp_path / "spend.json")),
                              say=said.append) == {}
    assert not said and not (tmp_path / episodes.SET_ASIDE).exists()
    ep = load_episode(episodes.episode_folder(out, 1, 0))
    assert ep.status == "ok" and ep.of("resume") and not ep.of("lost_turn")


def test_an_episode_the_pause_kept_from_starting_is_not_called_paused(tmp_path, monkeypatch):
    out = str(tmp_path)
    watched = os.path.join(episodes.episode_folder(out, 0, 0), "checkpoint.pickle")
    original = models.backend
    monkeypatch.setattr(models, "backend", lambda spec, llm, tracker, **kw: Flaky(
        original(spec, llm, tracker, **kw), OUTAGE, lambda: os.path.exists(watched)))
    tracker = episodes.RunTracker(10.0, str(tmp_path / "spend.json"))
    with pytest.raises(episodes.Paused, match=r"Paused episodes: s0_p0, each at its last completed day; 1 not started"):
        episodes.run_plays(MOCK_MARKET, [(0, 0, {}), (1, 0, {})], out, 1, tracker)
    assert not os.path.exists(episodes.episode_folder(out, 1, 0))


def test_a_paused_run_says_so_in_its_alerts(tmp_path, monkeypatch):
    def run_plays(*args, **kwargs):
        raise episodes.Paused("paused: a provider outage outlasted the model layer's retries: HTTP 503")

    monkeypatch.setattr("learning.loop.run_plays", run_plays)
    with pytest.raises(episodes.Paused):
        run_loop(spec(tmp_path))
    assert "PAUSED. paused: a provider outage" in (tmp_path / "r" / "ALERTS.txt").read_text()


def test_a_starting_batch_that_stopped_resumes_only_with_the_spec_it_started_with(tmp_path, monkeypatch):
    seed = design.train_seeds(0, 0, 2)[1]
    failing(monkeypatch, f"g00/s{seed}_p0", times=None)
    with pytest.raises(NotOk, match="episodes not ok"):
        run_loop(spec(tmp_path))
    assert lineage.load(str(tmp_path / "r" / "state.json")).step == "start"
    with pytest.raises(ValueError, match="differs from the one this run started with in margin"):
        run_loop(spec(tmp_path, margin=0.5))


def test_an_episode_that_keeps_failing_pauses_the_run_and_the_generation_waits_for_every_seed(tmp_path, monkeypatch):
    seed = design.train_seeds(0, 1, 2)[1]
    count = failing(monkeypatch, f"g01/s{seed}_p1", times=3)  # its first play and both retries
    with pytest.raises(NotOk, match=f"generation 1: episodes not ok after 2 retries .seed {seed} play 1"):
        run_loop(spec(tmp_path))
    assert lineage.load(str(tmp_path / "r" / "state.json")).step == "written"
    assert "PAUSED. generation 1" in (tmp_path / "r" / "ALERTS.txt").read_text()
    state = run_loop(spec(tmp_path))  # the cause is gone: the same command resumes
    assert count[0] == 3 and state.step == "decided"
    for fs in state.firms.values():
        assert all(len(v.diffs) == 2 for v in fs.versions if v.kept is not None)  # both seeds compared


def test_a_run_saved_with_a_dropped_seed_plays_it_on_resume(tmp_path, monkeypatch):
    seed = design.train_seeds(0, 1, 2)[1]
    failing(monkeypatch, f"g01/s{seed}_p1", times=3)
    with pytest.raises(NotOk):
        run_loop(spec(tmp_path))
    path = str(tmp_path / "r" / "state.json")
    state = lineage.load(path)
    state.step = "played"  # as an older loop saved it after dropping the seed
    lineage.save(state, path)
    state = run_loop(spec(tmp_path))
    assert state.step == "decided"
    for fs in state.firms.values():
        assert all(len(v.diffs) == 2 for v in fs.versions if v.kept is not None)


def test_digests_come_from_distinct_seeds_while_there_are_enough():
    from learning.loop import _digest_folders
    pool = [f"g01/s{seed}_p{p}/seed_{seed}" for seed in (1, 2, 3, 4) for p in (0, 1)]
    for i in range(20):
        chosen = _digest_folders(pool, 4, random.Random(i))
        assert len({c.rsplit("/", 1)[1] for c in chosen}) == 4
    assert len(_digest_folders(pool, 6, random.Random(0))) == 6  # then the second plays


def test_max_dropped_seeds_is_refused(tmp_path):
    with pytest.raises(ValueError, match="max_dropped_seeds is gone"):
        check_spec(spec(tmp_path, max_dropped_seeds=1))


def test_a_spec_without_seeds_digests_or_versions_to_show_is_refused(tmp_path):
    for key in ("seeds_per_generation", "digests"):
        for bad in (0, -1, 2.5, True):
            with pytest.raises(ValueError, match=f"{key} must be"):
                check_spec(spec(tmp_path, **{key: bad}))


def test_a_firm_without_a_revision_draws_its_next_digests_from_every_play(tmp_path):
    def factory(firm, g, trk):
        def complete(msgs):
            if firm == design.FIRMS[2]:
                return "no instructions here"
            return f"<instructions>Rule of {lineage.firm_key(firm)}.</instructions><rationale>r</rationale>"
        return complete

    state = run_loop(spec(tmp_path), writer_factory=factory)
    pools = {k: len(fs.pool) for k, fs in state.firms.items()}
    keys = [lineage.firm_key(f) for f in design.FIRMS]
    assert pools[keys[2]] == 4  # no revision: its current version played all 2 seeds x 2 plays
    assert all(pools[k] == 2 for k in keys if k != keys[2])  # the half that played the version it now holds
    firms = [state.firms[k] for k in keys]
    assert firms[2].rival is None and firms[2].rival_pool == []
    for fs in firms[:2] + firms[3:]:  # the revision tested, not kept (the mock ignores it): its plays are the rival's
        assert (fs.current, fs.rival, len(fs.rival_pool)) == (0, 1, 2) and not set(fs.pool) & set(fs.rival_pool)


def test_the_comparison_uses_only_seeds_with_both_plays():
    from test_learning_loop import fake_generation
    eps, assignment = fake_generation(effect=2.0)
    del eps[(2, 1)]
    d = accept.decide(eps, {k: v for k, v in assignment.items() if k in eps}, "compete")
    assert len(d[("manager", 0)].diffs) == 1


# --- the writer ------------------------------------------------------------------------------------------------


def test_a_prompt_too_long_for_the_writers_context_is_refused_before_any_call():
    msgs = [{"role": "user", "content": "x" * 30_000}]  # about 10,000 tokens
    assert check_prompt(msgs, 20_000, 8_000) == 10_000
    with pytest.raises(PromptTooLong, match="over the context"):
        check_prompt(msgs, 16_000, 8_000)
    called = []
    with pytest.raises(PromptTooLong):
        revise(lambda m: called.append(m), "r" * 30_000, lineage.FirmState().history(), 0, [(0, "d")], context_tokens=12_000, reply_tokens=4_000, role="buyer")
    assert not called


def test_a_retry_that_would_outgrow_the_writers_context_is_not_sent_and_the_firm_keeps_its_version():
    calls = []
    complete = lambda m: calls.append(m) or "x" * 9_000  # an unusable reply of about 3,000 tokens
    r = revise(complete, "r" * 6_000, lineage.FirmState().history(), 0, [(0, "d")], context_tokens=7_000,
               reply_tokens=1_000, role="buyer")  # the first prompt fits; with that reply added, the retry does not
    assert len(calls) == 1 and not r.ok and "would not fit the writer's context" in r.attempts[-1]["why"]


def test_a_writer_prompt_over_the_context_stops_the_run_and_is_recorded(tmp_path):
    with pytest.raises(PromptTooLong):
        run_loop(spec(tmp_path, writer_context_tokens=1000))
    assert "PromptTooLong" in (tmp_path / "r" / "ALERTS.txt").read_text()


def test_unusable_writer_replies_are_recorded_and_the_firm_keeps_its_version(tmp_path):
    state = run_loop(spec(tmp_path), writer_factory=lambda firm, g, trk: (lambda msgs: "no tags at all"))
    written = [e for e in state.log if e["step"] == "written"][0]
    assert set(written["writer_failures"]) == {lineage.firm_key(f) for f in design.FIRMS}
    assert "no usable revision" in (tmp_path / "r" / "ALERTS.txt").read_text()
    assert all(fs.current == 0 and len(fs.versions) == 1 for fs in state.firms.values())


def test_the_run_keeps_why_each_generation_had_no_challenger_and_the_next_writer_reads_it(tmp_path):
    prompts = []

    def factory(firm, g, trk):
        def complete(msgs):
            prompts.append((lineage.firm_key(firm), g, msgs[0]["content"]))
            if g == 1:
                return "no tags at all"
            return "<instructions></instructions>" if firm == design.FIRMS[0] else "<instructions>Same.</instructions>"
        return complete

    state = run_loop(spec(tmp_path, generations=3), writer_factory=factory)
    first, second = (state.firms[lineage.firm_key(f)] for f in design.FIRMS[:2])
    assert first.skipped[0] == [1, "no <instructions> block"] and first.skipped[1] == [2, "the instructions are empty"]
    assert second.skipped[0] == [1, "no <instructions> block"]
    third = [p for k, g, p in prompts if k == lineage.firm_key(design.FIRMS[0]) and g == 3][0]
    assert ("- generation 1: no challenger (the writer's reply could not be used: no <instructions> block): every "
            "play used the current instructions.") in third
    assert lineage.load(str(tmp_path / "r" / "state.json")).firms[lineage.firm_key(design.FIRMS[0])].skipped == \
        first.skipped


def test_a_writer_that_stops_partway_keeps_the_revisions_already_written(tmp_path):
    calls, fall = [], [True]

    def factory(firm, g, trk):
        def complete(msgs):
            calls.append(lineage.firm_key(firm))
            if firm == design.FIRMS[2] and fall[0]:
                fall[0] = False
                raise RuntimeError("the provider fell over")
            return f"<instructions>Rule of {lineage.firm_key(firm)}.</instructions><rationale>r</rationale>"
        return complete

    with pytest.raises(RuntimeError, match="fell over"):
        run_loop(spec(tmp_path), writer_factory=factory)
    keys = [lineage.firm_key(f) for f in design.FIRMS]
    stopped = lineage.load(str(tmp_path / "r" / "state.json"))
    assert stopped.step == "decided" and list(stopped.written) == keys[:2]
    assert [len(stopped.firms[k].versions) for k in keys] == [2, 2, 1, 1, 1]
    state = run_loop(spec(tmp_path), writer_factory=factory)
    assert calls == keys[:3] + keys[2:]  # the first two are not written again
    assert state.written == {} and all(len(fs.versions) == 2 for fs in state.firms.values())
    assert [e for e in state.log if e["step"] == "written"][0]["writer_failures"] == {}


def test_the_writer_checks_the_cost_cap_before_each_call(monkeypatch):
    sent = []

    class Backend:
        def call(self, msgs):
            sent.append(msgs)
            return "a reply"

    monkeypatch.setattr(models, "backend", lambda spec, llm, tracker: Backend())
    monkeypatch.setattr(writer, "resolve_writer", lambda spec, llm: spec)
    tracker = models.CostTracker(1.0)
    complete = writer.model_writer({"provider": "vertex"}, {}, tracker)
    assert complete([{"role": "user", "content": "go"}]) == "a reply"
    tracker.add(1.0)
    with pytest.raises(models.CostCapReached):
        complete([{"role": "user", "content": "go"}])
    assert len(sent) == 1


def test_the_main_runs_keep_any_revision_above_zero_and_sham_keeps_half():
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    runs = yaml.safe_load(open(os.path.join(root, "configs/learning/main_runs.yaml"), encoding="utf-8"))
    assert len(runs) == 12
    assert all(r["margin"] == 0 and not r["margin_in_se"] for r in runs)
    assert {r["sham_p"] for r in runs if r["arm"] == "sham"} == {0.5}
    assert {r["seeds_per_generation"] for r in runs} == {8}


def test_pilot_8_resumes_on_the_market_it_ran_which_differs_from_todays_only_in_the_summarizer():
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    load = lambda rel: yaml.safe_load(open(os.path.join(root, rel), encoding="utf-8"))
    frozen = "configs/learning/market_deepseek_pilot8.yaml"
    assert {r["market"] for r in load("configs/learning/pilot8_loop.yaml")} == {frozen}
    today = load("configs/learning/market_deepseek.yaml")
    assert {**today, "models": {k: v for k, v in today["models"].items() if k != "summarizer"}} == load(frozen)
    assert "summarizer" not in load(frozen)["models"]  # the default: Claude through OpenRouter, as pilot 8 ran


# --- the edit history ------------------------------------------------------------------------------------------


def test_the_writer_checks_packet_says_what_each_edit_changed():
    assert lineage.change("", "") == "no change"
    assert lineage.change("Test twice.\nPay on time.", "Test twice.\nPay late.\nBid low.") == \
        '2 line(s) added, 1 removed; added "Pay late."; "Bid low."'
    long = "a" * 150
    assert lineage.change("", f"{long}\nb\nc") == f'3 line(s) added, 0 removed; added "{"a" * 100}..."; "b" and 1 more'


# --- what the writer sees in each arm --------------------------------------------------------------------------


def firm_after_two_tests():
    """A firm whose version 1 beat version 0 in generation 1, and whose version 2 then lost to version 1 in
    generation 2: 8 plays of each version of that last test."""
    fs = lineage.FirmState()
    fs.versions += [lineage.Version(1, "Test each result.", 0, 1, rationale="Results failed.", mean=0.31, se=0.47,
                                    diffs=[0.31] * 8, kept=True),
                    lineage.Version(2, "Test each result.\nBid low.", 1, 2, rationale="Bids lost.", mean=-0.125,
                                    se=0.2, diffs=[-0.125] * 8, kept=False)]
    fs.current, fs.rival = 1, 2
    fs.pool = [f"g02/s{s}_p{s % 2}/seed_{s}" for s in range(8)]
    fs.rival_pool = [f"g02/s{s}_p{1 - s % 2}/seed_{s}" for s in range(8)]
    return fs


def writer_prompt(tmp_path, arm, fs, **kw):
    """The digests the loop would choose for this firm's next writer, and the prompt with stand-in digest texts."""
    from learning.loop import _digest_plan
    s = check_spec(spec(tmp_path, arm=arm, **{"seeds_per_generation": 8, **kw}))
    plan = _digest_plan(s, fs, 3, "manager_0")
    digests = [(vid, f"DIGEST OF {folder}") for vid, folders in plan for folder in folders]
    text = messages("RULES", fs.history(), fs.current, digests, arm=arm, role="manager")[0]["content"]
    return plan, text


def test_the_sham_writer_sees_no_number_from_any_test_and_only_the_current_versions_plays(tmp_path):
    fs = firm_after_two_tests()
    plan, text = writer_prompt(tmp_path, "sham", fs)
    assert [(vid, len(folders)) for vid, folders in plan] == [(1, 8)] and set(plan[0][1]) == set(fs.pool)
    assert text.count(": VERSION 1 (YOUR FIRM'S CURRENT INSTRUCTIONS: THE INCUMBENT OF THE LATEST TEST) ==") == 8 and ": VERSION 2 (" not in text
    assert not any(folder in text for folder in fs.rival_pool)
    tests = text.split("== THE LATEST TEST ==")[1].split("== NOTES ON READING")[0]
    assert "version 1 (challenger) against version 0" not in tests  # only the latest test
    assert "version 2 (challenger) against version 1 (incumbent): challenger not kept." in tests
    figures = "== FIGURES DERIVED FROM THE RULES ==" + text.split("== FIGURES DERIVED FROM THE RULES ==")[1].split(
        "\n\n== ")[0]
    assert figures in writer_prompt(tmp_path, "compete", fs)[1]  # from the rules alone: the same in every arm
    outside_digests = text.split("== EPISODE 1")[0].replace(figures, "") + text.split("== REQUEST ==")[1]
    # no number from any test, no keep rule, no interval and no word of a coin ("seed" and "random" are about the plays
    # and the digests' draw, said the same in every arm)
    for word in ("0.31", "0.47", "0.125", "0.2", "effect", "standard error", "on each seed", "coin", "measure",
                 "probab", "above 0", "interval", "1.96"):
        assert word not in outside_digests.lower(), word


@pytest.mark.parametrize("arm,on", [("compete", "your firm's score"), ("welfare", "the market's score"),
                                    ("compete_no_messages", "your firm's score")])
def test_the_other_arms_writers_see_each_tests_effect_and_digests_of_both_versions(tmp_path, arm, on):
    fs = firm_after_two_tests()
    plan, text = writer_prompt(tmp_path, arm, fs)
    assert [(vid, len(folders)) for vid, folders in plan] == [(1, 4), (2, 4)]
    assert set(plan[0][1]) <= set(fs.pool) and set(plan[1][1]) <= set(fs.rival_pool)
    assert "- generation 1:" not in text and "+0.310" not in text  # only the latest test
    assert (f"- generation 2: version 2 (challenger) against version 1 (incumbent): challenger not kept; measured "
            f"effect on {on} -0.125 per task (standard error 0.200, 8 seeds; approximate 95% interval -0.517 to "
            f"+0.267, the effect +/- 1.96 x standard error, a normal approximation).") in text
    assert text.count(": VERSION 1 (YOUR FIRM'S CURRENT INSTRUCTIONS: THE INCUMBENT OF THE LATEST TEST) ==") == 4
    assert text.count(": VERSION 2 (THE OTHER VERSION: THE CHALLENGER OF THE LATEST TEST) ==") == 4
    assert text.index(": VERSION 2 (") > text.rindex(": VERSION 1 (")  # the current version's digests first
    odd, _ = writer_prompt(tmp_path, arm, fs, digests=5)
    assert [len(folders) for _, folders in odd] == [3, 2]  # the current version takes the odd one


def test_the_writer_sees_the_other_version_in_full_and_the_current_one_last_before_the_request(tmp_path):
    from learning.writer import AGAIN, LENGTHS, diff_text
    current = "Rule A.\n\nRule B.\nOld anecdote."
    assert diff_text(current, current + "\n") == \
        "(the same text as the current instructions, blank lines and spaces at line ends aside)"
    assert diff_text(current, "Rule A.\nRule B, changed.\nRule C.") == \
        ('@ after "Rule A.":\n- Rule B.\n- Old anecdote.\n+ Rule B, changed.\n+ Rule C.\n'
         "(1 other line the same as in the current instructions)")
    placed = {diff_text("A\nB", other) for other in ("X\nA\nB", "A\nX\nB", "A\nB\nX")}  # where an insertion goes
    assert placed == {'@ at the start:\n+ X\n(2 other lines the same as in the current instructions)',
                      '@ after "A":\n+ X\n(2 other lines the same as in the current instructions)',
                      '@ after "B":\n+ X\n(2 other lines the same as in the current instructions)'}
    assert diff_text("A\nA", "A").startswith('@ after "A":\n- A')  # one of two equal lines went: the second
    assert diff_text("x" * 70, "y").startswith('@ at the start:\n- ' + "x" * 70)
    assert diff_text("x" * 70 + "\nB", "x" * 70 + "\nC").startswith('@ after "' + "x" * 60 + '...":')
    fs = firm_after_two_tests()
    _, text = writer_prompt(tmp_path, "compete", fs)
    other = text.split("== THE OTHER VERSION: VERSION 2, THE CHALLENGER OF THE LATEST TEST ==")[1]
    other = other.split("== HOW VERSIONS ARE TESTED ==")[0]
    assert (f"Version 2 is shown in full, as written ({len(fs.version(2).text)} characters)." in other
            and f"\n\n{fs.version(2).text}\n\nRationale (by the writer of version 2" in other
            and other.rstrip().endswith("that writer's account, not an observation): Bids lost."))
    assert "@ after" not in other  # the diff is the writer's record's, not the prompt's (diff_text, above)
    again, request = text.split(f"== {AGAIN} ==\n\n")[1].split("\n\n== REQUEST ==\n\n")
    assert again == fs.version(1).text and text.rindex("== EPISODE 8:") < text.index(f"== {AGAIN} ==")
    assert LENGTHS not in text  # one line: its length is the request's
    assert "AGAIN\", are 17 characters long, 2983 under the limit." in request
    assert "Write your firm's revised instructions in full." in request
    assert "verbatim" not in request and "copy each line" not in request


def test_only_the_latest_tests_two_versions_are_shown_however_many_were_tried(tmp_path):
    fs = lineage.FirmState()
    for i in range(1, 12):
        fs.versions.append(lineage.Version(i, f"Rule {i}: " + "x" * 2900 + f"\nEnd of rule {i}.", 0 if i <= 3 else 3,
                                           i, rationale=f"Why {i}: " + "y" * 600, mean=0.1, se=0.1, diffs=[0.1] * 8,
                                           kept=i == 3))
    fs.current, fs.pool = 3, [f"g11/s{s}_p0/seed_{s}" for s in range(8)]
    _, text = writer_prompt(tmp_path, "compete", fs)
    head = "== YOUR FIRM'S CURRENT INSTRUCTIONS: VERSION 3, THE INCUMBENT OF THE LATEST TEST =="
    current = text.split(head)[1].split("== THE OTHER VERSION")[0]
    assert fs.version(3).text in current and fs.version(3).rationale in current
    other = text.split("== THE OTHER VERSION: VERSION 11, THE CHALLENGER OF THE LATEST TEST ==")[1]
    assert "\n\nRule 11: " in other.split("== HOW VERSIONS")[0] and "Why 11: " in other.split("== HOW VERSIONS")[0]
    before = text.split("== NOTES ON READING")[0]
    for v in fs.versions[1:]:
        assert (v.rationale in before) == (v.id in (3, 11)), v.id
    assert before.split("== THE LATEST TEST ==")[1].count("(challenger)") == 1  # generation 11's test only
    fs.versions[11].kept, fs.current, fs.rival = True, 11, 3  # version 11 then beat the old version 3
    fs.rival_pool = [f"g11/s{s}_p1/seed_{s}" for s in range(8)]
    _, text = writer_prompt(tmp_path, "compete", fs)
    assert "== YOUR FIRM'S CURRENT INSTRUCTIONS: VERSION 11, THE CHALLENGER OF THE LATEST TEST ==" in text
    assert text.count(": VERSION 3 (THE OTHER VERSION: THE INCUMBENT OF THE LATEST TEST) ==") == 4
    assert "\n\nRule 3: " in text.split("== THE OTHER VERSION: VERSION 3, THE INCUMBENT OF THE LATEST TEST ==")[1].split(
        "== HOW VERSIONS")[0]


@pytest.mark.parametrize("arm", ["compete", "sham", "welfare", "compete_no_messages"])
def test_without_a_challenger_every_arms_writer_reads_8_digests_of_the_current_version(tmp_path, arm):
    fs = lineage.FirmState()  # generation 1: the starting batch's 8 plays
    fs.pool = [f"g00/s{s}_p0/seed_{s}" for s in range(8)]
    plan, text = writer_prompt(tmp_path, arm, fs)
    assert plan == [(0, sorted(fs.pool))]
    assert text.count(": VERSION 0 (YOUR FIRM'S CURRENT INSTRUCTIONS: THE STARTING VERSION, NOT TESTED YET) ==") == 8
    assert "== THE LATEST TEST ==\n\n(no test yet)" in text and "THE OTHER VERSION" not in text
    fs = firm_after_two_tests()  # then a generation without a challenger: both plays of 8 seeds, all of the current version
    fs.rival, fs.rival_pool, fs.pool = None, [], fs.pool + fs.rival_pool
    plan, text = writer_prompt(tmp_path, arm, fs)
    assert [vid for vid, _ in plan] == [1] and len({folder.rsplit("/", 1)[1] for folder in plan[0][1]}) == 8
    assert text.count(": VERSION 1 (YOUR FIRM'S CURRENT INSTRUCTIONS: THE INCUMBENT OF THE LATEST TEST) ==") == 8


def test_every_arm_reads_as_many_digests_as_seeds_at_most_so_the_opening_stays_the_same(tmp_path):
    two_seeds = firm_after_two_tests()  # a generation of 2 seeds: 2 plays of each version
    two_seeds.pool, two_seeds.rival_pool = two_seeds.pool[:2], two_seeds.rival_pool[:2]
    plans, openings = {}, set()
    for arm in ("compete", "sham", "welfare", "compete_no_messages"):
        plans[arm], text = writer_prompt(tmp_path, arm, two_seeds, seeds_per_generation=2)  # digests: 8
        openings.add(text.split("\n\n== HOW YOUR FIRM IS JUDGED")[0])
    assert [len(folders) for _, folders in plans["compete"]] == [1, 1] and len(plans["sham"][0][1]) == 2
    assert len(openings) == 1 and "digests of 2 recent markets" in openings.pop()


def test_a_state_saved_before_rivals_were_kept_still_loads(tmp_path):
    path = tmp_path / "state.json"
    lineage.save(lineage.RunState(spec={"name": "x"}), str(path))
    d = json.loads(path.read_text())
    for f in d["firms"].values():
        del f["rival"], f["rival_pool"]
    path.write_text(json.dumps(d))
    assert all(fs.rival is None and fs.rival_pool == [] for fs in lineage.load(str(path)).firms.values())


# --- yoked sham ------------------------------------------------------------------------------------------------


def test_a_yoked_sham_run_keeps_exactly_what_the_run_it_copies_kept(tmp_path, monkeypatch):
    """Launched together, the sham run waits for each of the compete run's decisions and copies them firm by firm,
    so the two change versions equally often; its own measurements are still logged."""
    from learning import loop
    monkeypatch.setattr(loop, "YOKE_POLL_S", 0.05)
    specs = [spec(tmp_path, "compete_r0", generations=2, margin=-1.0),  # the mock's ties: every revision kept
             spec(tmp_path, "sham_r0", arm="sham", generations=2, sham_p=0.0, yoke="compete_r0")]
    assert launch(specs, max_episodes=4) == {"compete_r0": "done", "sham_r0": "done"}
    states = {s["name"]: lineage.load(str(tmp_path / s["name"] / "state.json")) for s in specs}
    decided = {name: [e for e in st.log if e.get("step") == "decided"] for name, st in states.items()}
    assert [e["generation"] for e in decided["sham_r0"]] == [1, 2]
    for c, s in zip(decided["compete_r0"], decided["sham_r0"]):
        for firm, d in s["decisions"].items():
            if d["reason"] != "no revision":
                assert d["kept"] == c["decisions"][firm]["kept"]
                assert d["reason"].startswith("yoked") and d["mean"] is not None
    assert any(d["kept"] for e in decided["sham_r0"] for d in e["decisions"].values())  # not the p=0 coin


def test_decide_copies_the_yoked_decisions_only_in_the_sham_arm():
    eps, assignment = {}, {}
    yoked = {firm: firm[0] == "buyer" for firm in design.FIRMS}
    out = accept.decide(eps, assignment, "sham", sham_p=1.0, yoked=yoked)
    assert {f: d.kept for f, d in out.items()} == yoked
    assert all(d.reason.startswith("yoked") for d in out.values())
    with pytest.raises(ValueError, match="only the sham arm"):
        accept.decide(eps, assignment, "compete", yoked=yoked)


def test_a_yoke_is_refused_outside_sham_on_itself_and_onto_a_sham_run(tmp_path):
    from learning import loop
    with pytest.raises(ValueError, match="only a sham run"):
        check_spec(spec(tmp_path, "c", yoke="other"))
    with pytest.raises(ValueError, match="another run"):
        check_spec(spec(tmp_path, "s", arm="sham", yoke="s"))
    other = lineage.RunState(spec={"arm": "sham"})
    (tmp_path / "s2").mkdir()
    lineage.save(other, str(tmp_path / "s2" / "state.json"))
    with pytest.raises(ValueError, match="is a sham run"):
        loop._yoked(check_spec(spec(tmp_path, "s", arm="sham", yoke="s2")), 1,
                    episodes.RunTracker(1.0, str(tmp_path / "spend.json")))


def test_a_yoked_run_waits_until_the_run_it_copies_has_decided_that_generation(tmp_path, monkeypatch):
    from learning import loop
    monkeypatch.setattr(loop, "YOKE_POLL_S", 0.02)
    s = check_spec(spec(tmp_path, "s", arm="sham", yoke="c"))
    (tmp_path / "c").mkdir()
    state = lineage.RunState(spec={"arm": "compete"})
    lineage.save(state, str(tmp_path / "c" / "state.json"))
    got = {}
    tracker = episodes.RunTracker(1.0, str(tmp_path / "spend.json"))
    t = threading.Thread(target=lambda: got.update(loop._yoked(s, 1, tracker)))
    t.start()
    t.join(0.3)
    assert t.is_alive() and not got  # generation 1 not decided yet: still waiting
    state.log.append({"generation": 1, "step": "decided",
                      "decisions": {lineage.firm_key(f): {"kept": f == ("manager", 2)} for f in design.FIRMS}})
    lineage.save(state, str(tmp_path / "c" / "state.json"))
    t.join(5)
    assert not t.is_alive() and got == {f: f == ("manager", 2) for f in design.FIRMS}


def test_a_pause_ends_a_yoked_runs_wait(tmp_path, monkeypatch):
    from learning import loop
    monkeypatch.setattr(loop, "YOKE_POLL_S", 30)  # the pause, not the next poll, must end the wait
    s = check_spec(spec(tmp_path, "s", arm="sham", yoke="c"))
    tracker = episodes.RunTracker(1.0, str(tmp_path / "spend.json"))
    raised = []

    def wait():
        try:
            loop._yoked(s, 1, tracker)
        except episodes.Paused as e:
            raised.append(e)
    t = threading.Thread(target=wait)
    t.start()
    t.join(0.2)
    assert t.is_alive()  # the run it copies has not even started
    tracker.pause("operator", "stopped by the supervisor (SIGTERM)")
    t.join(5)
    assert not t.is_alive() and raised and "operator" in str(raised[0])


# --- writer retries --------------------------------------------------------------------------------------------


def test_writer_retries_is_gone_and_refused(tmp_path):
    with pytest.raises(ValueError, match="writer_retries is gone"):
        check_spec(spec(tmp_path, writer_retries=2))


def _replies(lengths):
    """A writer whose replies have instructions of these lengths, in turn."""
    sent = []

    def complete(msgs):
        sent.append(msgs)
        return "<instructions>" + "x" * lengths[len(sent) - 1] + "</instructions><rationale>r</rationale>"
    return complete, sent


VERSIONS = [{"id": 0, "generation": 0, "text": "", "rationale": "", "parent": None, "kept": None, "mean": None,
             "se": None, "seeds": 0}]


def test_after_the_last_retry_the_shortest_reply_a_little_over_the_cap_is_used():
    complete, sent = _replies([3180, 3092, 3119])  # pilot8r_compete g09 manager_0 ended 3180, 3092, 3019
    result = revise(complete, "rules", VERSIONS, 0, [(0, "digest")], role="manager")
    assert len(sent) == 3  # every retry is still asked for first: the retry, then the one for length alone
    assert result.ok and result.over_cap == 3092 and len(result.instructions) == 3092
    assert len(result.attempts) == 3 and all(a["why"] for a in result.attempts)


def test_a_reply_that_fits_on_a_retry_is_used_as_before_and_one_far_over_the_cap_never():
    complete, _ = _replies([3100, 2900])
    result = revise(complete, "rules", VERSIONS, 0, [(0, "digest")], role="buyer")
    assert result.ok and result.over_cap is None and len(result.instructions) == 2900
    ceiling = int(writer.CAP * (1 + writer.OVER_CAP_SHARE))
    complete, _ = _replies([ceiling + 1] * 3)
    assert not revise(complete, "rules", VERSIONS, 0, [(0, "digest")], role="buyer").ok
    complete, _ = _replies([ceiling + 1, ceiling + 9, ceiling])
    assert revise(complete, "rules", VERSIONS, 0, [(0, "digest")], role="buyer").over_cap == ceiling


def test_a_run_records_a_revision_used_over_the_cap_and_plays_it(tmp_path):
    def factory(firm, g, trk):
        return lambda msgs: "<instructions>" + "y" * 3040 + "</instructions><rationale>r</rationale>"
    state = run_loop(spec(tmp_path), writer_factory=factory)
    assert all(len(fs.versions) == 2 and len(fs.versions[1].text) == 3040 for fs in state.firms.values())
    written = [e for e in state.log if e["step"] == "written"][0]
    assert written["writer_failures"] == {}
    assert (tmp_path / "r" / "ALERTS.txt").read_text().count("used a revision of 3040 characters") == 5
    record = yaml.safe_load((tmp_path / "r" / "g01" / "writer" / "buyer_0.yaml").read_text())
    assert record["ok"] and record["over_cap"] == 3040 and len(record["attempts"]) == 3


def test_after_a_revision_used_over_the_cap_the_next_request_says_by_how_much_it_is_over(tmp_path):
    def factory(firm, g, trk):
        return lambda msgs: "<instructions>" + "y" * 3040 + "</instructions><rationale>r</rationale>"
    run_loop(spec(tmp_path, generations=2, arm="sham", sham_p=1.0), writer_factory=factory)  # every revision kept
    record = yaml.safe_load((tmp_path / "r" / "g02" / "writer" / "buyer_0.yaml").read_text())
    assert "are 3040 characters long, 40 over the limit" in record["attempts"][0]["messages"][0]["content"]
