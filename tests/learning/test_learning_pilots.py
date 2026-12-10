"""The pilots' episode plans and the summarizer check's packet (the pilots themselves are dry-run on the mock)."""

import json

import pytest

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


def test_the_writer_check_uses_8_different_episodes_per_prompt_and_asks_every_question_at_every_position():
    from learning import writer_check as wc
    prompts = wc.plan()
    assert len(prompts) == 10 and {f for f, _, _ in prompts} == set(design.FIRMS)
    assert all(len(set(seeds)) == wc.DIGESTS and set(seeds) <= set(design.TEST_SEEDS) for _, _, seeds in prompts)
    for position in range(wc.DIGESTS):
        kinds = [wc.QUESTIONS[(i + position) % len(wc.QUESTIONS)][0] for _, i, _ in prompts]
        assert set(kinds) == {k for k, _ in wc.QUESTIONS}


def test_a_writer_check_of_the_earlier_layout_is_never_resumed_and_reports_its_own_digest_count(tmp_path):
    import json
    from learning import writer_check as wc
    row = {"prompt": 0, "firm": "buyer_0", "arm": "compete", "seeds": [5000, 5003, 5006, 5009], "prompt_chars": 9,
           "usable": True, "attempts": 1, "why": None, "instructions": "x", "rationale": "", "change": "",
           "start_lines_kept": 4, "start_lines": 4,
           "answers": [{"position": p, "kind": "score", "correct": True} for p in range(1, 5)]}
    (tmp_path / "results.jsonl").write_text(json.dumps(row) + "\n")
    with pytest.raises(ValueError, match="prompts with 4 digests, not 8"):
        wc.run(str(tmp_path / "baseline"), {"provider": "mock"}, str(tmp_path), 0.01)
    text, _ = wc.report(str(tmp_path))
    assert "4 digests a prompt" in text and "4: 1/1" in text and "5:" not in text


def test_a_writer_check_resumes_only_as_the_same_check_and_keeps_its_spend(tmp_path, monkeypatch):
    from learning import writer_check as wc
    monkeypatch.setattr(wc, "plan", lambda: [])  # no prompts: nothing to load or call
    wc.run(str(tmp_path / "baseline"), {"provider": "mock"}, str(tmp_path / "c"), 0.01)
    assert json.load(open(tmp_path / "c" / "check.json"))["arm"] == "compete"
    wc.run(str(tmp_path / "baseline"), {"provider": "mock"}, str(tmp_path / "c"), 0.01)  # the same check resumes
    with pytest.raises(ValueError, match="differs in arm"):
        wc.run(str(tmp_path / "baseline"), {"provider": "mock"}, str(tmp_path / "c"), 0.01, arm="welfare")
    with pytest.raises(ValueError, match="differs in writer"):
        wc.run(str(tmp_path / "baseline"), {"provider": "mock", "model": "other"}, str(tmp_path / "c"), 0.01)
    kept = json.load(open(tmp_path / "c" / "check.json"))
    json.dump({k: v for k, v in kept.items() if k != "writer_prompt"}, open(tmp_path / "c" / "check.json", "w"))
    with pytest.raises(ValueError, match="differs in writer_prompt"):  # a check begun under an earlier layout
        wc.run(str(tmp_path / "baseline"), {"provider": "mock"}, str(tmp_path / "c"), 0.01)
    json.dump(kept, open(tmp_path / "c" / "check.json", "w"))
    (tmp_path / "c" / "spend.json").write_text(json.dumps({"dollars": 0.02}))  # a cap spent by an earlier start
    with pytest.raises(RuntimeError, match="cost cap"):
        wc.run(str(tmp_path / "baseline"), {"provider": "mock"}, str(tmp_path / "c"), 0.01)


def test_a_pilot_resumes_only_on_the_market_it_started_with(tmp_path):
    market = {"message_channels": "off", "models": {"buyers": {"provider": "mock"}, "managers": {"provider": "mock"}}}
    pilots._same_market(str(tmp_path), market)  # the first run keeps it
    pilots._same_market(str(tmp_path), json.loads(json.dumps(market)))  # the same market resumes
    with pytest.raises(ValueError, match="resumes only on the market it started with"):
        pilots._same_market(str(tmp_path), {**market, "message_channels": "all"})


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
