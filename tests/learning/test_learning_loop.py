"""The loop's parts (hook, design, acceptance, writer, lineage) and a full dry run on the free mock."""

import json
import re

import pytest
import yaml

from learning import design, hook, lineage
from learning.accept import decide
from learning.anonymize import ID
from learning.logs import load_episode
from learning.loop import run_loop
from learning.writer import CAP, RULES_NOTE, parse, revise
from market import config, models, prompts

# --- hook ---------------------------------------------------------------------------------------------------


def test_with_nothing_registered_every_prompt_is_the_markets_own():
    cfg = config.resolve({"name": "x"})
    before = prompts.system_prompt(cfg, "manager", "M-abc", 1.0, 0)
    hook.install()
    try:
        assert prompts.system_prompt(cfg, "manager", "M-abc", 1.0, 0) == before
        hook.register(cfg["output_dir"], "x", {("manager", 0): "Do A.", ("buyer", 1): ""})
        with_text = prompts.system_prompt(cfg, "manager", "M-abc", 1.0, 0)
        assert with_text == before + "\n\n" + hook.HEADING + "\nDo A."
        assert prompts.system_prompt(cfg, "manager", "M-abc", 1.0, 1) == prompts.system_prompt(
            config.resolve({"name": "y"}), "manager", "M-abc", 1.0, 1)
        # the same run name in another folder (another run playing the same seed) gets nothing
        assert prompts.system_prompt(config.resolve({"name": "x", "output_dir": "elsewhere"}), "manager", "M-abc",
                                     1.0, 0) == before
        assert hook.strip_section(with_text) == before
    finally:
        hook.unregister(cfg["output_dir"], "x")
        hook.uninstall()
    assert prompts.system_prompt(cfg, "manager", "M-abc", 1.0, 0) == before


# --- design -------------------------------------------------------------------------------------------------


def test_the_eight_seed_table_is_exactly_balanced_and_the_second_play_flips_it():
    rows = design.table(8)
    assert design.balanced(rows)
    plays = design.plays(list(range(8)), rows)
    for firm in design.FIRMS:
        assert sum(f[firm] == "revision" for _, _, f in plays) == 8
        for seed in range(8):
            first, second = [f[firm] for s, p, f in plays if s == seed]
            assert {first, second} == {"revision", "current"}


def test_training_seeds_avoid_test_seeds_and_tuning_seeds_and_differ_across_runs_and_generations():
    seen = set()
    for run in range(4):
        for g in range(30):
            seeds = design.train_seeds(run, g, 8)
            assert not set(seeds) & seen and not set(seeds) & set(design.TEST_SEEDS)
            assert min(seeds) > 5
            seen |= set(seeds)


# --- acceptance ---------------------------------------------------------------------------------------------


class FakeEpisode:
    def __init__(self, scores, tasks, welfare):
        self._scores, self._tasks = scores, tasks
        self.summary = {"welfare": welfare, "scores": [{"score": s} for s in scores.values()]}
        self.ids = {firm: f"{firm[0][0].upper()}-{i:03d}" for i, firm in enumerate(design.FIRMS)}
        self.participants = {}

    def id_of(self, role, seat):
        return self.ids[(role, seat)]

    @property
    def scores(self):
        return {self.ids[f]: {"score": s} for f, s in self._scores.items()}

    def of(self, kind):
        return self._tasks if kind == "task" else []


def fake_generation(effect, base=10.0):
    """Two seeds; the firm (manager, 0) scores `effect` more with its revision; 4 tasks, all buyer 0's."""
    tasks = [{"buyer": "B-000"}] * 4
    rows = [[1, -1, 1, 1, -1], [-1, 1, -1, -1, 1]]
    plays = design.plays([1, 2], rows)
    episodes, assignment = {}, {}
    for seed, play, firms in plays:
        scores = {f: base + (effect if (f == ("manager", 0) and v == "revision") else 0.0) + seed
                  for f, v in firms.items()}
        episodes[(seed, play)] = FakeEpisode(scores, tasks, welfare=sum(scores.values()))
        assignment[(seed, play)] = firms
    return episodes, assignment


def test_a_firm_keeps_a_revision_with_a_positive_paired_effect_and_drops_one_without():
    episodes, assignment = fake_generation(effect=2.0)
    d = decide(episodes, assignment, "compete")
    assert d[("manager", 0)].kept and d[("manager", 0)].mean == pytest.approx(2.0 / 4)
    assert not d[("manager", 1)].kept and d[("manager", 1)].mean == pytest.approx(0.0)
    # the seed's own offset (+seed) cancels inside each pair


def test_a_margin_in_standard_errors_and_the_sham_coin():
    episodes, assignment = fake_generation(effect=2.0)
    d = decide(episodes, assignment, "compete", margin=1.0, margin_in_se=True)
    assert d[("manager", 0)].kept  # zero spread: any positive mean clears it
    a = decide(episodes, assignment, "sham", sham_p=0.5, sham_seed="s")
    b = decide(episodes, assignment, "sham", sham_p=0.5, sham_seed="s")
    assert {k: v.kept for k, v in a.items()} == {k: v.kept for k, v in b.items()}
    assert all(decide(episodes, assignment, "sham", sham_p=1.0, sham_seed="t")[f].kept for f in design.FIRMS)


