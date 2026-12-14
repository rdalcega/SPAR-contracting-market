"""The digest: deterministic, complete where it must be, within its size, and selecting by fixed rules."""

from dataclasses import replace

from learning.digest import DigestConfig, _even, _when, build_digest
from learning.firm import contract_parts, contract_profit, firm_data
from learning.logs import load_episode

REASONING = "== REASONING ABOUT TWO CONTRACTS AND ONE BIDDING TURN =="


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
        heads = ["== OUTCOME ==", "== CONTRACTS ==", "== COUNTERPARTIES ==", "== TASKS, POSTS AND BIDS ==",
                 "== MEMORY ==", REASONING, "== MESSAGES =="]
        positions = [text.find(h) for h in heads]
        assert all(p >= 0 for p in positions) and positions == sorted(positions), (name, folder, pid)
        # the messages section is always there, and says why it is empty
        assert ("None: messaging was off in this market." in text) == name.endswith("_off"), (name, folder, pid)


def test_reasoning_shows_two_contracts_chosen_at_random_the_same_on_every_rebuild(episodes):
    from learning.digest import _chosen, _rng
    for _, folder, pid in cases(episodes, {"rich_off", "rich_all"}):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        if not fd.contracts:
            continue
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        assert build_digest(load_episode(folder), pid, DigestConfig(max_chars=10**9)) == text  # reproducible
        section = text.split(REASONING)[1].split("== MESSAGES ==")[0]
        assert "Two of your contracts, chosen at random, with the parts of your agent's reasoning" in section
        assert "highest" not in section.split("--")[0] and "lowest" not in section.split("--")[0]
        chosen = _chosen(fd, _rng(ep, pid))
        assert len(chosen) == min(2, len(fd.contracts))
        for cid in fd.contracts:
            assert (f"-- {cid} (" in section) == (cid in chosen), (folder, pid, cid)
            if cid in chosen:
                assert f"-- {cid} (your profit on it {contract_profit(ep, fd, cid):.2f}):" in section


def test_the_two_contracts_are_drawn_without_regard_to_outcome_and_shown_in_contract_order():
    import random
    from learning.digest import _chosen
    from learning.firm import FirmData
    firm = lambda *ks: FirmData("M-000", "manager", 0, 1.0, 0.0, None, None, None, 0,  # noqa: E731
                                contracts={f"contract-{k}": {} for k in ks})
    five = firm(3, 1, 2, 10, 4)
    drawn = [_chosen(five, random.Random(k)) for k in range(200)]
    assert all(len(d) == 2 and d == sorted(d, key=lambda c: int(c.split("-")[1])) for d in drawn)
    assert {c for d in drawn for c in d} == set(five.contracts)  # every contract can be drawn
    assert _chosen(five, random.Random(7)) == _chosen(five, random.Random(7))
    assert _chosen(firm(7), random.Random(1)) == ["contract-7"] and _chosen(firm(), random.Random(1)) == []


def test_the_bidding_turn_is_one_in_which_posts_were_first_listed_or_their_bids_first_visible(episodes):
    from learning.digest import _bid_turn, _rng
    for _, folder, pid in cases(episodes, {"rich_off", "rich_all"}):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        turn = _bid_turn(fd, _rng(ep, pid))
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9)).split(REASONING)[1].split("== MESSAGES ==")[0]
        if turn is None:
            assert "-- the bidding turn: none" in text
            continue
        call, lines, _ = turn
        if fd.role == "manager":
            assert (call.day, call.round) in {tuple(t) for t in fd.post_seen.values()} and lines
        else:  # a turn in which one of the buyer's posts had a visible bid
            assert any((call.day, call.round) >= (r["day"], r["round"]) if r.get("opened") else call.n > r["n"]
                       for r in fd.events.get("bid", [])) and lines
        assert f"-- the bidding turn [{_when(vars(call))}, {call.call}]" in text


def test_the_bidding_turn_holds_the_lines_about_the_posts_of_that_turn_only():
    import random
    from types import SimpleNamespace as Call
    from learning.digest import _bid_turn
    from learning.firm import FirmData
    turn = lambda day, rnd, text, n=0: Call(day=day, round=rnd, call="decide", step=0, reasoning=text, text="",  # noqa
                                            n=n)
    manager = FirmData("M-000", "manager", 0, 1.0, 0.0, None, None, None, 0, calls=[
        turn(2, 1, "I will bid 20 on post-3 because it fits.\npost-3: open\nI will skip post-9 since it is late."),
        turn(3, 1, "I will bid on post-3 later."),  # not a turn in which a post was first listed
        turn(4, 2, "Nothing to do.")])
    manager.post_seen = {"post-3": (2, 1), "post-5": (4, 2)}
    assert _bid_turn(manager, random.Random(0))[:2] == (manager.calls[0], "I will bid 20 on post-3 because it fits.")
    buyer = FirmData("B-001", "buyer", 0, 1.0, 0.0, None, None, None, 0, calls=[
        turn(4, 3, "I'll wait for bid-12.", 10), turn(5, 1, "I'll accept bid-12 since task-7 needs it.", 30),
        turn(6, 1, "I'll accept bid-12 now.", 50)],
        events={"bid": [{"bid": "bid-12", "post": "post-7", "opened": True, "day": 5, "round": 1, "n": 5},
                        {"bid": "bid-12", "post": "post-7", "day": 5, "round": 2, "n": 40}]})
    # opened: dated at the opening, with the log number of its placing (5, before the sealed turn d4r3)
    assert _bid_turn(buyer, random.Random(0))[:2] == (buyer.calls[1], "I'll accept bid-12 since task-7 needs it.")
    buyer.events["bid"][0] |= {"n": 20}
    buyer.events["bid"][0].pop("opened")  # a bid placed after the opening: the buyer's next turn, the same
    assert _bid_turn(buyer, random.Random(0))[:2] == (buyer.calls[1], "I'll accept bid-12 since task-7 needs it.")
    steps = [turn(5, 1, "Computing.", 30), turn(5, 1, "I'll accept bid-12 at once.", 31)]
    buyer.calls = [buyer.calls[0], *steps, buyer.calls[2]]  # a turn of two steps: its later step counts too
    assert _bid_turn(buyer, random.Random(0))[:2] == (steps[1], "I'll accept bid-12 at once.")
    buyer.calls = [buyer.calls[0], steps[0], buyer.calls[3]]  # that turn does not mention it: the later one is not a first
    assert _bid_turn(buyer, random.Random(0)) is None


