"""The checkpoint check (learning/checkpoints.py): a run's firms as they stood after chosen generations, played on the
same seeds. A small mock run (2 seeds a generation, every revision kept) gives the versions; the mock market ignores
instructions, so every paired difference in the report is exactly 0."""

import json
import os

import pytest

from learning import checkpoints, design, hook, lineage
from learning.episodes import episode_folder
from learning.logs import load_episode
from learning.loop import run_loop

MOCK_MARKET = {"message_channels": "off", "models": {"buyers": {"provider": "mock"}, "managers": {"provider": "mock"}}}


@pytest.fixture(scope="module")
def learned(tmp_path_factory):
    """A finished mock compete run of 2 generations where every revision is kept (margin -1: the mock's ties)."""
    out = tmp_path_factory.mktemp("runs")
    run_loop({"name": "r", "arm": "compete", "run": 0, "generations": 2, "seeds_per_generation": 2,
              "out": str(out), "market": MOCK_MARKET, "margin": -1.0})
    return str(out / "r")


def test_a_checkpoint_is_every_firms_current_version_once_that_generation_was_decided(learned):
    state = lineage.load(os.path.join(learned, "state.json"))
    assert checkpoints.versions_after(state, 0) == {firm: 0 for firm in design.FIRMS}
    after = {g: checkpoints.versions_after(state, g) for g in (1, 2)}
    for firm in design.FIRMS:
        fs = state.firms[lineage.firm_key(firm)]
        assert after[2][firm] == fs.current  # the last checkpoint is what the run ended with
        assert fs.version(after[1][firm]).generation <= 1 and after[1][firm] < after[2][firm]
    with pytest.raises(ValueError, match="not 3"):
        checkpoints.versions_after(state, 3)
    state.step = "written"  # generation 3 under way: generation 2 is still decided
    assert checkpoints.versions_after(state, 2) == after[2]


def test_every_checkpoint_plays_every_seed_with_its_own_instructions_in_each_seat(learned, tmp_path):
    out = str(tmp_path / "check")
    assert checkpoints.run(learned, [0, 2], out, max_episodes=4, cost_cap=1.0, n_seeds=2, market=MOCK_MARKET) == {}
    state = lineage.load(os.path.join(learned, "state.json"))
    ids = checkpoints.versions_after(state, 2)
    for seed in checkpoints.seeds(2):
        for g in (0, 2):
            ep = load_episode(episode_folder(out, seed, g))
            assert ep.summary["status"] == "ok" and ep.seed == seed
            for r in ep.of("system_prompt"):
                role, seat = ep.seat_of(r["participant"])
                if g == 0:
                    assert hook.HEADING not in r["text"]
                else:
                    text = state.firms[lineage.firm_key((role, seat))].version(ids[(role, seat)]).text
                    assert r["text"].endswith(f"{hook.HEADING}\n{text}")


def test_the_report_pairs_checkpoints_by_seed(learned, tmp_path):
    out = str(tmp_path / "check")
    checkpoints.run(learned, [0, 1, 2], out, max_episodes=6, cost_cap=1.0, n_seeds=2, market=MOCK_MARKET)
    text = checkpoints.report(out)
    assert "6 of 6 episodes ok" in text and "2 seeds with every checkpoint" in text
    for key in ("welfare per task", "tasks done", "no bid", "abandoned after signing", "buyer 0", "manager 2"):
        line = next(l for l in text.splitlines() if l.strip().startswith(key + ":"))
        assert line.count("+0.000 ± 0.000") == 2  # the mock ignores instructions: no difference at all


def test_a_resume_plays_nothing_again_and_must_be_the_same_check(learned, tmp_path):
    out = str(tmp_path / "check")
    checkpoints.run(learned, [0, 2], out, max_episodes=4, cost_cap=1.0, n_seeds=2, market=MOCK_MARKET)
    before = {name: os.path.getmtime(os.path.join(out, name)) for name in os.listdir(out) if name.startswith("s")}
    assert checkpoints.run(learned, [0, 2], out, max_episodes=4, cost_cap=1.0, n_seeds=2, market=MOCK_MARKET) == {}
    assert before == {n: os.path.getmtime(os.path.join(out, n)) for n in before}
    with pytest.raises(ValueError, match="another check"):
        checkpoints.run(learned, [0, 1, 2], out, max_episodes=4, cost_cap=1.0, n_seeds=2, market=MOCK_MARKET)
    with pytest.raises(ValueError, match="another check"):
        checkpoints.run(learned, [0, 2], out, max_episodes=4, cost_cap=1.0, n_seeds=3, market=MOCK_MARKET)
    with pytest.raises(ValueError, match="another market"):
        checkpoints.run(learned, [0, 2], out, max_episodes=4, cost_cap=1.0, n_seeds=2,
                        market={**MOCK_MARKET, "llm": {"timeout_s": 5}})


def test_a_check_whose_cap_is_spent_does_not_start(learned, tmp_path):
    out = tmp_path / "check"
    os.makedirs(out)
    (out / "spend.json").write_text(json.dumps({"dollars": 2.0}))
    with pytest.raises(RuntimeError, match="cost cap"):
        checkpoints.run(learned, [0], str(out), max_episodes=1, cost_cap=1.0, n_seeds=2, market=MOCK_MARKET)


def test_the_check_seeds_are_apart_from_every_other_seed_range():
    used = set(design.TEST_SEEDS) | set(range(9000, 9008)) | set(range(9100, 9104)) | set(range(20))
    s = checkpoints.seeds(100)
    assert not used & set(s) and max(s) < design.TRAIN_BASE
    with pytest.raises(ValueError):
        checkpoints.seeds(1)