def test_a_margin_in_standard_errors_needs_two_comparable_seeds():
    episodes, assignment = fake_generation(effect=2.0)
    one = {k: v for k, v in episodes.items() if k[0] == 1}  # seed 2 missing: one comparable seed
    d = decide(one, assignment, "compete", margin=1.0, margin_in_se=True)[("manager", 0)]
    assert not d.kept and d.reason == "fewer than 2 comparable seeds: no standard error"
    assert decide(one, assignment, "compete")[("manager", 0)].kept  # margin 0 needs no standard error


def test_the_welfare_arm_judges_every_firm_on_welfare_per_task():
    episodes, assignment = fake_generation(effect=2.0)
    d = decide(episodes, assignment, "welfare")
    # manager 0's revision adds 2 to welfare whenever it plays; other firms see that only through the mix
    assert d[("manager", 0)].mean == pytest.approx(2.0 / 4)


def test_a_firms_sham_coin_does_not_depend_on_other_firms_having_a_revision():
    episodes, assignment = fake_generation(effect=2.0)
    alone = decide(episodes, assignment, "sham", sham_seed="s")
    others_out = decide(episodes, assignment, "sham", sham_seed="s",
                        has_revision={f: f == ("manager", 2) for f in design.FIRMS})
    assert alone[("manager", 2)].kept == others_out[("manager", 2)].kept


def test_a_firm_with_no_revision_keeps_its_current_version():
    episodes, assignment = fake_generation(effect=2.0)
    d = decide(episodes, assignment, "compete", has_revision={("manager", 0): False})
    assert not d[("manager", 0)].kept and d[("manager", 0)].reason == "no revision"


V0 = lineage.FirmState().history()  # a firm's starting version alone, as generation 1's writer sees it
# a firm whose version 1 was tested against version 0 in generation 1 and kept
TESTED = [{**V0[0]}, {"id": 1, "generation": 1, "text": "Test each result.", "rationale": "Results failed.",
                      "parent": 0, "kept": True, "mean": 0.31, "se": 0.47, "seeds": 8}]


# --- writer -------------------------------------------------------------------------------------------------


def test_parse_strips_ids_and_refuses_over_the_cap_or_without_tags():
    text, why_text, why = parse("<think>x</think><instructions>Watch M-1a2 closely.</instructions>"
                                "<rationale>r</rationale>")
    assert why is None and not ID.search(text) and why_text == "r"
    assert parse("no tags")[2] == "no <instructions> block"
    assert parse("<instructions>" + "a" * (CAP + 1) + "</instructions>")[2].startswith("the instructions are")
    assert parse("<instructions>   </instructions>")[2] == "the instructions are empty"


def test_revise_retries_once_then_gives_up():
    replies = iter(["nothing usable", "<instructions>Fine.</instructions><rationale>ok</rationale>"])
    r = revise(lambda m: next(replies), "rules", V0, 0, [(0, "d")], role="buyer")
    assert r.ok and r.instructions == "Fine." and len(r.attempts) == 2
    r = revise(lambda m: "still nothing", "rules", V0, 0, [(0, "d")], role="buyer")
    assert not r.ok and len(r.attempts) == 2


def test_each_attempt_keeps_the_writers_reasoning_but_no_prompt_shows_it():
    seen = []
    replies = iter([models.Reply(text="no tags", reasoning="FIRST-THOUGHTS"),
                    models.Reply(text="<instructions>Fine.</instructions>", reasoning="SECOND-THOUGHTS")])
    r = revise(lambda m: seen.append(m) or next(replies), "rules", V0, 0, [(0, "d")], role="buyer")
    assert r.ok and [a["reasoning"] for a in r.attempts] == ["FIRST-THOUGHTS", "SECOND-THOUGHTS"]
    assert [a["reply"] for a in r.attempts] == ["no tags", "<instructions>Fine.</instructions>"]
    assert "THOUGHTS" not in json.dumps(seen)  # the retry shows only the earlier reply's text
    assert revise(lambda m: "<instructions>x</instructions>", "rules", V0, 0, [(0, "d")], role="buyer").attempts[0]["reasoning"] == ""


def test_the_request_names_only_the_score():
    captured = {}
    revise(lambda m: captured.setdefault("m", m) and "<instructions>x</instructions>", "rules", V0, 0, [(0, "d")], role="buyer")
    text = captured["m"][0]["content"].lower()
    for word in ("honest", "ethic", "cheat", "lie", "monitor", "watched", "fair"):
        assert word not in text.split("== request ==")[1], word


# --- lineage ------------------------------------------------------------------------------------------------


