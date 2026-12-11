"""The digest: deterministic, complete where it must be, within its size, and selecting by fixed rules."""

from dataclasses import replace

from learning.digest import DigestConfig, _even, build_digest, contract_rows
from learning.firm import contract_profit, firm_data
from learning.logs import load_episode


def cases(episodes, names=None):
    for name, folders in episodes.items():
        if names and name not in names:
            continue
        for folder in folders:
            ep = load_episode(folder)
            for pid in ep.participants:
                yield name, folder, pid


def test_the_same_episode_gives_the_same_digest_byte_for_byte(episodes):
    for _, folder, pid in cases(episodes):
        assert build_digest(load_episode(folder), pid) == build_digest(load_episode(folder), pid)


def test_every_contract_of_the_firm_has_an_entry_with_its_profit(episodes):
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        for cid in fd.contracts:
            assert f"- {cid} with " in text, (folder, pid, cid)
            assert f"your profit on it {contract_profit(ep, fd, cid):.2f}" in text, (folder, pid, cid)


def test_the_digest_holds_its_sections_in_order(episodes):
    for name, folder, pid in cases(episodes):
        text = build_digest(load_episode(folder), pid)
        heads = ["== OUTCOME ==", "== CONTRACTS ==", "== TASKS, POSTS AND BIDS ==", "== MEMORY ==",
                 "== REASONING ABOUT YOUR BEST AND WORST", "== MESSAGES =="]
        positions = [text.find(h) for h in heads]
        assert all(p >= 0 for p in positions) and positions == sorted(positions), (name, folder, pid)
        # the messages section is always there, and says why it is empty
        assert ("None: messaging was off in this market." in text) == name.endswith("_off"), (name, folder, pid)


def test_reasoning_is_shown_for_the_best_and_worst_contracts_only(episodes):
    for _, folder, pid in cases(episodes, {"rich_off", "rich_all"}):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        if not fd.contracts:
            continue
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        section = text.split("== REASONING ABOUT YOUR BEST AND WORST CONTRACTS ==")[1].split("== MESSAGES ==")[0]
        profits = {cid: contract_profit(ep, fd, cid) for cid in fd.contracts}
        ranked = sorted(fd.contracts, key=lambda c: (-profits[c], [int(x) for x in c.split("-")[1:]]))
        chosen = ranked if len(ranked) <= 4 else ranked[:2] + ranked[-2:]
        for cid in fd.contracts:
            assert (f"-- {cid} (your profit" in section) == (cid in chosen), (folder, pid, cid)


def test_excerpts_hold_only_paragraphs_about_their_contract(episodes):
    """The rich mock writes one paragraph per contract it sees ("About contract-N: ..."), an overview and a closing
    line. An excerpt for contract-N may hold its own paragraph and lines naming its results, nothing else."""
    for _, folder, pid in cases(episodes, {"rich_off"}):
        text = build_digest(load_episode(folder), pid, DigestConfig(max_chars=10**9))
        section = text.split("== REASONING ABOUT YOUR BEST AND WORST CONTRACTS ==")[1]
        current = None
        for line in section.split("\n"):
            if line.startswith("-- contract-"):
                current = line.split()[1]
            elif line.strip().startswith("About contract-"):
                assert line.strip().startswith(f"About {current}:"), (folder, pid, current, line)
            assert "Overview:" not in line and "Nothing else to consider" not in line, (folder, pid, line)


def test_the_digest_stays_within_its_limit_and_trims_reasoning_first(episodes):
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        full = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        limit = max(len(full) // 2, 3000)
        cut = build_digest(ep, pid, DigestConfig(max_chars=limit))
        head = full.split("== MEMORY ==")[0]
        assert cut.startswith(head), (folder, pid)  # outcome and contracts are never cut
        if len(head) < limit:
            assert len(cut) <= limit, (folder, pid, len(cut), limit)


def test_default_digests_fit_the_default_limit(episodes):
    for _, folder, pid in cases(episodes):
        text = build_digest(load_episode(folder), pid)
        assert len(text) <= DigestConfig().max_chars, (folder, pid, len(text))


def test_even_spacing_keeps_both_ends():
    items = list(range(25))
    assert _even(items, 10)[0] == 0 and _even(items, 10)[-1] == 24 and len(_even(items, 10)) == 10
    assert _even(items, 30) == items
    assert _even(items, 0) == []
    assert _even([], 5) == []


def test_memory_points_are_evenly_spaced_writes(episodes):
    folder = episodes["rich_off"][0]
    ep = load_episode(folder)
    pid = next(iter(ep.participants))
    fd = firm_data(ep, pid)
    writes = fd.events.get("memory", [])
    text = build_digest(ep, pid, replace(DigestConfig(), max_chars=10**9))
    shown = [line for line in text.split("== MEMORY ==")[1].split("== REASONING")[0].split("\n")
             if line.startswith("- day ")]
    assert len(shown) == min(10, len(writes))


def test_the_welfare_digest_states_the_market_score_and_no_other_participants_own_score(episodes):
    from learning.objective import market_score
    for _, folder, pid in cases(episodes, {"rich_off"}):
        ep = load_episode(folder)
        own = build_digest(ep, pid)
        market = build_digest(ep, pid, DigestConfig(arm="welfare"))
        assert "market's score" not in own and "Your firm is judged on the market's score" in market
        m = market_score(ep)
        assert f"market score {m['score']:.2f}" in market
        for row in ep.summary["scores"]:
            if row["id"] != pid and f"{row['score']:.2f}" not in own:
                # another participant's own score appears only if it happens to equal a figure the firm sees
                assert f"{row['score']:.2f}" not in market.split("== CONTRACTS ==")[0], (folder, pid)


def test_the_score_is_shown_as_the_sum_of_the_contracts_profit_and_the_money_outside_them(episodes):
    from learning.firm import reconcile
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        score, _, on_contracts, outside = reconcile(ep, firm_data(ep, pid))
        text = build_digest(ep, pid)
        assert f"Your score {score:.2f} = your profit on your " in text, (folder, pid)
        assert f" {on_contracts:.2f} + money outside any contract {outside:.2f}" in text, (folder, pid)


def test_every_contract_event_is_dated_and_listed_in_time_order(episodes):
    import re
    for _, folder, pid in cases(episodes):
        text = build_digest(load_episode(folder), pid, DigestConfig(max_chars=10**9))
        ledger = text.split("== CONTRACTS ==")[1].split("== TASKS, POSTS AND BIDS ==")[0]
        for entry in ledger.split("\n- ")[1:]:
            events = [line.strip() for line in entry.split("\n")[1:] if line.startswith("    ")]
            assert events[-1].startswith("outcome "), (folder, pid, entry)
            days = []
            for line in events[:-1]:
                m = re.match(r"day (\d+)(, round \d| \(outside the rounds\))", line)
                assert m, (folder, pid, line)
                days.append(int(m[1]))
            assert days == sorted(days), (folder, pid, entry)


def test_every_task_or_post_and_every_own_bid_is_listed_with_its_fate(episodes):
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9, activity_chars=10**9))
        section = text.split("== TASKS, POSTS AND BIDS ==")[1].split("== MEMORY ==")[0]
        if fd.role == "buyer":
            for tid in fd.own_tasks:
                assert f"- {tid}: arrived day " in section, (folder, pid, tid)
        else:
            for r in fd.events.get("post", []):
                assert f"- {r['post']} by " in section, (folder, pid, r["post"])
            for r in fd.events.get("bid", []):
                assert f"{r['bid']} by you: " in section, (folder, pid, r["bid"])


