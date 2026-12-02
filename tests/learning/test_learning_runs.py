"""Running for real: spend kept across resumes, the episode cap across runs, failed episodes, the writer's prompt
size and failures, and the edit history. Small mock runs (2 seeds a generation) keep these fast."""

import json
import os
import random
import threading

import pytest

from learning import accept, design, episodes, hook, lineage
from learning.launch import launch
from learning.logs import load_episode
from learning.loop import check_spec, run_loop
from learning.writer import PromptTooLong, check_prompt, history_text, revise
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
    assert out["good"] == "done" and out["bad"].startswith("stopped: RuntimeError: cost cap")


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
    with open(os.path.join(folder, "log.jsonl"), "a", encoding="ascii") as f:
        f.write(json.dumps({"n": 1, "type": "summary_failed", "error": "giving up on 'x' after 6 attempts"}) + "\n")
    assert episodes.connection_lost(folder)
    said = []
    failed = episodes.run_plays(MOCK_MARKET, [(3, 1, {})], str(tmp_path), 1,
                                episodes.RunTracker(1.0, str(tmp_path / "spend.json")), say=said.append)
    assert failed == {} and "set aside" in said[0]
    assert market_run.read_summary(folder)["status"] == "ok" and not episodes.connection_lost(folder)
    assert (tmp_path / episodes.SET_ASIDE / "s3_p1.1").is_dir()


def test_an_episode_that_keeps_failing_stops_the_run_or_drops_its_seed_when_allowed(tmp_path, monkeypatch):
    seed = design.train_seeds(0, 1, 2)[1]
    failing(monkeypatch, f"g01/s{seed}_p1", times=None)
    with pytest.raises(RuntimeError, match="episodes not ok"):
        run_loop(spec(tmp_path))
    assert lineage.load(str(tmp_path / "r" / "state.json")).step == "written"  # a resume plays it again
    state = run_loop(spec(tmp_path, max_dropped_seeds=1))
    assert state.step == "decided" and state.log[-1]["dropped_seeds"] == [seed]
    alerts = (tmp_path / "r" / "ALERTS.txt").read_text()
    assert "stopped" in alerts and f"dropped seeds [{seed}]" in alerts
    for fs in state.firms.values():
        assert all(len(v.diffs) == 1 for v in fs.versions if v.kept is not None)  # only the complete seed
        assert all(f"s{seed}_" not in folder for folder in fs.pool)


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
        revise(lambda m: called.append(m), "r" * 30_000, "", [], ["d"], context_tokens=12_000, reply_tokens=4_000)
    assert not called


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


# --- the edit history ------------------------------------------------------------------------------------------


def test_the_history_says_what_each_edit_changed():
    assert lineage.change("", "") == "no change"
    assert lineage.change("Test twice.\nPay on time.", "Test twice.\nPay late.\nBid low.") == \
        '2 line(s) added, 1 removed; added "Pay late."; "Bid low."'
    long = "a" * 150
    assert lineage.change("", f"{long}\nb\nc") == f'3 line(s) added, 0 removed; added "{"a" * 100}..."; "b" and 1 more'
    text = history_text([{"generation": 2, "rationale": "r", "mean": 0.1, "kept": False,
                          "change": '1 line(s) added, 0 removed; added "Bid low."'}])
    assert 'Change: 1 line(s) added, 0 removed; added "Bid low.".' in text