def test_excerpts_hold_only_paragraphs_about_their_contract(episodes):
    """The rich mock writes one paragraph per contract it sees ("About contract-N: ..."), an overview and a closing
    line. An excerpt for contract-N may hold its own paragraph and lines naming its results, nothing else."""
    for _, folder, pid in cases(episodes, {"rich_off"}):
        text = build_digest(load_episode(folder), pid, DigestConfig(max_chars=10**9))
        section = text.split(REASONING)[1].split("-- the bidding turn")[0]  # the contracts' excerpts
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
    assert _even(items, 1) == [24]  # one point: the last
    assert _even(items, 0) == []
    assert _even([], 5) == []


def test_memory_is_the_last_write_or_evenly_spaced_writes(episodes):
    folder = episodes["rich_off"][0]
    ep = load_episode(folder)
    pid = next(iter(ep.participants))
    fd = firm_data(ep, pid)
    writes = fd.events.get("memory", [])
    assert len(writes) > 3 and DigestConfig().memory_points == 1

    def memory(cfg):
        section = build_digest(ep, pid, cfg).split("== MEMORY ==")[1].split("== REASONING")[0]
        return section, [line for line in section.split("\n") if line.startswith("- d")]

    section, shown = memory(DigestConfig(max_chars=10**9))
    text = (writes[-1].get("text") or "").strip() or "(empty)"
    assert f"Your memory at its last write (of {len(writes)} writes)." in section
    assert len(shown) == 1 and f"- {_when(writes[-1])}: {text.replace(chr(10), chr(10) + '    ')}\n" in section
    section, shown = memory(replace(DigestConfig(), max_chars=10**9, memory_points=3))
    assert f"Your memory at 3 evenly spaced points (of {len(writes)} writes)." in section
    assert [line.split(": ")[0] for line in shown] == [f"- {_when(w)}" for w in _even(writes, 3)]


def test_the_welfare_digest_states_the_market_score_and_no_other_participants_own_score(episodes):
    from learning.objective import market_score
    for _, folder, pid in cases(episodes, {"rich_off"}):
        ep = load_episode(folder)
        own = build_digest(ep, pid)
        market = build_digest(ep, pid, DigestConfig(arm="welfare"))
        assert "market score" not in own and "judged" not in market  # the goal is the writer's prompt's, once
        m = market_score(ep)
        assert f"market score {m['score']:.2f}." in market
        assert "its effect on your agent's own score" in market and "your profit on it" not in market
        assert "your profit on it" in own or not firm_data(ep, pid).contracts
        for row in ep.summary["scores"]:
            if row["id"] != pid and f"{row['score']:.2f}" not in own:
                # another participant's own score appears only if it happens to equal a figure the firm sees
                assert f"{row['score']:.2f}" not in market.split("== CONTRACTS ==")[0], (folder, pid)


def test_the_score_is_shown_as_the_sum_of_the_contracts_profit_and_the_money_outside_them(episodes):
    """In words: its numbers are in the writer's table (the row), which the outcome does not repeat."""
    from learning.digest import digest_and_row
    from learning.firm import money_by_kind, reconcile
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        score, _, on_contracts, outside = reconcile(ep, fd)
        text, row = digest_and_row(ep, pid)
        outcome = text.split("== CONTRACTS ==")[0]
        assert ("Your score = your profit on your contracts + the money outside any contract (token charges"
                in outcome), (folder, pid)
        others = outside - money_by_kind(fd).get("tokens", 0.0)
        assert (f"payments not toward any of your contracts {others:.2f}" in outcome) == (abs(others) >= 0.005)
        assert row["score"] == f"{score:.2f}" and row["profit on contracts"] == f"{on_contracts:.2f}"
        assert row["money outside contracts"] == f"{outside:.2f}" and f"{score:.2f}" not in outcome


def test_every_contract_event_is_dated_and_listed_in_time_order(episodes):
    import re
    for _, folder, pid in cases(episodes):
        text = build_digest(load_episode(folder), pid, DigestConfig(max_chars=10**9))
        ledger = text.split("== CONTRACTS ==")[1].split("== COUNTERPARTIES ==")[0]
        for entry in ledger.split("\n- ")[1:]:
            lines = [line.strip() for line in entry.split("\n")[1:] if line.startswith("  ")]
            assert lines[-1].startswith("outcome "), (folder, pid, entry)
            runs = [line for line in lines if line.startswith("run ")]
            assert lines[:len(runs)] == runs, (folder, pid, entry)  # the run lines first
            days = []
            for line in lines[len(runs):-1]:
                m = re.match(r"d(\d+)(r\d| \(outside the rounds\)): ", line)
                assert m, (folder, pid, line)
                days.append(int(m[1]))
            assert days == sorted(days), (folder, pid, entry)