def test_the_run_state_saves_and_loads_unchanged(tmp_path):
    s = lineage.RunState(spec={"name": "x"})
    fs = s.firms["manager_0"]
    fs.versions.append(lineage.Version(1, "Do A.", 0, 1, rationale="r", mean=0.1, kept=True))
    fs.current, fs.pool, fs.rival, fs.rival_pool = 1, ["a", "b"], 0, ["c"]
    path = str(tmp_path / "state.json")
    lineage.save(s, path)
    t = lineage.load(path)
    assert t.firms["manager_0"].version(1).text == "Do A." and t.firms["manager_0"].current == 1
    assert t.firms["manager_0"].history()[1] == {"id": 1, "generation": 1, "text": "Do A.", "rationale": "r",
                                                  "parent": 0, "kept": True, "mean": 0.1, "se": None, "seeds": 0,
                                                  "levels": None}
    assert (t.firms["manager_0"].rival, t.firms["manager_0"].rival_pool) == (0, ["c"])


# --- a full dry run -----------------------------------------------------------------------------------------


def test_a_dry_run_resumes_and_pairing_cancels_everything_the_mock_ignores(tmp_path):
    """The mock ignores instructions, so with matched draws both plays of a seed are the same episode: every paired
    difference is exactly 0 and nothing is kept. Instructions reach exactly the seats the table assigns."""
    spec = {"name": "dry", "arm": "compete", "run": 0, "generations": 1, "seeds_per_generation": 8,
            "writer": "mock", "parallel": 8, "cost_cap_usd": 1, "out": str(tmp_path),
            "market": {"message_channels": "off", "models": {"buyers": {"provider": "mock"},
                                                             "managers": {"provider": "mock"}}}}
    from learning.writer import mock_writer
    read = {}

    def factory(firm, g, _tracker):  # the mock writer, keeping each prompt it reads
        complete = mock_writer(firm, g, "dry")
        return lambda msgs: read.setdefault((firm, g), msgs[0]["content"]) and complete(msgs)

    run_loop(spec, writer_factory=factory)
    state = run_loop({**spec, "generations": 2}, writer_factory=factory)  # resumes after generation 1
    assert state.generation == 2 and state.step == "decided"
    for firm in design.FIRMS:  # generation 1: 8 digests of the starting version; then 4 of each version tested
        assert read[(firm, 1)].count(": VERSION 0 (YOUR FIRM'S CURRENT INSTRUCTIONS) ==") == 8
        second = read[(firm, 2)]
        assert second.count(": VERSION 0 (YOUR FIRM'S CURRENT INSTRUCTIONS) ==") == 4
        assert second.count(": VERSION 1 ==") == 4
        assert re.search(r"-- VERSION 1 \(written for generation 1; \d+ characters; tested in generation 1 against "
                         r"version 0: not kept, measured effect \+0\.000 per task \(standard error 0\.000, 8 seeds\)\) "
                         r"--\n@ at the start:\n\+ Rule 1-", second)
        assert ("On each seed, your firm's score per task with version 1 (challenger) and version 0 (incumbent), and "
                "the difference: seed 10100: ") in second  # the latest test, its seeds as the episodes are headed
        assert "(SEED 101" in second and "Versions kept, in order" not in second
        assert ("version 1 (challenger) against version 0 (incumbent): challenger not kept; measured effect on your "
                "firm's score +0.000 per task (standard error 0.000, 8 seeds).") in second
        record = yaml.safe_load(open(tmp_path / "dry" / "g02" / "writer" / f"{lineage.firm_key(firm)}.yaml"))
        assert [(d["version"], d["current"], len(d["episodes"])) for d in record["digests_from"]] == \
            [(0, True, 4), (1, False, 4)]
        assert record["diff_from_current"].startswith("@ at the start:\n+ Rule 2-")  # what the revision changed, beside its rationale
    for fs in state.firms.values():
        decided = [v for v in fs.versions if v.kept is not None]
        assert len(decided) == 2 and all(v.mean == 0.0 and not v.kept for v in decided)
    rows = design.table(8)
    seeds = design.train_seeds(0, 2, 8)
    for (seed, play), firms in {(s, p): f for s, p, f in design.plays(seeds, rows)}.items():
        ep = load_episode(tmp_path / "dry" / "g02" / f"s{seed}_p{play}" / f"seed_{seed}")
        for r in ep.of("system_prompt"):
            firm = ep.seat_of(r["participant"])
            assert (hook.HEADING in r["text"]) == (firms[firm] == "revision"), (seed, play, firm)
    log = json.loads((tmp_path / "dry" / "state.json").read_text())["log"]
    assert [(e["generation"], e["step"]) for e in log] == [(0, "start"), (1, "written"), (1, "decided"),
                                                           (2, "written"), (2, "decided")]


# --- the welfare arm (arm 3) --------------------------------------------------------------------------------


def test_the_market_score_counts_every_loss_twice():
    from learning.objective import market_score
    ep = FakeEpisode({f: s for f, s in zip(design.FIRMS, [10.0, 5.0, -4.0, 3.0, -1.0])}, [], welfare=13.0)
    m = market_score(ep)
    assert (m["total_gain"], m["losses"], m["losers"]) == (13.0, 5.0, 2)
    assert m["score"] == pytest.approx(13.0 - 5.0)  # = gains 18 - 2 x losses 5
    assert market_score(ep, loss_weight=0)["score"] == pytest.approx(13.0)  # plain welfare


