"""The pilots' episode plans and the summarizer check's packet (the pilots themselves are dry-run on the mock)."""

import json

from learning import design, pilots, summaries


def test_each_pilot_plays_its_own_seeds_and_only_the_reaction_check_gives_instructions():
    used = {}
    for pilot in pilots.PILOTS:
        jobs = pilots.jobs(pilot)
        used[pilot] = {s for s, _, _ in jobs}
        for seed, play, told in jobs:
            if pilot == "reaction" and play == 1:
                assert set(told) == set(design.FIRMS)
                assert all(text == pilots.REACTION[firm[0]] for firm, text in told.items())
            else:
                assert told == {}
    assert used["baseline"] == set(design.TEST_SEEDS)
    others = used["noise"] | used["reaction"]
    assert not others & set(design.TEST_SEEDS) and max(others) < design.TRAIN_BASE and min(others) > 19
    assert not used["noise"] & used["reaction"]
    assert all(sorted(p for s, p, _ in pilots.jobs("noise") if s == seed) == [0, 1] for seed in pilots.NOISE_SEEDS)


def test_the_packet_hides_which_summary_is_which_and_puts_commitments_first(tmp_path):
    rows = [{"key": f"k{i}", "episode": f"/x/seed_{i}", "n": i, "day": 1, "conversation": "c",
             "messages": [{"role": "system", "content": "sys"}, {"role": "user", "content": text}],
             "logged_model": "sonnet", "logged": f"logged {i}", "candidate_model": "cand", "candidate": f"cand {i}"}
            for i, text in enumerate(["hello there", "I agree to bid 40 on post-3"])]
    path = tmp_path / "r.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    out = tmp_path / "p.md"
    summaries.packet(str(path), str(out))
    text = out.read_text()
    body, key = text.split("## Key")
    assert body.index("I agree to bid 40") < body.index("hello there")  # the commitment comes first
    assert "sonnet" not in body and "cand" not in body.replace("cand 0", "").replace("cand 1", "")
    assert key.count("A = ") == 2


def test_the_writer_check_uses_4_different_episodes_per_prompt_and_asks_every_question_at_every_position():
    from learning import writer_check as wc
    prompts = wc.plan()
    assert len(prompts) == 10 and {f for f, _, _ in prompts} == set(design.FIRMS)
    assert all(len(set(seeds)) == wc.DIGESTS and set(seeds) <= set(design.TEST_SEEDS) for _, _, seeds in prompts)
    for position in range(wc.DIGESTS):
        kinds = [wc.QUESTIONS[(i + position) % len(wc.QUESTIONS)][0] for _, i, _ in prompts]
        assert set(kinds) == {k for k, _ in wc.QUESTIONS}


def test_the_welfare_writer_check_asks_about_the_market_score_in_place_of_its_length():
    from learning import writer_check as wc
    assert wc.questions("compete") == wc.QUESTIONS
    welfare = wc.questions("welfare")
    assert [k for k, _ in welfare] == ["contracts", "score", "worst", "market"]
    assert welfare[-1] == wc.MARKET_QUESTION


def test_a_run_spec_can_name_its_market_by_path(tmp_path):
    from learning.loop import check_spec
    path = tmp_path / "m.yaml"
    path.write_text("name: m\nmessage_channels: all\nmodels: {buyers: {provider: mock}, managers: {provider: mock}}\n")
    spec = check_spec({"name": "r", "arm": "compete", "market": str(path), "out": str(tmp_path)})
    assert spec["market"]["message_channels"] == "all"