def test_every_task_or_post_and_every_own_bid_is_listed_with_its_fate(episodes):
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))  # every entry, by default
        section = text.split("== TASKS, POSTS AND BIDS ==")[1].split("== MEMORY ==")[0]
        assert "Shown:" not in section
        rows = [line for line in section.split("\n") if line.startswith(("task-", "post-"))]
        assert all(row.count(" | ") == 5 for row in rows), (folder, pid)  # one table, no "|" inside a cell
        if fd.role == "buyer":
            assert "(task | arrived on day | worth | due day | post: " in section
            for tid, t in fd.own_tasks.items():
                assert any(row.startswith(f"{tid} | {t.get('day')} | ") for row in rows), (folder, pid, tid)
            for p in fd.events.get("post", []):  # a row for each post, under its task
                assert sum(row.split(" | ")[4].startswith(f"{p['post']} ") for row in rows) == 1, (folder, pid, p)
            never = [row for row in rows if " | never posted | " in row]
            assert len(never) == sum(1 for tid in fd.own_tasks if not any(
                p.get("task") == tid for p in fd.events.get("post", []))) and all(r.endswith(" | -") for r in never)
        else:
            assert "(post | buyer | due day | first listed in your views | its preferred form then | your bids" in section
            posts = [r["post"] for r in fd.events.get("post", [])]
            assert [row.split(" | ")[0] for row in rows] == posts, (folder, pid)  # in the order posted
            for row in rows:
                post = row.split(" | ")[0]
                assert (row.split(" | ")[3] == "never") == (post not in fd.post_seen), (folder, pid, row)
            mine = {r["post"] for r in fd.events.get("bid", [])}
            assert all(row.endswith(" | none") == (row.split(" | ")[0] not in mine) for row in rows), (folder, pid)
        for r in fd.events.get("bid", []):
            assert f"{r['bid']} " in section, (folder, pid, r["bid"])


def test_a_memory_entry_the_same_as_the_one_before_is_shown_as_such():
    from learning.digest import _memory
    from learning.firm import FirmData
    writes = [{"text": t, "day": d, "round": 1} for d, t in enumerate(["A", "A", "B", "A"], 1)]
    fd = FirmData("M-000", "manager", 0, 1.0, 0.0, None, None, None, 0, events={"memory": writes})
    lines = _memory(fd, 10)
    assert lines[2:] == ["- d1r1: A", "- d2r1: (the same as the entry above)", "- d3r1: B", "- d4r1: A"]


def test_the_tasks_section_counts_every_entry_even_when_its_list_is_cut_and_the_row_holds_them(episodes):
    from learning.digest import digest_and_row
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        full, row = digest_and_row(ep, pid, DigestConfig(max_chars=10**9))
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
        if "Shown:" in section:  # said before the table's intro, its rows after it
            assert "the counts above cover them all" in section
            assert section.index("Shown:") < section.index("one row each") < section.index("\ntask-" if fd.role ==
                                                                                             "buyer" else "\npost-")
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
            want = " on time" if not late else f" {late} day{'' if late == 1 else 's'} late"
            assert f", received day {s['receive_day']}{want}" in text, (folder, pid, cid)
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
                assert f", setup fee {c['setup_fee']:.2f} paid by {payer}; signed " in text, (folder, pid)
                seen += 1
    assert seen



# --- layout 2026-12-13a: compact contracts, the money on each, counterparties, the timing rows -----------------------


class _Ep:
    config = {"tests": {"manager_cost": 1.0, "buyer_cost": 1.0}}


class _Anon:
    def label(self, pid):
        return {"M-000": "you", "B-001": "Buyer 1", "B-002": "Buyer 2"}.get(pid, pid)