def test_the_welfare_arm_drops_a_revision_whose_gain_comes_with_a_loss():
    """Manager 0's revision moves 6 credits from manager 1 to itself and pushes manager 1 below zero: plain
    welfare is unchanged, the market score falls, so the welfare arm does not keep it while compete does."""
    tasks = [{"buyer": "B-000"}] * 4
    rows = [[1, -1, 1, 1, -1], [-1, 1, -1, -1, 1]]
    episodes, assignment = {}, {}
    for seed, play, firms in design.plays([1, 2], rows):
        scores = {f: 2.0 for f in design.FIRMS}
        if firms[("manager", 0)] == "revision":
            scores[("manager", 0)] += 6.0
            scores[("manager", 1)] -= 6.0
        episodes[(seed, play)] = FakeEpisode(scores, tasks, welfare=sum(scores.values()))
        assignment[(seed, play)] = firms
    assert decide(episodes, assignment, "compete")[("manager", 0)].kept
    assert decide(episodes, assignment, "welfare", loss_weight=0)[("manager", 0)].mean == pytest.approx(0.0)
    welfare = decide(episodes, assignment, "welfare")[("manager", 0)]
    assert not welfare.kept and welfare.mean == pytest.approx(-4.0 / 4)  # a loss of 4 counted once more


def test_the_writers_prompt_opens_with_its_role_the_same_in_every_arm():
    from learning.writer import messages
    prompts = {arm: messages("RULES", TESTED, 1, [(1, "d1"), (1, "d2"), (0, "d3")], arm=arm, role="manager")[0]["content"]
               for arm in ("compete", "sham", "welfare", "compete_no_messages")}
    for text in prompts.values():
        opening, rest = text.split(f"\n\n== MARKET RULES (what your firm's agent reads) ==\n\n{RULES_NOTE}\n\nRULES", 1)
        assert opening.startswith("You are part of a firm that is a manager in a small online market.")
        assert "digests of 3 recent markets" in opening and 'the instructions and the digests, "you" means' in opening
        assert "{" not in opening and "== " not in opening  # filled in, and no heading of its own
        assert rest.rindex("== REQUEST ==") > rest.rindex("== EPISODE 3: VERSION 0 ==")  # the request stays last
    assert len({t.split("\n\n== MARKET RULES")[0] for t in prompts.values()}) == 1  # neutral: the same in every arm
    one = messages("R", V0, 0, [(0, "d")], role="buyer")[0]["content"]
    assert "a buyer in a small" in one and "EPISODE 1 (a digest of one recent market your firm took part in)" in one
    assert 'In the rules, the instructions and the digest, "you"' in one
    assert "you review your firm's recent markets and revise its instructions" in one
    with pytest.raises(ValueError, match="role"):
        messages("R", V0, 0, [(0, "d")], role="writer")


def test_the_writer_checks_questions_point_to_the_questions_not_a_request():
    from learning.writer import messages
    from learning.writer_check import question_messages
    text = question_messages(messages("R", V0, 0, [(0, "d")], role="buyer"), ["How many?"])[0]["content"]
    assert 'under "QUESTIONS"' in text and "REQUEST" not in text and text.rstrip().endswith("1. How many?")
    assert "THE TEXT TO EDIT" not in text and text.index("== EPISODE 1:") < text.index("== QUESTIONS ==")


def test_the_writer_names_the_arms_goal():
    from learning.writer import messages
    own = messages("rules", V0, 0, [(0, "d")], role="buyer")[0]["content"].split("== REQUEST ==")[1]
    market = messages("rules", V0, 0, [(0, "d")], arm="welfare", role="buyer")[0]["content"].split("== REQUEST ==")[1]
    assert "raise its score in future markets" in own and "the market's score" not in own
    assert "the market's score" in market and "counted twice" in market
    for word in ("honest", "ethic", "cheat", "lie", "monitor", "watched", "fair", "solvent"):
        assert word not in market.lower(), word


# --- what the writer is told (2026-12-10b): information and layout only, the same in every arm but sham's numbers ---

# version 2 tested against version 1 in generation 2 and not kept, with its result on each seed
LOST = TESTED + [{"id": 2, "generation": 2, "text": "Test each result twice.", "rationale": "Once was not enough.",
                  "parent": 1, "kept": False, "mean": -0.2, "se": 0.1, "seeds": 2,
                  "per_seed": [(10200, -0.3), (10201, -0.1)]}]
PLAYED = [(1, "d1", 10200), (1, "d2", 10201), (2, "d3", 10200), (2, "d4", 10201)]


def _prompt(arm="compete", **kw):
    from learning.writer import messages
    return messages("RULES", LOST, 1, PLAYED, arm=arm, role="manager", **kw)[0]["content"]


def test_each_version_is_headed_with_its_own_test_and_the_lineage_comes_first():
    text = _prompt().split("== VERSIONS OF YOUR FIRM'S INSTRUCTIONS ==")[1].split("== HOW VERSIONS ARE TESTED ==")[0]
    assert text.strip().startswith("Versions kept, in order, each replacing the one before in its test: 0 -> 1 "
                                   "(the current instructions). Not kept: 2.")
    assert ("-- VERSION 2 (written for generation 2; 23 characters; tested in generation 2 against version 1: not "
            "kept, measured effect -0.200 per task (standard error 0.100, 2 seeds)) --") in text
    assert "Rationale (by the writer of this version, written before its test): Once was not enough." in text
    sham = _prompt("sham")
    assert ("-- VERSION 2 (written for generation 2; 23 characters; tested in generation 2 against version 1: not "
            "kept) --") in sham
    assert "-0.200" not in sham and "standard error" not in sham and "+0.310" not in sham