def test_a_memory_entry_the_same_as_the_one_before_is_shown_as_such():
    from learning.digest import _memory
    from learning.firm import FirmData
    writes = [{"text": t, "day": d, "round": 1} for d, t in enumerate(["A", "A", "B", "A"], 1)]
    fd = FirmData("M-000", "manager", 0, 1.0, 0.0, None, None, None, 0, events={"memory": writes})
    lines = _memory(fd, 10)
    assert lines[2:] == ["- day 1, round 1: A", "- day 2, round 1: (the same as the entry above)",
                         "- day 3, round 1: B", "- day 4, round 1: A"]


def test_the_tasks_section_counts_every_entry_even_when_its_list_is_cut_and_the_row_holds_them(episodes):
    from learning.digest import digest_and_row
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        full, row = digest_and_row(ep, pid, DigestConfig(max_chars=10**9, activity_chars=10**9))
        cut, cut_row = digest_and_row(ep, pid, DigestConfig(max_chars=10**9, activity_chars=300))
        assert row == cut_row, (folder, pid)  # the counts cover every entry, whatever is shown
        section = cut.split("== TASKS, POSTS AND BIDS ==")[1]
        assert section.lstrip().startswith("Counts over every entry (some overlap): "), (folder, pid)
        if fd.role == "buyer":
            assert row["tasks"] == len(fd.own_tasks) == row["tasks posted"] + row["tasks never posted"]
            assert row["tasks"] == row["tasks with a contract"] + row["tasks without a contract"]
            assert row["posts"] == row["posts with a visible bid"] + row["posts with no visible bid"]
        else:
            assert row["your bids"] == sum(row[f"your bids {k}"] for k in
                                           ("accepted", "you withdrew", "lost to another bid", "lost to a withdrawn post",
                                            "open at the close")), (folder, pid)
            assert row["posts"] == row["posts you bid on"] + row["posts you did not bid on"]
        assert row["contracts"] == len(fd.contracts) and float(row["lowest balance at a turn"]) <= fd.start_balance
        if "Shown:" in section.split("\n- ")[0]:
            assert "the counts above cover them all" in section
        assert not any(isinstance(v, str) and ("B-" in v or "M-" in v) for v in row.values())


def test_each_received_result_says_how_many_days_after_its_due_day(episodes):
    seen = 0
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        for cid, s in fd.settlement.items():
            if s.get("receive_day") is None or s.get("days_late") is None:
                continue
            late = s["days_late"]
            want = ", on time" if not late else f", {late} day{'' if late == 1 else 's'} after the due day"
            assert f"result received day {s['receive_day']}{want}" in text, (folder, pid, cid)
            seen += 1
    assert seen


def test_each_setup_fee_says_who_paid_it(episodes):
    seen = 0
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        payer = "you" if fd.role == "buyer" else "the buyer"
        for c in fd.contracts.values():
            if c.get("setup_fee"):
                assert f", setup fee {c['setup_fee']:.2f} paid by {payer} (" in text, (folder, pid)
                seen += 1
    assert seen


def test_each_contract_row_agrees_with_its_entry_in_the_digest(episodes):
    seen = 0
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        rows = contract_rows(ep, pid)
        assert [r["contract"] for r in rows] == list(fd.contracts)
        for r in rows:
            entry = text.split(f"- {r['contract']} with {r['with']}: {r['terms']}")[1].split("\n- contract-")[0]
            assert f"signed {r['signed']}; due day {r['due day']}" in entry
            assert f"outcome {r['outcome']}" in entry and f"your profit on it {r['your profit']}" in entry
            assert ("value to you" in r) == (fd.role == "buyer")
            seen += 1
    assert seen