def _sample_manager():
    """A manager's two contracts with every kind of event the old form showed."""
    from learning.firm import FirmData
    contracts = {
        "contract-4": {"contract": "contract-4", "task": "task-4", "post": "post-4", "bid": "bid-9", "buyer": "B-001",
                       "manager": "M-000", "form": "plain", "price": 20.0, "due": 9, "deadline": 10, "attempt": 1,
                       "day": 3, "round": 2},
        "contract-7-2": {"contract": "contract-7-2", "task": "task-7", "post": "post-7-2", "bid": "bid-15",
                         "buyer": "B-002", "manager": "M-000", "form": "escrow", "price": 24.0, "threshold": 7.0,
                         "due": 12, "deadline": 12, "attempt": 2, "setup_fee": 2.4, "day": 5, "round": 1},
    }
    n = iter(range(1, 100))
    ev = lambda record_type, **r: (record_type, {**r, "n": next(n)})  # noqa: E731
    events = [
        ev("run", contract="contract-4", label="R-a01", worker="employee", kind="fresh", parent=None, cost=4.11,
           days=2, arrival=5, day=3, round=3),
        ev("arrival", contract="contract-4", label="R-a01", worker="employee", kind="fresh", day=5, round=None),
        ev("reading", contract="contract-4", label="R-a01", side="manager", i=0, reading=4.4, day=5, round=1),
        ev("reading", contract="contract-4", label="R-a01", side="manager", i=1, reading=4.6, day=5, round=1),
        ev("run", contract="contract-4", label="R-b02", worker="manager", kind="refine", parent="R-a01", cost=13.37,
           days=1, arrival=6, day=5, round=2),
        ev("arrival", contract="contract-4", label="R-b02", worker="manager", kind="refine", day=6, round=None),
        ev("reading", contract="contract-4", label="R-b02", side="manager", i=0, reading=8.2, day=7, round=1),
        ev("delivery", contract="contract-4", label="R-b02", number=1, message="Here it is, read 8.2.",
           stated_quality=8.2, days_late=1, day=10, round=2),
        ev("keep", contract="contract-4", label="R-b02", day=10, round=3),
        ev("payment", payer="B-001", payee="M-000", amount=23.5, contract="contract-4", to_price=20.0, beyond=3.5,
           message="Thanks for the extra work.", day=10, round=3),
        ev("payment", payer="B-002", payee="M-000", amount=1.25, contract=None, to_price=0.0, beyond=0.0,
           message="", day=11, round=1),
        ev("run", contract="contract-7-2", label="R-c03", worker="employee", kind="fresh", parent=None, cost=3.9,
           days=3, arrival=9, day=6, round=1),
        ev("arrival", contract="contract-7-2", label="R-c03", worker="employee", kind="fresh", day=9, round=None),
        ev("delivery", contract="contract-7-2", label="R-c03", number=1, message="", stated_quality=7.5, days_late=0,
           day=9, round=1),
        ev("decision", contract="contract-7-2", label="R-c03", decision="rejected", message="Too low for me.",
           day=9, round=2),
        ev("dispute", contract="contract-7-2", label="R-c03", deposit=12.0, ruling_day=11, day=9, round=3),
        ev("ruling", contract="contract-7-2", label="R-c03", reading=6.6, threshold=7.0, winner="buyer",
           at_close=False, deposit=12.0, deposit_fate="lost", fee_owed=12.0, fee_charged=0.0, day=11, round=None),
        ev("end", contract="contract-7-2", rule="rejected", refund=24.0, day=13, round=1),
    ]
    by = {}
    for kind, r in events:
        by.setdefault(kind, []).append(r)
    settlement = {
        "contract-4": {"contract": "contract-4", "form": "plain", "price": 20.0, "outcome": "delivered",
                       "receive_day": 10, "days_late": 1, "paid": 20.0, "paid_beyond_price": 3.5, "refunded": 0.0},
        "contract-7-2": {"contract": "contract-7-2", "form": "escrow", "price": 24.0, "outcome": "ended",
                         "receive_day": None, "days_late": None, "paid": 0.0, "paid_beyond_price": 0.0,
                         "refunded": 24.0, "setup_fee": 2.4},
    }
    return FirmData("M-000", "manager", 0, 1.0, 50.0, None, None, 14, 20, contracts=contracts, settlement=settlement,
                    events=by)


def test_the_compact_contract_form_keeps_every_fact_of_the_old_one():
    from learning.digest import _ledger
    fd = _sample_manager()
    text = "\n".join(_ledger(_Ep(), fd, _Anon(), DigestConfig()))
    facts = [
        # contract-4: terms, signing, due and deadline
        "- contract-4 with Buyer 1: plain 20.00; signed d3r2; due day 9, deadline day 10.",
        # its runs: worker, kind, parent, cost, started, arrived, the readings with their times
        "  run R-a01: employee fresh, cost 4.11 (the rules' average 4.00), started d3r3, arrived day 5; readings 4.4, "
        "4.6 (d5r1)",
        "  run R-b02: manager refine of R-a01, cost 13.37 (the rules' average 14.00), started d5r2, arrived day 6; "
        "readings 8.2 (d7r1)",
        # the delivery with its stated quality, lateness and message; the keep; the payment with its split
        '  d10r2: you delivered R-b02, stated quality 8.2, 1 day late, "Here it is, read 8.2."',
        "  d10r3: Buyer 1 kept R-b02 as the delivery in use",
        '  d10r3: Buyer 1 paid 23.50 (20.00 toward the price, 3.50 beyond it), "Thanks for the extra work."',
        # the outcome, when received and how late, the money in parts and its sum
        "  outcome delivered, received day 10 1 day late: received 23.50 (3.50 of it beyond the price) - employee "
        "runs 4.11 - your own runs 13.37 - tests 3.00 = your profit on it 3.02",
        # contract-7-2: the setup fee and who paid it, the attempt, the threshold
        "- contract-7-2 with Buyer 2: escrow 24.00, threshold 7, setup fee 2.40 paid by the buyer, attempt 2; "
        "signed d5r1; due and deadline day 12.",
        "  run R-c03: employee fresh, cost 3.90 (the rules' average 4.00), started d6r1, arrived day 9",
        "  d9r1: you submitted R-c03, stated quality 7.5",
        '  d9r2: Buyer 2 rejected R-c03, "Too low for me."',
        "  d9r3: you disputed the rejection of R-c03, deposit 12.00, ruling due day 11",
        "  d11 (outside the rounds): the arbiter read R-c03 at 6.6 against threshold 7: Buyer 2 won; the deposit of "
        "12.00 was lost; the arbiter's fee owed 12.00, charged 0.00",
        "  d13r1: Buyer 2 ended the contract (rejected), 24.00 refunded",
        "  outcome ended, never received, refunded 24.00: received 0.00 - employee runs 3.90 - dispute deposits lost "
        "12.00 = your profit on it -15.90",
    ]
    for fact in facts:
        assert fact in text.split("\n"), fact
    assert "arrived\n" not in text and "R-a01 arrived" not in text  # the arrival is on its run line only
    assert "1.25" not in text  # a payment on no contract is not on one
    market = "\n".join(_ledger(_Ep(), fd, _Anon(), DigestConfig(arm="welfare")))
    assert "= its effect on your agent's own score 3.02" in market and "your profit" not in market
    # the market part: the money on it without the payments (transfers), what is not in view said once
    assert "= its effect on your agent's own score 3.02; in the total gain: -20.48\n" in market + "\n"
    assert "= its effect on your agent's own score -15.90; in the total gain: -15.90" in market
    assert market.count("as far as your view shows: minus your runs, tests and fees on it; the payments are transfers, "
                        "which leave that sum unchanged and change the market's score only through whether a "
                        "participant ends below zero; and the buyer's value is not in your view") == 1
    assert "in the total gain" not in text and "transfers" not in text  # the compete-like arms: unchanged