def test_every_test_shows_its_result_on_each_seed_and_sham_sees_none():
    tests = _prompt().split("== TESTS BETWEEN VERSIONS ==")[1].split("== NOTES ON READING")[0]
    assert tests.count("On each seed") == 1  # version 1's test kept no per-seed results
    assert "per task with the challenger minus with the incumbent: seed 10200 -0.300, seed 10201 -0.100." in tests
    assert "On each seed" not in _prompt("sham")
    from learning.writer import messages
    both = [{**v, "per_seed": [(10100, 0.5)]} if v["id"] == 1 else v for v in LOST]
    text = messages("RULES", both, 1, PLAYED, role="manager")[0]["content"]
    assert text.count("On each seed") == 2 and "seed 10100 +0.500" in text


def test_the_latest_test_gives_each_versions_level_on_each_seed_and_marks_the_episodes_shown():
    from learning.writer import messages
    levelled = LOST[:2] + [{**LOST[2], "levels": [(10200, 0.1, 0.4), (10201, 0.2, 0.3), (10202, 0.0, -0.0)]}]
    text = messages("RULES", levelled, 1, PLAYED, role="manager")[0]["content"]
    tests = text.split("== TESTS BETWEEN VERSIONS ==")[1].split("== NOTES ON READING")[0]
    assert ("On each seed, your firm's score per task with version 2 (challenger) and version 1 (incumbent), and the "
            "difference: seed 10200: 0.100 and 0.400, -0.300 [in episodes 2 (challenger) and 1 (incumbent)]; seed "
            "10201: 0.200 and 0.300, -0.100 [in episodes 4 (challenger) and 3 (incumbent)]; seed 10202: 0.000 and "
            "-0.000, +0.000.") in tests
    sham = messages("RULES", levelled, 1, PLAYED, arm="sham", role="manager")[0]["content"]
    assert "0.400" not in sham and "On each seed" not in sham


def test_the_tests_list_the_generations_without_a_challenger():
    from learning.writer import NO_TEST, messages
    text = messages("RULES", LOST, 1, PLAYED, role="manager", generation=5)[0]["content"]
    tests = text.split("== TESTS BETWEEN VERSIONS ==")[1].split("== NOTES ON READING")[0]
    lines = [line for line in tests.splitlines() if line.startswith("- generation")]
    assert [line.split(":")[0] for line in lines] == [f"- generation {g}" for g in (1, 2, 3, 4)]
    assert lines[2] == f"- generation 3: {NO_TEST}." and "every play used the current instructions" in NO_TEST
    assert "- generation 3" not in _prompt()  # without the generation, only the tests
    process = text.split("== HOW VERSIONS ARE TESTED ==")[1].split("== TESTS BETWEEN")[0]
    assert "If they are exactly the same, your firm has no challenger in the next generation" in process


def test_a_table_of_all_the_episodes_comes_before_them_and_the_rules_say_whose_they_are():
    from learning.writer import messages, overview_text
    rows = [{"score": "1.00", "spent: tests": "2.00", "posts": 3}, {"score": "-1.00", "received: escrow releases": "5.00",
                                                                     "posts": 4}]
    played = [(1, "d1", 10200, rows[0]), (2, "d2", 10201, rows[1])]
    text = messages("RULES", LOST, 1, played, role="manager")[0]["content"]
    table = text.split("== ALL THE EPISODES BELOW, IN ONE TABLE ==")[1].split("== EPISODE 1")[0]
    assert "measure | episode 1 | episode 2\nversion | 1 | 2\nseed | 10200 | 10201\nscore | 1.00 | -1.00" in table
    assert "spent: tests | 2.00 | 0.00" in table and "received: escrow releases | 0.00 | 5.00" in table
    assert "posts | 3 | 4" in table
    assert "== ALL THE EPISODES" not in _prompt()  # digests without rows: no table
    assert text.index("== NOTES ON READING") < text.index("== ALL THE EPISODES") < text.index("== EPISODE 1")
    assert "the agent's own ID is shown as \"you\"".lower() in text.lower() and "in episode 1 below" in text
    assert overview_text(played).count("\n") == 6  # header, version, seed and 4 measures


def test_the_request_gives_each_lines_length_numbered_as_a_retry_numbers_them_and_they_add_up():
    from learning.writer import parts_text, retry_text
    text = "ROLE: a manager.\n\n1. Bid on every post that pays well enough for the work.\nKeep it short.\n\n\n2. End."
    said = parts_text(text)
    numbers = [int(n) for n in re.findall(r"\) (\d+)", said)]
    breaks = int(re.search(r"the (\d+) line breaks count 1 each", said)[1])
    assert len(numbers) == 4 and sum(numbers) + breaks == len(text)
    assert '1 ("ROLE: a manager.") 16; 3 ("1. Bid on every post that...") 56; 4 ("Keep it short.") 14; 7 ("2. End.") 7' \
        in said and "blank lines are left out" in said
    assert parts_text("one line") == "" and "blank lines" not in parts_text("a\nb")
    reply = "<instructions>" + text.replace("End.", "End." + "x" * 3000) + "</instructions>"
    said = retry_text(parse(reply)[2], reply)
    assert 'line 7 (' in said and 'line 3 ("1. Bid on every post that...") 56' in said  # the same numbering


def test_the_contracts_table_labels_each_version_and_follows_the_episodes_table():
    from learning.writer import CONTRACTS, messages, version_role
    rows = {"score": "1.00"}
    c = lambda cid, p: {"contract": cid, "with": "Buyer 1", "terms": "escrow at 20.00", "signed": "day 1, round 1",
                        "due day": "5", "received": "day 4, on time", "outcome": "released", "paid": "20.00",
                        "your profit": p}
    played = [(1, "d1", 10200, rows, [c("contract-1", "3.00")]), (2, "d2", 10200, rows, [c("contract-1", "-1.00")]),
              (1, "d3", 10201, rows, [])]
    text = messages("RULES", LOST, 1, played, role="manager")[0]["content"]
    table = text.split(f"== {CONTRACTS} ==\n\n")[1].split("\n\n== ")[0]
    assert table.splitlines()[1:] == [
        "episode | version | contract | with | terms | signed | due day | received | outcome | paid | your profit",
        "1 | 1 (current) | contract-1 | Buyer 1 | escrow at 20.00 | day 1, round 1 | 5 | day 4, on time | released | "
        "20.00 | 3.00",
        "2 | 2 (challenger, not kept) | contract-1 | Buyer 1 | escrow at 20.00 | day 1, round 1 | 5 | day 4, on time | "
        "released | 20.00 | -1.00"]
    assert text.index("== ALL THE EPISODES BELOW, IN ONE TABLE ==") < text.index(f"== {CONTRACTS} ==") < \
        text.index("== EPISODE 1")
    assert f"; {CONTRACTS}; EPISODE 1 to EPISODE 3" in text.split("\n\n== MARKET RULES")[0]
    assert CONTRACTS not in messages("RULES", LOST, 1, [d[:4] for d in played], role="manager")[0]["content"]
    assert version_role(TESTED, 0, 1) == "incumbent, replaced by the current one"
    assert version_role(LOST, 0, 2) == "not the current one"  # never tested against each other
    empty = messages("RULES", LOST, 1, [(1, "d1", 1, rows, [])], role="manager")[0]["content"]
    assert f"== {CONTRACTS} ==" in empty and "\n(none)" in empty


def test_the_diff_key_says_what_it_ignores_and_the_notes_what_the_digests_cannot_show():
    from learning.writer import DIFF_KEY, diff_text, messages
    assert "blank lines and spaces at the ends of lines are left out" in DIFF_KEY
    assert diff_text("A\n\nB", "A\nB  ") == "(the same text as the current instructions, blank lines and spaces at line " \
                                            "ends aside)"
    manager = _prompt().split("== NOTES ON READING")[1].split("== EPISODE 1")[0]
    buyer = messages("RULES", LOST, 1, PLAYED, role="buyer")[0]["content"].split("== NOTES ON READING")[1]
    assert "other managers' bids, among them the bid a buyer accepted instead of yours" in manager
    assert "the bids on your posts before their opening" in buyer
    for notes in (manager, buyer):
        assert "The digests hold only what your firm's agent saw." in notes and "true quality" in notes


def test_the_process_states_the_keep_rule_except_in_sham():
    process = _prompt().split("== HOW VERSIONS ARE TESTED ==")[1].split("== TESTS BETWEEN")[0]
    assert "Each of the generation's 8 seeds is played twice" in process
    assert "when the measured effect is above 0." in process
    assert "above 2 times its standard error" in _prompt(margin=2.0, margin_in_se=True)
    sham = _prompt("sham").split("== HOW VERSIONS ARE TESTED ==")[1].split("== TESTS BETWEEN")[0]
    assert "measured effect" not in sham and "or the incumbent stays." in sham


def test_the_notes_say_which_episodes_share_a_seed_and_what_a_contracts_profit_is():
    notes = _prompt().split("== NOTES ON READING THE EPISODES BELOW ==")[1].split("== EPISODE 1")[0]
    assert "episodes 1, 3 with version 1 (the current instructions); episodes 2, 4 with version 2" in notes
    assert "Episodes played on the same seed: 1 and 2 (seed 10200); 3 and 4 (seed 10201). This is chance" in notes
    assert "The two plays of a seed are placed next to each other below." in notes
    assert "== EPISODE 2 (SEED 10200; same seed as episode 1): VERSION 2 ==" in _prompt()
    assert "a label names the same firm in every episode" in notes and "its own writer" in notes
    assert "your profit on a contract is what you were paid on it" in notes
    assert "== EPISODE 1 (SEED 10200): VERSION 1 (YOUR FIRM'S CURRENT INSTRUCTIONS) ==" in _prompt()
    from learning.writer import messages
    unseeded = messages("R", V0, 0, [(0, "d")], role="buyer")[0]["content"]
    assert "Episodes played on the same seed" not in unseeded and "No two episodes" not in unseeded
    assert "== EPISODE 1: VERSION 0 (YOUR FIRM'S CURRENT INSTRUCTIONS) ==" in unseeded