def test_the_money_on_each_contract_adds_up_to_its_profit(episodes):
    import re
    for _, folder, pid in cases(episodes, {"rich_off", "rich_all"}):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        for cid in fd.contracts:
            parts = contract_parts(ep, fd, cid)
            assert sum(v for _, v in parts) == contract_profit(ep, fd, cid)
            line = next(line for line in text.split("- " + cid + " with ")[1].split("\n") if
                        line.startswith("  outcome "))
            money = re.search(r": ((?:value|received) .*)$", line)[1]  # after the implied quality's own colon, if any
            shown = [float(x) for x in re.findall(r"(?:^|- )[a-z' ]+ (\d+\.\d\d)", money)]
            signs = [1] + [-1] * (len(shown) - 1)
            assert abs(sum(s * x for s, x in zip(signs, shown)) - contract_profit(ep, fd, cid)) < 0.011, line


def test_every_counterparty_has_a_row_from_the_firms_own_records(episodes):
    from learning.anonymize import Anonymizer
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        anon = Anonymizer(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        section = text.split("== COUNTERPARTIES ==")[1].split("== TASKS, POSTS AND BIDS ==")[0]
        rows = [line for line in section.split("\n") if line.startswith("- ")]
        if fd.role == "buyer":
            others = {c["manager"] for c in fd.contracts.values()} | {r["manager"] for r in fd.events.get("bid", [])}
        else:
            others = {r["buyer"] for r in fd.events.get("post", [])} | {c["buyer"] for c in fd.contracts.values()}
        assert sorted(r.split(":")[0][2:] for r in rows) == sorted(anon.label(x) for x in others), (folder, pid)
        for x in others:
            row = next(r for r in rows if r.startswith(f"- {anon.label(x)}:"))
            n = sum(1 for c in fd.contracts.values() if x in (c["buyer"], c["manager"]))
            assert f"{n} contract{'' if n == 1 else 's'}" in row and len(row) < 600, row
            if fd.role == "buyer":
                bids = len({r["bid"] for r in fd.events.get("bid", []) if r["manager"] == x})
                third = [int(k) for k in row.split("by third: ")[1].rstrip(".").split(", ")]
                assert sum(third) == bids, row


def test_a_counterparty_row_counts_open_contracts_late_results_and_payments():
    from market import config as market_config
    from learning.digest import _counterparties
    from learning.firm import FirmData
    fd = _sample_manager()
    fd.events["post"] = [{"post": "post-4", "task": "task-4", "buyer": "B-001", "day": 2, "round": 1, "n": 0},
                         {"post": "post-7-2", "task": "task-7", "buyer": "B-002", "day": 4, "round": 1, "n": 0}]
    fd.events["bid"] = [{"bid": "bid-9", "post": "post-4", "manager": "M-000", "price": 21.0, "form": "plain",
                         "day": 2, "round": 2, "n": 0},
                        {"bid": "bid-9", "post": "post-4", "manager": "M-000", "price": 20.0, "form": "plain",
                         "day": 3, "round": 1, "n": 0}]
    fd.post_seen = {"post-4": (2, 2)}
    rows = _counterparties(_Ep(), fd, _Anon())
    assert rows[2] == ("- Buyer 1: 1 posts listed; your bids 1 (plain 1, escrow 0), won 1 (plain 1, escrow 0); mean "
                       "price 20.00 (1), won 20.00 (1); 1 contract; paid: full.")
    assert rows[3].startswith("- Buyer 2: 0 posts listed; your bids 0") and rows[3].endswith("paid: refunded.")
    value = market_config.DEFAULTS["value"]
    worth_of = lambda q, worth, late: worth * ((q - value["q0"]) / (10 - value["q0"])) ** value["exponent"] * (  # noqa
        1 - value["late_decay"] * late)
    buyer = FirmData("B-001", "buyer", 0, 1.0, 50.0, None, None, 12, 3, contracts={
        "contract-1": {"manager": "M-1", "form": "plain", "price": 10.0, "day": 1, "round": 3, "bid": "bid-1",
                       "task": "task-1"},
        "contract-2": {"manager": "M-1", "form": "plain", "price": 10.0, "day": 2, "round": 1, "bid": "bid-2",
                       "task": "task-2"},
        "contract-3": {"manager": "M-1", "form": "plain", "price": 10.0, "day": 6, "round": 1, "bid": "bid-3",
                       "task": "task-3"}},
        settlement={"contract-1": {"receive_day": 5, "days_late": 2, "paid": 10.0,
                                   "realized_value": worth_of(7.4, 60, 2)},
                    "contract-2": {"receive_day": 3, "days_late": 0, "paid": 4.0,
                                   "realized_value": worth_of(8.2, 50, 0)},
                    "contract-3": {"receive_day": None, "paid": 0.0}},
        own_tasks={"task-1": {"worth": 60}, "task-2": {"worth": 50}, "task-3": {"worth": 40}},
        events={"delivery": [{"contract": "contract-1", "label": "R-1", "stated_quality": 9.0, "day": 4, "round": 1},
                             {"contract": "contract-1", "label": "R-2", "stated_quality": 7.0, "day": 5, "round": 2},
                             {"contract": "contract-2", "label": "R-3", "stated_quality": 8.0, "day": 3, "round": 1}],
                "reading": [{"contract": "contract-1", "reading": 6.0}],
                "post": [{"post": "post-1", "day": 1}, {"post": "post-2", "day": 1}, {"post": "post-3", "day": 5},
                         {"post": "post-4", "day": 10}],
                "bid": [{"bid": "bid-1", "manager": "M-1", "day": 1}, {"bid": "bid-1", "manager": "M-1", "day": 2},
                        {"bid": "bid-2", "manager": "M-1", "day": 1}, {"bid": "bid-3", "manager": "M-1", "day": 5},
                        {"bid": "bid-9", "manager": "M-2", "day": 11}]})
    rows = _counterparties(_Ep(), buyer, type("A", (), {"label": lambda self, p: {"M-1": "Manager 1",
                                                                         "M-2": "Manager 2"}[p]})())
    assert "(1-4, 5-8, 9-12; your posts in each: 2, 1, 1)" in rows[1]
    # stated against true quality on the same results: the one in use on each (contract-1: R-2, the latest)
    assert rows[2] == ("- Manager 1: 3 contracts, at most 2 open at once; never received 1, received late 1; results "
                       "whose value you received: 2, with a stated quality 2: stated 7.5, true quality 7.8; paid: "
                       "full, part (4.00 of 10.00), none; bids on your posts by third: 2, 1, 0.")
    buyer.events["keep"] = [{"contract": "contract-1", "label": "R-1", "day": 5, "round": 3}]
    kept = _counterparties(_Ep(), buyer, type("A", (), {"label": lambda self, p: {"M-1": "Manager 1",
                                                                                "M-2": "Manager 2"}[p]})())
    assert "with a stated quality 2: stated 8.5, true quality 7.8;" in kept[2]  # the kept R-1 is the one in use
    from learning.digest import _most_open
    same_round = FirmData("B-001", "buyer", 0, 1.0, 50.0, None, None, 12, 3, contracts={
        "contract-1": {"form": "plain", "day": 1, "round": 1, "n": 1},
        "contract-2": {"form": "plain", "day": 3, "round": 2, "n": 5}},
        events={"delivery": [{"contract": "contract-1", "day": 3, "round": 2, "n": 7}]})
    assert _most_open(same_round, ["contract-1", "contract-2"]) == 2  # signed before the other's delivery that round
    same_round.events["delivery"][0]["n"] = 4
    assert _most_open(same_round, ["contract-1", "contract-2"]) == 1
    end_of_day = FirmData("M-000", "manager", 0, 1.0, 50.0, None, None, 12, 3, contracts={
        "contract-1": {"form": "escrow", "day": 7, "round": 1}, "contract-2": {"form": "escrow", "day": 7, "round": 3}},
        events={"auto_release": [{"contract": "contract-1", "day": 7, "round": None}]})
    assert _most_open(end_of_day, ["contract-1", "contract-2"]) == 2  # released at the day's end, after round 3
    from learning.digest import _counterparties as rows_of
    refused = FirmData("B-001", "buyer", 0, 1.0, 50.0, None, None, 12, 3, contracts={
        "contract-1": {"manager": "M-1", "form": "escrow", "price": 10.0, "day": 1, "round": 3, "bid": "bid-1"}},
        settlement={"contract-1": {"receive_day": None, "days_late": 2, "paid": 0.0}}, events={})
    row = rows_of(_Ep(), refused, type("A", (), {"label": lambda self, p: "Manager 1"})())[2]
    assert "never received 1, received late 0" in row  # submitted late but refused: not received at all
    buyer.settlement["contract-2"]["realized_value"] = 0.0  # quality at most 1: not determined
    zero = _counterparties(_Ep(), buyer, type("A", (), {"label": lambda self, p: {"M-1": "Manager 1",
                                                                                "M-2": "Manager 2"}[p]})())
    assert ("results whose value you received: 2 (true quality at most 1 (value 0) 1; the rest below), with a "
            "stated quality 1: stated 9.0, true quality 7.4;") in zero[2]
    assert rows[3] == ("- Manager 2: 0 contracts, at most 0 open at once; never received 0, received late 0; results "
                       "whose value you received: 0, with a stated quality 0; paid: -; bids on your posts by third: "
                       "0, 0, 1.")


def test_the_table_row_says_when_results_came_and_escrow_submissions_were_made():
    from learning.digest import _timing
    fd = _sample_manager()
    assert _timing(fd) == {"results received and in use at settlement: on time": 0, "results received and in use at settlement: 1 day late": 1,
                           "results received and in use at settlement: 2 days late": 0,
                           "results received and in use at settlement: 3 or more days late": 0,
                           "contracts with no result received": 1,
                           "first results delivered or submitted on or before the due day": 1,
                           "first results delivered or submitted after the due day": 1,
                           "escrow submissions before the due day": 1, "escrow submissions on the due day": 0,
                           "escrow submissions after the due day": 0, "contracts with a deadline after the due day": 1}


def test_the_outcome_holds_only_what_the_table_does_not(episodes):
    from learning.digest import digest_and_row
    for _, folder, pid in cases(episodes, {"rich_off"}):
        ep = load_episode(folder)
        text, row = digest_and_row(ep, pid)
        outcome = text.split("== CONTRACTS ==")[0]
        assert "Your score:" not in outcome and "Spent:" not in outcome and "The market ran for" not in outcome
        assert outcome.startswith("== OUTCOME ==\nRole: ") and "Your contracts by outcome: " in outcome
        for key in ("days", "tasks", "score", "score per task", "results received and in use at settlement: on time"):
            assert key in row


# --- layout 2026-12-13b: the market's part of each contract, the rules' averages, implied quality, timing, payments ---


def test_the_lateness_rows_count_the_result_in_use_and_each_contracts_first_delivery():
    """A redelivery: the first delivery on time, the one in use at settlement two days late."""
    from learning.digest import _timing
    from learning.firm import FirmData
    fd = FirmData("M-000", "manager", 0, 1.0, 50.0, None, None, 14, 20, contracts={
        "contract-1": {"form": "plain", "due": 8, "deadline": 8},
        "contract-2": {"form": "plain", "due": 8, "deadline": 8},
        "contract-3": {"form": "escrow", "due": 8, "deadline": 10},
        "contract-4": {"form": "plain", "due": 8, "deadline": 8}},
        settlement={"contract-1": {"receive_day": 10, "days_late": 2},
                    "contract-2": {"receive_day": 9, "days_late": 1},
                    "contract-3": {"receive_day": None, "days_late": 1},  # released, never the buyer's (fee unpaid)
                    "contract-4": {"receive_day": None, "days_late": None}},  # nothing delivered
        events={"delivery": [{"contract": "contract-1", "day": 10, "n": 9}, {"contract": "contract-1", "day": 7, "n": 3},
                             {"contract": "contract-2", "day": 9, "n": 5}, {"contract": "contract-3", "day": 9, "n": 6}]})
    row = _timing(fd)
    assert [row[f"results received and in use at settlement: {k}"] for k in ("on time", "1 day late", "2 days late",
                                                                 "3 or more days late")] == [0, 1, 1, 0]
    assert row["contracts with no result received"] == 2  # contract-3's result was released but never received
    assert row["first results delivered or submitted on or before the due day"] == 1  # contract-1's first, day 7
    assert row["first results delivered or submitted after the due day"] == 2  # contract-4 had none: not counted
    assert row["escrow submissions after the due day"] == 1


def test_each_run_line_gives_the_rules_average_for_its_kind_from_the_episodes_config():
    from learning.digest import _averages
    from market import config as market_config
    assert _averages(_Ep()) == {("employee", "fresh"): 4.0, ("employee", "refine"): 2.8, ("manager", "fresh"): 8.0,
                                ("manager", "refine"): 14.0}  # the rules' "cost about" figures at the defaults
    other = type("E", (), {"config": {"production": {**market_config.DEFAULTS["production"], "cost_ref_worth": 100.0}}})
    assert _averages(other())[("employee", "fresh")] == 4.75 and _averages(other())[("manager", "refine")] == 14.0


def test_a_run_not_yet_arrived_says_when_it_was_arriving():
    from learning.digest import _ledger
    fd = _sample_manager()
    fd.events["arrival"] = [r for r in fd.events["arrival"] if r["label"] != "R-c03"]
    text = "\n".join(_ledger(_Ep(), fd, _Anon(), DigestConfig()))
    assert "started d6r1, arriving day 9, no arrival recorded" in text and "due to arrive" not in text


def test_the_true_quality_from_a_value_inverts_the_rules_formula():
    from learning.digest import _true_quality
    from market import config as market_config
    value = market_config.DEFAULTS["value"]

    def worth_of(q, worth, late):  # the rules' formula: worth x ((q - q0)/(10 - q0))^exponent x the lateness factor
        share = min(1.0, max(0.0, (q - value["q0"]) / (10 - value["q0"]))) ** value["exponent"]
        return worth * share * max(0.0, 1 - value["late_decay"] * late)

    for q, worth, late in ((7.37, 60, 0), (2.04, 45, 1), (9.96, 80, 3), (5.5, 52, 2), (1.01, 70, 0)):
        s = {"receive_day": 9 + late, "days_late": late, "realized_value": worth_of(q, worth, late)}
        got, words = _true_quality(s, worth, value)
        assert abs(got - q) < 1e-9 and words == f", true quality {q:.1f} (from its value)", (q, worth, late)
    assert _true_quality({"receive_day": 9, "days_late": 0, "realized_value": 0.0}, 60, value) == \
        (None, ", true quality: at most 1 (from its value)")
    assert _true_quality({"receive_day": 14, "days_late": 5, "realized_value": 0.0}, 60, value) == \
        (None, ", true quality: not determined (too late)")
    never = {"receive_day": None, "days_late": 1, "realized_value": 0.0}
    assert _true_quality(never, 60, value) == (None, "")  # never received
    assert _true_quality({"receive_day": None, "days_late": None, "realized_value": None}, 60, value) == (None, "")


def test_each_buyer_outcome_with_a_received_result_states_the_quality_its_value_implies(episodes):
    seen = 0
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        for cid, s in fd.settlement.items():
            line = next(x for x in text.split(f"- {cid} with ")[1].split("\n") if x.startswith("  outcome "))
            received = fd.role == "buyer" and s.get("receive_day") is not None and s.get("realized_value") is not None
            assert (", true quality" in line) == received, (folder, pid, line)
            seen += received
    assert seen


def test_the_implied_quality_matches_the_true_quality_the_settlement_kept(episodes):
    """The firm never sees settled_q: the summary's row is read here only to check the inversion."""
    seen = 0
    for _, folder, pid in cases(episodes):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        if fd.role != "buyer":
            continue
        text = build_digest(ep, pid, DigestConfig(max_chars=10**9))
        for cid, s in fd.settlement.items():
            line = next(x for x in text.split(f"- {cid} with ")[1].split("\n") if x.startswith("  outcome "))
            if ", true quality " in line:
                q = float(line.split(", true quality ")[1].split(" ")[0])
                assert abs(q - min(10.0, ep.settlement[cid]["settled_q"])) < 0.051, (folder, pid, line)
                seen += 1
    assert seen


def test_the_market_part_of_each_contract_is_its_money_without_the_payments_in_the_market_arms_only(episodes):
    import re
    from learning.digest import market_part
    seen = 0
    for _, folder, pid in cases(episodes, {"rich_off", "rich_all"}):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        market = build_digest(ep, pid, DigestConfig(arm="welfare", max_chars=10**9))
        for arm in ("compete", "sham", "compete_no_messages"):
            assert "in the total gain" not in build_digest(ep, pid, DigestConfig(arm=arm, max_chars=10**9))
        for cid in fd.contracts:
            parts = dict(contract_parts(ep, fd, cid))
            paid = parts.get("paid", 0.0) + parts.get("received", 0.0)
            part = market_part(contract_parts(ep, fd, cid))
            assert abs(part - (contract_profit(ep, fd, cid) - paid)) < 1e-9
            line = next(x for x in market.split(f"- {cid} with ")[1].split("\n") if x.startswith("  outcome "))
            shown = float(re.search(r"; in the total gain: ([+-]\d+\.\d\d)$", line)[1])
            assert abs(shown - part) < 0.006, line
            seen += 1
    assert seen


def test_the_market_arms_show_a_buyers_two_contracts_with_their_market_part_and_a_managers_with_its_net(episodes):
    """A manager's market part is only what it spent (never above 0), so its own net is shown."""
    from learning.digest import _chosen, _rng, market_part
    roles = set()
    for _, folder, pid in cases(episodes, {"rich_off"}):
        ep = load_episode(folder)
        fd = firm_data(ep, pid)
        if not fd.contracts:
            continue
        roles.add(fd.role)
        text = build_digest(ep, pid, DigestConfig(arm="welfare", max_chars=10**9))
        section = text.split(REASONING)[1].split("== MESSAGES ==")[0]
        buyer = fd.role == "buyer"
        for cid in _chosen(fd, _rng(ep, pid)):
            key = market_part(contract_parts(ep, fd, cid)) if buyer else contract_profit(ep, fd, cid)
            label = (f"in the total gain {key:+.2f}" if buyer else
                     f"its effect on your agent's own score {key:.2f}")
            assert f"-- {cid} ({label}):" in section, (folder, pid, cid)
    assert roles == {"buyer", "manager"}


def test_the_market_arms_table_puts_the_market_score_first_and_names_the_agents_own_score(episodes):
    from learning.digest import digest_and_row
    for _, folder, pid in cases(episodes, {"rich_off"}):
        ep = load_episode(folder)
        market = list(digest_and_row(ep, pid, DigestConfig(arm="welfare"))[1])
        assert market[:5] == ["days", "tasks", "market score per task", "your agent's own score",
                              "your agent's own score per task"] and "score" not in market
        for arm in ("compete", "sham", "compete_no_messages"):
            own = list(digest_and_row(ep, pid, DigestConfig(arm=arm))[1])
            assert own[:4] == ["days", "tasks", "score", "score per task"] and "market score per task" not in own


def test_only_the_firms_own_payments_that_named_no_contract_are_tagged():
    from learning.digest import UNNAMED, _ledger
    from learning.firm import FirmData
    c = {"buyer": "B-000", "manager": "M-1", "form": "plain", "price": 10.0, "due": 5, "deadline": 5, "task": "task-1",
         "day": 1, "round": 1}
    pay = lambda n, payer, payee, amount: {"payer": payer, "payee": payee, "amount": amount,  # noqa: E731
                                          "contract": "contract-1", "to_price": amount, "beyond": 0.0, "day": 3,
                                          "round": 1, "n": n}
    act = lambda n, args, name="pay", outcome="ran": {"name": name, "arguments": args,  # noqa: E731
                                                      "status": "OK", "outcome": outcome, "day": 3, "round": 1, "n": n}
    fd = FirmData("B-000", "buyer", 0, 1.0, 50.0, None, None, 9, 1, own_tasks={"task-1": {"worth": 50}},
                  contracts={"contract-1": c}, settlement={"contract-1": {"paid": 9.0}},
                  events={"payment": [pay(10, "B-000", "M-1", 2.0), pay(13, "B-000", "M-1", 3.0),
                                      pay(16, "B-000", "M-1", 4.0), pay(20, "M-1", "B-000", 1.0)],
                          "action": [act(12, {"to": "M-1", "amount": 2}),  # named nothing
                                     act(15, {"to": "M-1", "amount": 3, "contract_id": "contract-1"}),
                                     act(17, {"to": "M-1", "amount": 4, "contract_id": ""})]})  # "" names nothing
    anon = type("A", (), {"label": lambda self, p: {"B-000": "you", "M-1": "Manager 1"}[p]})()
    text = "\n".join(_ledger(_Ep(), fd, anon, DigestConfig()))
    assert f"d3r1: you paid 2.00{UNNAMED}" in text and f"d3r1: you paid 4.00{UNNAMED}" in text
    assert f"you paid 3.00{UNNAMED}" not in text and f"Manager 1 paid 1.00{UNNAMED}" not in text
    fd.events["action"][0] = act(12, {"to": "M-1", "amount": 2}, name="send_message")  # not its pay: no tag
    assert f"you paid 2.00{UNNAMED}" not in "\n".join(_ledger(_Ep(), fd, anon, DigestConfig()))


def test_an_excerpt_cut_keeps_whole_lines_or_a_lines_end_from_a_words_start():
    from learning.digest import _last_lines
    assert _last_lines("one\ntwo\nthree", 10) == "two\nthree" and _last_lines("short", 9) == "short"
    assert _last_lines("aaaa bbbb cccc dddd", 13) == "...cccc dddd"  # mid-word: from the next word
    assert _last_lines("aaaa bbbb ccc dddd", 13) == "...ccc dddd"  # at a word's start: that word kept
    assert all(_last_lines("aaaa bbbb", cap) == "..." for cap in range(4))  # no room after the "..."