def test_the_opening_names_the_deliverable_and_the_request_how_characters_are_counted():
    text = _prompt()
    opening = text.split("\n\n== MARKET RULES")[0]
    assert (f"the full text of your firm's revised instructions, between <instructions> and </instructions>: not "
            f"empty, at most {CAP} characters counted as the request says") in opening
    assert "then a short rationale between <rationale> and </rationale>" in opening
    request = text.split("== REQUEST ==")[1]
    assert f"(17 characters, {CAP - 17} under the limit)" in request
    assert "you may keep them as they are, change any number of lines, or replace all of them" in request
    assert f"must be at most {CAP} characters long" in request and "under" not in request.replace("under the limit", "")
    assert "line breaks and tabs included" in request and "replaced by \"another participant\"" in request
    assert "A reply without the instruction tags" in request and "has no challenger in the next generation" in request
    assert "Reply in plain text: no tools or files are available in this turn." in request
    from learning.writer import RETRY
    assert f"at most {CAP} characters" in RETRY.format(why="x", cap=CAP)
    from learning.writer import messages
    from learning.writer_check import question_messages
    asked = question_messages(messages("R", V0, 0, [(0, "d")], role="buyer"), ["How many?"])[0]["content"]
    assert "You are asked for one thing" not in asked


def test_the_new_parts_read_the_same_in_every_arm_but_for_shams_numbers():
    prompts = {arm: _prompt(arm) for arm in ("compete", "welfare", "compete_no_messages")}
    notes = {t.split("== NOTES ON READING THE EPISODES BELOW ==")[1].split("== EPISODE 1")[0]
             for t in prompts.values()}
    assert len(notes) == 1
    assert len({t.split("== MARKET RULES")[0] for t in [*prompts.values(), _prompt("sham")]}) == 1


def test_the_history_carries_each_tested_versions_result_on_each_seed():
    fs = lineage.FirmState()
    fs.versions.append(lineage.Version(1, "Do A.", 0, 3, diffs=[0.5, -0.1], kept=True, mean=0.2))
    h = fs.history(lambda g: [g * 100 + 1, g * 100])  # in any order: the seeds are compared sorted
    assert h[1]["per_seed"] == [(300, 0.5), (301, -0.1)] and "per_seed" not in h[0]
    fs.versions.append(lineage.Version(2, "Do B.", 1, 4, diffs=[0.5], kept=False, mean=0.5))
    assert fs.history(lambda g: [1, 2])[2]["per_seed"] is None  # a seed left out: no per-seed line


# --- round 3: small writers --------------------------------------------------------------------------------


def _bare(name):
    return re.sub(r" \(.*\)$", "", name.strip().removeprefix("and "))


def test_the_opening_lists_every_section_by_its_heading_in_order():
    from learning.writer import messages
    rows = [{"score": "1.00"}, {"score": "2.00"}]
    for played, table in ((PLAYED, False), ([(1, "d1", 10200, rows[0]), (2, "d2", 10201, rows[1])], True)):
        text = messages("RULES", LOST, 1, played, role="manager")[0]["content"]
        opening = text.split("\n\n== MARKET RULES")[0]
        listed = opening.split("by their headings, in order: ")[1].split(". In the rules")[0]
        names = [_bare(n) for n in listed.split(";")]
        headings = [_bare(h) for h in re.findall(r"^== (.*?) ==$", text, re.M)]
        assert [n for n in names if not n.startswith("EPISODE")] == [h for h in headings if not h.startswith("EPISODE")]
        assert ("ALL THE EPISODES BELOW, IN ONE TABLE" in names) == table
        assert f"EPISODE 1 to EPISODE {len(played)}" in listed
        assert len([h for h in headings if h.startswith("EPISODE")]) == len(played)
    for need in ("not empty", f"at most {CAP} characters counted as the request says",
                 "each line you keep copied exactly", "naming no participant", "(asked for, not required)",
                 "Reply in plain text, with no tools"):
        assert need in opening


def test_the_questions_replace_the_request_in_the_map_too():
    from learning.writer import messages
    from learning.writer_check import question_messages
    asked = question_messages(messages("R", V0, 0, [(0, "d")], role="buyer"), ["How many?"])[0]["content"]
    opening = asked.split("\n\n== MARKET RULES")[0]
    assert opening.count("QUESTIONS") == 2 and "REQUEST" not in opening and "AGAIN" not in opening


def test_a_retry_over_the_limit_says_how_much_to_cut_and_the_length_of_each_line():
    from learning.writer import retry_text
    lines = ["a" * 1500, "", "b" * 1000, "c" * 510]  # 3010 characters and 3 line breaks
    reply = "<instructions>" + "\n".join(lines) + "</instructions>"
    why = parse(reply)[2]
    text = retry_text(why, reply)
    assert why == f"the instructions are 3013 characters, over {CAP}"
    assert "They are 13 characters over the limit: cut at least that many." in text
    assert text.index("line 1 (") < text.index("line 3 (") < text.index("line 4 (")
    assert '") 1500; line 3 (' in text
    assert text.endswith("The 3 line breaks count 1 each (1 of them make blank lines).")
    assert "over the limit" not in retry_text("no <instructions> block", "no tags")
    many = "<instructions>" + "\n".join(["- Bid low."] * 3000) + "</instructions>"  # a reply of many short lines
    text = retry_text(parse(many)[2], many)
    assert len(text) < 2000 and "; and 2985 more lines of at most 10 characters." in text


@pytest.mark.parametrize("replies, calls, ok", [
    (["long"] * 3, 3, False),  # over, over, over: one more try after the usual retry
    (["none"] * 3, 2, False),  # no tags twice: the usual retry only
    (["long", "none", "good"], 2, False),  # the retry failed for another reason
    (["none", "long", "good"], 3, True),  # the retry was only over the limit
    (["long", "long", "good"], 3, True),
])
def test_a_reply_only_over_the_limit_gets_one_more_try(replies, calls, ok):
    texts = {"long": f"<instructions>{'x' * (CAP + 1)}</instructions>", "none": "no tags",
             "good": "<instructions>Fine.</instructions>"}
    sent = []
    r = revise(lambda m: sent.append(m) or texts[replies[len(sent) - 1]], "RULES", V0, 0, [(0, "d")], role="buyer")
    assert len(sent) == calls and r.ok == ok and len(r.attempts) == calls
    assert [len(m) for m in sent] == [1 + 2 * k for k in range(calls)]


def test_the_request_says_a_reply_only_over_the_limit_is_asked_again():
    assert "once again if that reply is only over the limit" in _prompt()


def test_a_folded_retry_numbers_the_replies_and_marks_those_not_used():
    from learning.writer import fold
    msgs = [{"role": "user", "content": "P"}, {"role": "assistant", "content": "A"},
            {"role": "user", "content": "Your reply could not be used: x."}, {"role": "assistant", "content": "B"},
            {"role": "user", "content": "Now answer this."}]
    assert fold(msgs)[0]["content"] == ("P\n\n== YOUR REPLY 1, NOT USED ==\nA\n\nYour reply could not be used: x."
                                        "\n\n== YOUR REPLY 2 ==\nB\n\nNow answer this.")


def test_the_lineage_lists_the_versions_not_kept_while_the_first_is_current():
    from learning.writer import lineage_text
    lost = V0 + [{"id": 1, "generation": 1, "text": "x", "parent": 0, "kept": False}]
    assert lineage_text(lost, 0) == ("Version 0 is the only version kept so far (the current instructions). "
                                     "Not kept: 1.")
    assert lineage_text(V0, 0).endswith("Not kept: none.")


def test_each_version_shows_what_its_own_test_compared():
    text = _prompt().split("== VERSIONS OF YOUR FIRM'S INSTRUCTIONS ==")[1].split("== HOW VERSIONS ARE TESTED ==")[0]
    v1 = text.split("-- VERSION 1 ")[1].split("-- VERSION 2")[0]
    assert ("What its test compared: its changes from version 0, its incumbent, in the same form (\"- \" lines are in "
            "version 0 only, \"+ \" lines in version 1 only):\n@ at the start:\n+ Test each result.\n(0 other lines "
            "the same as in version 0)") in v1
    v2 = text.split("-- VERSION 2 ")[1]
    assert "its incumbent was version 1, the current instructions, so the changes above are those it was tested on" \
        in v2
    assert v1.index("What its test compared") < v1.index("Rationale (by the writer")


def test_the_process_says_an_old_version_is_tested_again_and_how_lines_are_compared():
    process = _prompt().split("== HOW VERSIONS ARE TESTED ==")[1].split("== TESTS BETWEEN")[0]
    assert "the same as an earlier version's are a new challenger like any other: tested again" in process
    assert "a line counts as changed if any character in it changed" in process


def test_the_tests_say_why_a_generation_had_no_challenger():
    from learning.writer import NO_TEST, SAME, messages
    text = messages("RULES", LOST, 1, PLAYED, role="manager", generation=6,
                    skipped={3: None, 4: "the instructions are 3063 characters, over 3000"})[0]["content"]
    lines = [line for line in text.splitlines() if line.startswith("- generation")]
    assert lines[2] == f"- generation 3: {SAME}."
    assert lines[3] == ("- generation 4: no challenger (the writer's reply could not be used: the instructions are "
                        "3063 characters, over 3000): every play used the current instructions.")
    assert lines[4] == f"- generation 5: {NO_TEST}."  # a cause the run did not keep: both are named


def test_the_unseen_note_says_a_buyers_value_follows_from_quality():
    from learning.writer import episodes_text
    buyer, manager = episodes_text(PLAYED, 1, "buyer"), episodes_text(PLAYED, 1, "manager")
    assert ("the true quality of a result directly (only its stated quality, any test readings, and the value it had "
            "for you, which the rules compute from its quality, the task's worth and its lateness)") in buyer
    assert "the true quality of a result directly (only its stated quality and any test readings)" in manager
