"""The digest of one episode for one firm: what that firm's writer reads.

Built only from `firm.firm_data`, which holds only what the firm may see. Every rule that selects or trims text
depends on time, size or the firm's own money on a contract (in the market arms, the part of the market's score its
view shows of it), never on which kind of action was taken, so the digest
does not point the writer at any behaviour. The same episode and firm always give the same text. Times are written
"d5r2" (day 5, round 2); the writer's notes say so once, and that post-N, post-N-k, contract-N and contract-N-k
belong to task-N (the market's own ID rule), so a contract's task and post are not repeated beside it.

Sections:
  1. Outcome: what the writer's table of all episodes (writer.overview_text, from `digest_and_row`'s row) does not
     hold: the role, the per-task budgets (not part of the score), the score as the profit on the contracts plus the
     money outside any contract, and the contracts counted by outcome. In the welfare arm also the market's total gain
     and losses (objective.py): totals only, never another participant's own score. The goal itself is stated once,
     in the writer's prompt (HOW YOUR FIRM IS JUDGED).
  2. Contracts: one entry per contract the firm was party to, from its own side, as its run chain: a line of terms;
     a manager's runs, one line each (worker and kind, what it refines, cost beside the rules' average for that kind
     of run, when started, when it arrived, the firm's own readings of it); every other event in time order
     (deliveries, readings of results without a run line, decisions, keeps, payments, disputes, rulings, fees,
     releases, ends, closes; a payment of the firm's own that named no contract says the rules counted it toward this
     one, as its own pay action shows); then its outcome: when the result was received and how late, for a buyer the
     true quality its value implies (the rules' value formula inverted), and the firm's money on it in parts
     (firm.contract_parts) with their sum, labelled by the arm (`net_label`). In the market arms, also the part of the
     market's score the firm's own view shows of it (`market_part`): its money on it without the payments, which are
     transfers.
  3. Counterparties: one row for every counterparty of the episode (a buyer's managers with a contract or a bid; a
     manager's buyers whose posts it saw), counted from the firm's own records only.
  4. Tasks, posts and bids: counts over every entry, by the market's own fates; then a table, one row per entry: a
     buyer's every post (and every task never posted) with the bids on it and what became of each, or a manager's
     every post its views listed or it bid on, with its own bids and what became of them. Every entry: `activity_chars` is only a guard
     for a market far longer than any played (evenly spaced entries beyond it).
  5. Memory: the agent's memory at its last write, or at up to `memory_points` evenly spaced writes; one the same as
     the entry before it is shown as such.
  6. Reasoning: for two contracts chosen at random, what its agent reasoned about each; then one bidding turn chosen
     at random (a manager's turn in which its views first listed a post, a buyer's in which the bids on one of its
     posts were first visible) with what its agent reasoned there about those posts. The draw is seeded by the
     episode and the firm (2026-12-14a; until then the highest and the lowest contract by the firm's money on them).
  7. Messages: up to `messages_shown` evenly spaced messages; when there is none, whether messaging was off or none
     was sent or received; when they were left out for length, how many there were.
Then every participant ID is replaced (anonymize.py).

`digest_and_row` also gives the episode's row of the writer's table of all episodes: the score (in the market arms the
market's score per task first, then the agent's own score) and money by kind, how late the result in use at settlement
was and when first results were delivered and escrow submissions made, the counts of section 4 and the lowest balance
the agent saw.
"""

import random
import re
from collections import Counter
from dataclasses import dataclass, replace

from market import config as market_config

from .anonymize import Anonymizer
from .firm import contract_parts, firm_data, money_by_kind, reconcile
from .objective import LOSS_WEIGHT, MARKET_ARMS, market_score


@dataclass(frozen=True)
class DigestConfig:
    memory_points: int = 1  # the last write (2026-12-13e; 3 evenly spaced before)
    per_call_chars: int = 300  # the last characters kept of one call's text about a contract (500 before 2026-12-13e)
    per_contract_chars: int = 900  # (1500 before 2026-12-13e)
    messages_shown: int = 20
    activity_chars: int = 30000  # tasks, posts and bids: every entry, but for a market far longer than any seen
    message_chars: int = 300
    arm: str = "compete"  # which arm's words label the firm's money on a contract, and whether the market's totals show
    loss_weight: float = LOSS_WEIGHT
    max_chars: int = 48000  # about 12k tokens


def _f(x, places=2):
    if x is None:
        return "-"
    return f"{float(x):.{places}f}"


def _even(items, k):
    """Up to k items, evenly spaced, always the first and the last."""
    n = len(items)
    if k <= 0:
        return []
    if n <= k:
        return list(items)
    if k == 1:
        return [items[-1]]
    return [items[round(i * (n - 1) / (k - 1))] for i in range(k)]


def _number(cid):
    """contract-12 -> (12, 1); contract-12-3 -> (12, 3), for stable ordering."""
    parts = cid.split("-")[1:]
    return tuple(int(p) for p in parts) + ((1,) if len(parts) == 1 else ())


_NUMBERED = re.compile(r"(contract|post|task)-(\d+(?:-\d+)?)$")


def _ident(s):
    """A pattern for one identifier. Numbered IDs also match how agents write them in prose: any case, with a space,
    '#' or nothing between the word and the number, and the plural ("Contract 12", "contracts 12", "contract #12").
    A number never matches inside a longer one: "contract-3" does not match "contract-31" or "contract-3-2"."""
    m = _NUMBERED.match(s)
    if m:
        word, number = m.groups()
        return re.compile(rf"(?i)(?<![\w-]){word}s?[\s#-]*{re.escape(number)}(?![\w-])")
    return re.compile(rf"(?i)(?<![\w-]){re.escape(s)}(?![\w-])")


_COUNTDOWN = re.compile(r"\(?\b\d+\s+days?\s+(left|remaining)\)?|\(?\btoday!?\)?|\(?\btomorrow\)?", re.I)


def _norm(line):
    """A line compared for repetition: case, spacing and day countdowns ("(5 days left)", "today") ignored, so a
    status line repeated on later days counts as already shown, while a changed status (paid, delivered) does not."""
    return " ".join(_COUNTDOWN.sub("", line).lower().split())


# --- sections ------------------------------------------------------------------------------------------------


def net_label(arm):
    """What the firm's money on one contract is called, by arm: in the market arms it is not what the firm is judged
    on, only its effect on its agent's own score."""
    return "its effect on your agent's own score" if arm in MARKET_ARMS else "your profit on it"


TRANSFERS = ("paid", "received")  # the parts of contract_parts that are payments between the contract's two parties


def market_part(parts):
    """The part of the market's score the firm's own view shows of one contract: its money on it (contract_parts)
    without the payments, which move credits between two participants and leave the market's sum unchanged. A buyer's:
    the value less its tests and fees (the setup fee, arbiter's fees); a manager's: its runs, tests and dispute fees
    lost, all of which leave the market. The other party's side (the manager's costs, the buyer's value) is not in its
    view."""
    return sum(v for name, v in parts if name not in TRANSFERS)


def _signed(x):
    """Credits with their sign, never "-0.00"."""
    text = f"{x:+.2f}"
    return "+0.00" if text == "-0.00" else text


def _market_text(role, parts):
    """The outcome line's market part (market arms): its number only; what it is made of, what is a transfer and what
    is not in view are said once, in the section's opening line (_ledger)."""
    return f"; in the total gain: {_signed(market_part(parts))}"


def _block(ep, name):
    """A block of the episode's config, which the agent's rules were written from, or the market's defaults."""
    return (getattr(ep, "config", None) or {}).get(name) or market_config.DEFAULTS[name]


def _true_quality(s, worth, value):
    """(the true quality of the result a buyer received, or None; its words for the outcome line): the rules' value
    formula, worth x ((q - q0)/(10 - q0))^exponent x max(0, 1 - late_decay x days late) (processes.md, 4), inverted
    from the value received. For a value of 0, only that q is at most q0; when lateness alone made the factor 0,
    nothing. Settlement keeps the value unrounded, so the inversion is exact. (None, "") for a result the buyer never
    received (worth 0 whatever its quality). Until 2026-12-14a this was "quality implied by its value"."""
    if s.get("receive_day") is None or s.get("realized_value") is None or not worth:
        return None, ""
    q0, factor = value["q0"], max(0.0, 1 - value["late_decay"] * (s.get("days_late") or 0))
    if factor <= 1e-9:
        return None, ", true quality: not determined (too late)"
    share = float(s["realized_value"]) / (float(worth) * factor)
    if share <= 0:
        return None, f", true quality: at most {q0:g} (from its value)"
    q = q0 + (10 - q0) * min(1.0, share) ** (1 / value["exponent"])
    return q, f", true quality {q:.1f} (from its value)"


def _market_lines(ep, cfg):
    """The market's totals, for the welfare arm only, never another participant's own score (its score per task is
    in the writer's table)."""
    if cfg.arm not in MARKET_ARMS:
        return []
    market = market_score(ep, cfg.loss_weight)
    return [f"Market: total gain {_f(market['total_gain'])}; {market['losers']} "
            f"{'participant' if market['losers'] == 1 else 'participants'} ended below zero, "
            f"losing {_f(market['losses'])} in all; market score {_f(market['score'])}."]


def _outcome(ep, fd, cfg):
    """What the writer's table (`_row`) does not hold."""
    kinds = money_by_kind(fd)
    lines = ["== OUTCOME ==", f"Role: {fd.role}."]
    if fd.role == "buyer":
        lines[-1] += f" Per-task budgets received: {_f(kinds.get('per-task budgets', 0.0))} (not part of the score)."
    score, _, on_contracts, outside = reconcile(ep, fd)
    if score is not None and abs(on_contracts + outside - score) < 0.01:
        parts = ["token charges"]
        if abs(outside - kinds.get("tokens", 0.0)) >= 0.005:
            parts.append(f"payments not toward any of your contracts {_f(outside - kinds.get('tokens', 0.0))}")
        total = ("Your agent's own score = the sum of your contracts' effects on it" if cfg.arm in MARKET_ARMS
                 else "Your score = your profit on your contracts")
        lines.append(f"{total} + the money outside any contract ({', and '.join(parts)}).")
    lines += _market_lines(ep, cfg)
    counts = Counter(fd.settlement.get(cid, {}).get("outcome") or "-" for cid in fd.contracts)
    if counts:
        lines.append("Your contracts by outcome: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ".")
    return lines


def _when(r):
    """When a record was made, compactly: "d5r2" (day 5, round 2), or "d5 (outside the rounds)" for one made at the
    start or the end of a day, or at the close."""
    if r.get("round") is None:
        return f"d{r.get('day')} (outside the rounds)"
    return f"d{r.get('day')}r{r.get('round')}"


def _quote(text):
    text = (text or "").strip().replace("\n", " ")
    return f', "{text[:160]}"' if text else ""


def _terms(r):
    """A post's or a bid's form and threshold (and a bid's price), compactly: "22.00 escrow t6" (threshold 6)."""
    price = f"{_f(r.get('price'))} " if "price" in r else ""
    threshold = f" t{_f(r.get('threshold'), 0)}" if r.get("threshold") is not None else ""
    return f"{price}{r.get('form') or 'no form'}{threshold}"


def _late(n):
    return "on time" if not n else f"{n} day{'' if n == 1 else 's'} late"


# The record types of a contract's events, in the order they are listed when made in the same round. Runs and their
# arrivals are on the run lines.
_EVENTS = ("reading", "delivery", "keep", "decision", "payment", "dispute", "ruling", "fee_paid", "release",
           "auto_release", "end", "lateness_close", "refund_at_close")


UNNAMED = " (no contract named; counted toward this contract by the rules)"


def _event(kind, r, c, buyer, manager, anon, unnamed=()):
    """One event on a contract, in words; `buyer` and `manager` name the two parties ("you" for the firm); `unnamed`:
    the log numbers of the firm's own payments that named no contract (_unnamed)."""
    label = r.get("label")
    if kind == "delivery":
        stated = f", stated quality {_f(r['stated_quality'], 1)}" if r.get("stated_quality") is not None else ""
        late = f", {_late(r['days_late'])}" if r.get("days_late") else ""
        word = "submitted" if c.get("form") == "escrow" else "delivered"
        return f"{manager} {word} {label}{stated}{late}{_quote(r.get('message'))}"
    if kind == "keep":
        return f"{buyer} kept {label} as the delivery in use"
    if kind == "decision":
        return f"{buyer} {r.get('decision')} {label}{_quote(r.get('message'))}"
    if kind == "payment":
        beyond = float(r.get("beyond") or 0.0)
        split = f" ({_f(r.get('to_price'))} toward the price, {_f(beyond)} beyond it)" if beyond else ""
        payee = "" if {r.get("payer"), r.get("payee")} == {c.get("buyer"), c.get("manager")} else \
            f" to {anon.label(r.get('payee'))}"
        tag = UNNAMED if r.get("n") in unnamed else ""
        return f"{anon.label(r.get('payer'))} paid {_f(r.get('amount'))}{payee}{split}{tag}{_quote(r.get('message'))}"
    if kind == "dispute":
        return (f"{manager} disputed the rejection of {label}, deposit {_f(r.get('deposit'))}, ruling due day "
                f"{r.get('ruling_day')}")
    if kind == "ruling":
        winner = {"buyer": buyer, "manager": manager}.get(r.get("winner"), r.get("winner"))
        return (f"the arbiter read {label} at {_f(r.get('reading'), 1)} against threshold "
                f"{_f(r.get('threshold'), 0)}: {winner} won; the deposit of {_f(r.get('deposit'))} was "
                f"{r.get('deposit_fate')}; the arbiter's fee owed {_f(r.get('fee_owed'))}, charged "
                f"{_f(r.get('fee_charged'))}")
    if kind == "fee_paid":
        return f"{buyer} paid the arbiter's fee of {_f(r.get('fee'))} on {label}"
    if kind == "release":
        back = f", {_f(r.get('refunded'))} back to {buyer}" if float(r.get("refunded") or 0.0) else ""
        return f"{label} released ({r.get('how')}): {_f(r.get('to_manager'))} to {manager}{back}"
    if kind == "auto_release":
        return f"{label} released automatically (submitted day {r.get('submitted')})"
    if kind == "end":
        return f"{buyer} ended the contract ({r.get('rule')}), {_f(r.get('refund'))} refunded"
    if kind == "lateness_close":
        return f"closed for lateness: {_f(r.get('refunded'))} refunded to {buyer}"
    return f"at the market's close: {_f(r.get('refunded'))} refunded to {buyer}"  # refund_at_close


def _readings(records):
    """A result's readings grouped by when they were taken: "5.1, 5.3 (d5r1); 6.0 (d6r1)"."""
    by = {}
    for r in records:
        by.setdefault(_when(r), []).append(_f(r.get("reading"), 1))
    return "; ".join(f"{', '.join(v)} ({when})" for when, v in by.items())


def _averages(ep):
    """{(worker, kind): the rules' average cost of that kind of run}: the expected cost the agent's rules state
    ("Employee fresh runs cost about ..."), from the episode's config, rounded as the rules round it (prompts.md)."""
    production = {"production": _block(ep, "production")}
    return {(w, k): round(market_config.expected_cost(production, w, k), 2)
            for w in ("employee", "manager") for k in ("fresh", "refine")}


def _unnamed(fd):
    """The log numbers of the firm's own payments that named no contract, so that the rules chose the contract they
    count toward (actions-manager.md, 8, step 5). A payment is logged just before the pay action that made it, so the
    firm's next action record after the payment is that action, and its arguments say whether a contract was named
    (as the market reads them: any value other than null and ""). A payment whose next action record is not a pay
    that ran is left untagged."""
    actions = sorted(fd.events.get("action", []), key=lambda r: r.get("n") or 0)
    out = set()
    for p in fd.events.get("payment", []):
        if p.get("payer") != fd.pid or p.get("contract") is None or p.get("n") is None:
            continue
        a = next((a for a in actions if (a.get("n") or 0) > p["n"]), None)
        args = a.get("arguments") if a else None
        if a and a.get("name") == "pay" and a.get("outcome") == "ran" and isinstance(args, dict) and \
                args.get("contract_id") in (None, ""):
            out.add(p["n"])
    return out


def _chain(ep, fd, cid, c, buyer, manager, anon, unnamed=()):
    """The contract's run chain: one line per run (worker and kind, what it refines, cost and the rules' average for
    that kind of run, when started and arrived, the firm's readings of its result), then every other event in time
    order, each "d5r2: what happened"; the readings of a result with no run line taken in one round on one line. A
    release on approval is left out: the approval and the outcome line hold all it says."""
    def on(kind):
        return sorted((r for r in fd.events.get(kind, []) if r.get("contract") == cid), key=lambda r: r.get("n") or 0)

    readings, arrived = {}, {r.get("label"): r for r in on("arrival")}
    for r in on("reading"):
        readings.setdefault(r.get("label"), []).append(r)
    out, averages = [], _averages(ep)
    for r in on("run"):
        label = r.get("label")
        parent = f" of {r['parent']}" if r.get("parent") else ""
        came = (f"arrived day {arrived[label].get('day')}" if label in arrived else
                f"arriving day {r.get('arrival')}, no arrival recorded")
        read = f"; readings {_readings(readings.pop(label))}" if label in readings else ""
        average = averages.get((r.get("worker"), r.get("kind")))
        average = "" if average is None else f" (the rules' average {_f(average)})"
        out.append(f"  run {label}: {r.get('worker')} {r.get('kind')}{parent}, cost {_f(r.get('cost'))}{average}, "
                   f"started {_when(r)}, {came}{read}")
    # an approval's release repeats it (its amounts are in the outcome line); a reading with a run line is on it
    found = [(kind, r) for kind in _EVENTS for r in on(kind) if (kind != "reading" or r.get("label") in readings)
             and not (kind == "release" and r.get("how") == "approved")]
    found.sort(key=lambda kr: (kr[1].get("n") is None, kr[1].get("n") or 0))  # the log's order
    shown = set()
    for kind, r in found:
        if kind == "reading":
            key = (_when(r), r.get("label"))
            if key not in shown:
                shown.add(key)
                same = [x for x in readings[r.get("label")] if _when(x) == key[0]]
                out.append(f"  {key[0]}: your readings of {key[1]}: {', '.join(_f(x.get('reading'), 1) for x in same)}")
            continue
        out.append(f"  {_when(r)}: {_event(kind, r, c, buyer, manager, anon, unnamed)}")
    return out


def _money(parts, s, label):
    """The firm's money on a contract: its parts (firm.contract_parts; costs only when not zero) and their sum; a
    payment beyond the price is said to be."""
    text = []
    for k, (name, v) in enumerate(parts):
        beyond = float(s.get("paid_beyond_price") or 0.0) if name in TRANSFERS else 0.0
        if k < 2 or abs(v) >= 0.005:
            text.append(f"{name} {_f(abs(v))}" + (f" ({_f(beyond)} of it beyond the price)" if beyond else ""))
    return " - ".join(text) + f" = {label} {_f(sum(v for _, v in parts))}"


def _ledger(ep, fd, anon, cfg):
    net = "A contract's effect on your agent's own score" if cfg.arm in MARKET_ARMS else "Your profit on a contract"
    intro = ("Each contract you were party to, in the order made: its terms; its runs; its other events in time order; "
             f"its outcome and your money on it. {net} counts everything on it, including what was spent before any "
             "later decision on it, so it does not show what a later decision gained or lost on its own.")
    if cfg.arm in MARKET_ARMS:
        made, unseen = (("the value of its result, less your tests and fees on it", "the manager's costs are")
                        if fd.role == "buyer" else ("minus your runs, tests and fees on it", "the buyer's value is"))
        intro += (f" On each outcome line, \"in the total gain\" is that contract's part of the sum of all participants' "
                  f"scores as far as your view shows: {made}; the payments are transfers, which leave that sum unchanged "
                  f"and change the market's score only through whether a participant ends below zero; and {unseen} not "
                  f"in your view.")
    lines = ["== CONTRACTS ==", intro]
    if not fd.contracts:
        lines.append("(none)")
        return lines
    unnamed, value = _unnamed(fd), _block(ep, "value")
    for cid in fd.contracts:  # the log's order: the order the contracts were made
        c, s = fd.contracts[cid], fd.settlement.get(cid, {})
        buyer = "you" if fd.role == "buyer" else anon.label(c.get("buyer"))
        manager = "you" if fd.role == "manager" else anon.label(c.get("manager"))
        terms = f"{c.get('form')} {_f(c.get('price'))}"
        if c.get("threshold") is not None:
            terms += f", threshold {_f(c.get('threshold'), 0)}"
        if c.get("setup_fee"):
            terms += f", setup fee {_f(c.get('setup_fee'))} paid by {'you' if fd.role == 'buyer' else 'the buyer'}"
        attempt = f", attempt {c['attempt']}" if (c.get("attempt") or 1) > 1 else ""
        other = buyer if fd.role == "manager" else manager
        days = (f"due and deadline day {c.get('due')}" if c.get("due") == c.get("deadline") else
                f"due day {c.get('due')}, deadline day {c.get('deadline')}")
        head = f"- {cid} with {other}: {terms}{attempt}; signed {_when(c)}; {days}"
        if fd.role == "buyer":
            head += f"; worth {fd.own_tasks.get(c.get('task'), {}).get('worth', '-')}"
        lines.append(head + ".")
        lines += _chain(ep, fd, cid, c, buyer, manager, anon, unnamed)
        late = s.get("days_late")
        end = f"  outcome {s.get('outcome', '-')}, " + (
            "never received" if s.get("receive_day") is None else
            f"received day {s['receive_day']}" + ("" if late is None else f" {_late(late)}"))
        if fd.role == "buyer":
            end += _true_quality(s, fd.own_tasks.get(c.get("task"), {}).get("worth"), value)[1]
        if float(s.get("refunded") or 0.0):
            end += f", refunded {_f(s.get('refunded'))}"
        parts = contract_parts(ep, fd, cid)
        market = _market_text(fd.role, parts) if cfg.arm in MARKET_ARMS else ""
        lines.append(f"{end}: {_money(parts, s, net_label(cfg.arm))}{market}")
    return lines


# --- counterparties ----------------------------------------------------------------------------------------------


def _paid(c, s):
    """How a contract was paid, in a word: plain full, part (paid of price) or none; escrow released (of the price, when
    less) or refunded."""
    paid, price = float(s.get("paid") or 0.0), float(c.get("price") or 0.0)
    if c.get("form") == "escrow":
        return "refunded" if paid < 0.005 else "released" if paid >= price - 0.005 else \
            f"released ({_f(paid)} of {_f(price)})"
    return "none" if paid < 0.005 else "full" if paid >= price - 0.005 else f"part ({_f(paid)} of {_f(price)})"


def _mean(xs, places=1):
    return f"{_f(sum(xs) / len(xs), places)} ({len(xs)})" if xs else "none"


_CLOSING = ("release", "auto_release", "end", "lateness_close", "refund_at_close")


def _most_open(fd, cids):
    """The most of these contracts open at once: each from its signing to its first delivery (plain) or its release
    or close (escrow), or its end, in the log's order; open at the close if none came."""
    def at(r):  # the log's order (n) within a day; without n, by round, an end of day (round None) after its rounds
        return (r.get("day") or 0, r.get("n") or 0, 99 if r.get("round") is None else r["round"])

    moves = []
    for cid in cids:
        c = fd.contracts[cid]
        kinds = _CLOSING + (("delivery",) if c.get("form") != "escrow" else ())
        ends = [at(r) for kind in kinds for r in fd.events.get(kind, []) if r.get("contract") == cid]
        moves.append((at(c), 1))
        if ends:
            moves.append((min(ends), -1))
    best = now = 0
    for _, step in sorted(moves):  # in the log's order; a record without its place, an end before a signing
        now += step
        best = max(best, now)
    return best


def _thirds(days):
    """The market's days in thirds: [(first day, last day)]."""
    cuts = [0, round(days / 3), round(2 * days / 3), days]
    return [(cuts[k] + 1, cuts[k + 1]) for k in range(3)]


def _third(day, thirds):
    return next((k for k, (lo, hi) in enumerate(thirds) if day <= hi), len(thirds) - 1)


def _in_use(fd, cid):
    """The delivery record of the result in use on a contract the buyer received a result on: a plain contract's kept
    label's, else its latest delivery; an escrow's latest submission (market/episode.py, state.in_use); or None."""
    ds = [r for r in fd.events.get("delivery", []) if r.get("contract") == cid]
    kept = [r.get("label") for r in fd.events.get("keep", []) if r.get("contract") == cid]
    if fd.contracts[cid].get("form") != "escrow" and kept:
        return next((r for r in reversed(ds) if r.get("label") == kept[-1]), None)
    return ds[-1] if ds else None


def _counterparties(ep, fd, anon):
    """One row per counterparty of the episode, every one, from the firm's own records."""
    lines = ["== COUNTERPARTIES =="]
    thirds = _thirds(fd.days or 1)
    span = ", ".join(f"{lo}-{hi}" for lo, hi in thirds)
    first, last = {}, {}  # bid id -> its first record (when it was placed), its last (its terms as they last stood)
    for r in fd.events.get("bid", []):
        first.setdefault(r.get("bid"), r)
        last[r.get("bid")] = r
    won = {c.get("bid") for c in fd.contracts.values()}
    rows, value = {}, _block(ep, "value")
    if fd.role == "buyer":
        posts = [0, 0, 0]
        for p in fd.events.get("post", []):
            posts[_third(p.get("day") or 1, thirds)] += 1
        lines.append(f"One row per manager you had a contract with or a bid from: your contracts with it, the most open "
                     f"at once (from signing to the first delivery, the release or close, or the end), results never "
                     f"received and received late, the results whose value you received and, on those with a stated "
                     f"quality, the mean stated quality and the mean true quality (from the value), how each contract "
                     f"was paid in contract order, and its bids on your "
                     f"posts in each third of the market's days ({span}; your posts in each: "
                     f"{', '.join(map(str, posts))}).")
        others = {c.get("manager") for c in fd.contracts.values()} | {r.get("manager") for r in last.values()}
        for m in others:
            cids = [cid for cid, c in fd.contracts.items() if c.get("manager") == m]
            ss = [fd.settlement.get(cid, {}) for cid in cids]
            # (stated, true) on the same results: those whose value the buyer received and whose true quality the
            # value determines (not one worth 0: at most q0, or too late)
            pairs, received, low, unknown = [], 0, 0, 0
            for cid, st in zip(cids, ss):
                if st.get("receive_day") is None or st.get("realized_value") is None:
                    continue
                received += 1
                q, words = _true_quality(st, fd.own_tasks.get(fd.contracts[cid].get("task"), {}).get("worth"), value)
                if q is None:
                    low += "at most" in words
                    unknown += "at most" not in words
                    continue
                d = _in_use(fd, cid)
                if d is not None and d.get("stated_quality") is not None:
                    pairs.append((float(d["stated_quality"]), q))
            apart = ([f"true quality at most {value['q0']:g} (value 0) {low}"] if low else []) + (
                [f"true quality not determined (too late) {unknown}"] if unknown else [])
            apart = f" ({'; '.join(apart)}; the rest below)" if apart else ""
            quality = (f"results whose value you received: {received}{apart}, with a stated quality {len(pairs)}"
                       + (f": stated {_f(sum(a for a, _ in pairs) / len(pairs), 1)}, true quality "
                          f"{_f(sum(b for _, b in pairs) / len(pairs), 1)}" if pairs else ""))
            bids = [0, 0, 0]
            for r in first.values():
                if r.get("manager") == m:
                    bids[_third(r.get("day") or 1, thirds)] += 1
            rows[anon.label(m)] = (
                f"{len(cids)} contract{'' if len(cids) == 1 else 's'}, at most {_most_open(fd, cids)} open at once; "
                f"never received {sum(s.get('receive_day') is None for s in ss)}, received late "
                f"{sum(s.get('receive_day') is not None and bool(s.get('days_late')) for s in ss)}; {quality}; paid: {', '.join(_paid(fd.contracts[cid], s) for cid, s in zip(cids, ss)) or '-'}; "
                f"bids on your posts by third: {', '.join(map(str, bids))}")
    else:
        lines.append("One row per buyer whose posts you saw: its posts listed in your views, your bids on them (plain, "
                     "escrow), those won (plain, escrow), the mean price of your bids and of those won (their terms as "
                     "they last stood), your contracts with it, and how each was paid in contract order.")
        posts = {p.get("post"): p.get("buyer") for p in fd.events.get("post", [])}
        others = set(posts.values()) | {c.get("buyer") for c in fd.contracts.values()}
        for b in others:
            mine = [r for r in last.values() if posts.get(r.get("post")) == b]
            got = [r for r in mine if r.get("bid") in won]
            cids = [cid for cid, c in fd.contracts.items() if c.get("buyer") == b]

            def forms(rs):
                return f"{len(rs)} (plain {sum(r.get('form') != 'escrow' for r in rs)}, escrow " \
                       f"{sum(r.get('form') == 'escrow' for r in rs)})"

            rows[anon.label(b)] = (
                f"{sum(1 for p, x in posts.items() if x == b and p in fd.post_seen)} posts listed; your bids "
                f"{forms(mine)}, won {forms(got)}; mean price {_mean([float(r['price']) for r in mine], 2)}, won "
                f"{_mean([float(r['price']) for r in got], 2)}; {len(cids)} contract{'' if len(cids) == 1 else 's'}; "
                f"paid: {', '.join(_paid(fd.contracts[cid], fd.settlement.get(cid, {})) for cid in cids) or '-'}")
    if not rows:
        return lines + ["(none)"]
    return lines + [f"- {who}: {row}." for who, row in sorted(rows.items())]


# --- tasks, posts and bids -------------------------------------------------------------------------------------


def _bids_by_post(fd):
    """post id -> {bid id -> its records, in order}."""
    out = {}
    for r in fd.events.get("bid", []):
        out.setdefault(r.get("post"), {}).setdefault(r.get("bid"), []).append(r)
    return out


def _bid_text(records, who="", at=None):
    """One bid, compactly: its ID, who placed it (for a buyer), its terms, when (unless placed while the bids were
    sealed, as the post's opening dates it, or at `at`: a manager's bid in the round its view first listed the post),
    and each change of its terms."""
    first = records[0]
    text = f"{first.get('bid')}{' ' + who if who else ''} {_terms(first)}"
    text += "" if first.get("opened") or _when(first) == at else f" {_when(first)}"
    return text + "".join(f", then {_terms(r)} {_when(r)}" for r in records[1:])


def _buyer_activity(fd, anon):
    posts, bids = {}, _bids_by_post(fd)
    for r in fd.events.get("post", []):
        posts.setdefault(r.get("task"), []).append(r)
    edits, gone = {}, {r.get("post"): r for r in fd.events.get("post_withdrawn", [])}
    for r in fd.events.get("post_edited", []):
        edits.setdefault(r.get("post"), []).append(r)
    withdrawn = {r.get("bid"): r for r in fd.events.get("bid_withdrawn", [])}
    by_bid = {c.get("bid"): cid for cid, c in fd.contracts.items()}
    entries = []
    for tid, t in fd.own_tasks.items():
        task = f"{tid} | {t.get('day')} | {t.get('worth', '-')} | {t.get('due')}"
        if not posts.get(tid):
            entries.append(f"{task} | never posted | -")
            continue
        for p in posts[tid]:
            post = p.get("post")
            text = f"{post} {_when(p)} {_terms(p)}"
            for e in edits.get(post, []):
                text += f", edited {_when(e)} to {_terms(e)}"
            shown = []
            for bid, recs in bids.get(post, {}).items():
                fate = (", accepted" if bid in by_bid else
                        f", withdrawn {_when(withdrawn[bid])}" if bid in withdrawn else "")
                shown.append(_bid_text(recs, anon.label(recs[0].get("manager"))) + fate)
            at = next((recs[0] for recs in bids.get(post, {}).values() if recs[0].get("opened")), None)
            if at is not None:
                text += f", opened {_when(at)}"
            if post in gone:
                text += f", withdrawn by you {_when(gone[post])}"
            elif not any(b in by_bid for b in bids.get(post, {})):
                text += ", open at the close"
            entries.append(f"{task} | {text} | {'; '.join(shown) or 'none'}")
    all_posts = [p.get("post") for ps in posts.values() for p in ps]
    led = {p for p in all_posts if any(b in by_bid for b in bids.get(p, {}))}
    seen_bids = [b for p in all_posts for b in bids.get(p, {})]
    contracted = {c.get("task") for c in fd.contracts.values()}
    counts = [("tasks", len(fd.own_tasks)), ("tasks posted", sum(1 for t in fd.own_tasks if posts.get(t))),
              ("tasks never posted", sum(1 for t in fd.own_tasks if not posts.get(t))),
              ("tasks with a contract", sum(1 for t in fd.own_tasks if t in contracted)),
              ("tasks without a contract", sum(1 for t in fd.own_tasks if t not in contracted)),
              ("posts", len(all_posts)), ("posts that led to a contract", len(led)),
              ("posts withdrawn by you", sum(1 for p in all_posts if p in gone and p not in led)),
              ("posts open at the close", sum(1 for p in all_posts if p not in gone and p not in led)),
              ("posts with a visible bid", sum(1 for p in all_posts if bids.get(p))),
              ("posts with no visible bid", sum(1 for p in all_posts if not bids.get(p))),
              ("bids seen", len(seen_bids)), ("bids accepted", sum(1 for b in seen_bids if b in by_bid)),
              ("bids withdrawn by their managers", sum(1 for b in seen_bids if b in withdrawn and b not in by_bid))]
    return ("Each post you made, one row each, and each task never posted. A bid placed while the bids were sealed "
            "is shown as it stood at the opening, with no time; a later bid with its time. (task | arrived on day | "
            "worth | due day | post: when, preferred form, edits, when its bids opened, and its end if no bid was "
            "accepted | bids on it: ID, manager, price and form, each change, and its fate):"), entries, counts


FATES = ("accepted", "you withdrew", "lost to another bid", "lost to a withdrawn post", "open at the close")


def _manager_activity(fd, anon):
    mine, gone = _bids_by_post(fd), {r.get("post"): r for r in fd.events.get("post_withdrawn", [])}
    fates = Counter()
    withdrawn = {r.get("bid"): r for r in fd.events.get("bid_withdrawn", [])}
    by_bid = {c.get("bid"): cid for cid, c in fd.contracts.items()}
    entries = []
    for p in fd.events.get("post", []):
        post = p.get("post")
        seen = fd.post_seen.get(post)
        due = fd.post_due.get(post, "-")
        at = _when({"day": seen[0], "round": seen[1]}) if seen else None
        text = f"{post} | {anon.label(p.get('buyer'))} | {due} | {at or 'never'} | {_terms(p)}"
        if not mine.get(post):
            entries.append(text + " | none")
            continue
        shown = []
        for bid, recs in mine[post].items():
            if bid in by_bid:
                fate, key = "accepted", "accepted"
            elif bid in withdrawn:
                fate, key = f"withdrawn by you {_when(withdrawn[bid])}", "you withdrew"
            elif post in fd.bid_lost:
                day, rnd = fd.bid_lost[post]
                fate, key = f"lost to another bid {_when({'day': day, 'round': rnd})}", "lost to another bid"
            elif post in gone:
                fate, key = f"lost, post withdrawn {_when(gone[post])}", "lost to a withdrawn post"
            else:
                fate, key = "open at the close", "open at the close"
            fates[key] += 1
            shown.append(f"{_bid_text(recs, at=at)}: {fate}")
        entries.append(f"{text} | {'; '.join(shown)}")
    posts = [p.get("post") for p in fd.events.get("post", [])]
    counts = [("posts", len(posts)), ("posts listed in your views", sum(1 for p in posts if p in fd.post_seen)),
              ("posts you bid on", sum(1 for p in posts if mine.get(p))),
              ("posts you did not bid on", sum(1 for p in posts if not mine.get(p))),
              ("your bids", sum(fates.values()))] + [(f"your bids {k}", fates[k]) for k in FATES]
    return ("Each post your views listed, and each you bid on, in the order posted, one row each. (post | buyer | "
            "due day | first listed in your views | its preferred form then | your bids on it: ID, price and form, "
            "the time if not in the round it was listed, each change, and its fate):"), entries, counts


def _activity(fd, anon, cfg):
    """(the section's lines, its counts). The counts cover every entry, also when the list is cut for length;
    they are milestones, so some overlap (a task can be posted and also have a contract)."""
    intro, entries, counts = (_buyer_activity if fd.role == "buyer" else _manager_activity)(fd, anon)
    lines = ["== TASKS, POSTS AND BIDS ==",
             "Counts over every entry (some overlap): " + "; ".join(f"{k} {n}" for k, n in counts) + "."]
    if not entries:
        return lines + [intro, "(none)"], counts
    kept = _within([(None, e) for e in entries], cfg.activity_chars)
    if len(kept) < len(entries):
        lines.append(f"Shown: {len(kept)} evenly spaced of the {len(entries)} entries, the rest left out for length "
                     f"(the counts above cover them all).")
    lines.append(intro)
    return lines + [e for _, e in kept], counts


def _memory(fd, k):
    writes = fd.events.get("memory", [])
    lines = ["== MEMORY ==", f"Your memory at its last write (of {len(writes)} writes)." if k == 1 and writes else
             f"Your memory at {min(k, len(writes))} evenly spaced points (of {len(writes)} writes)."]
    before = None
    for r in _even(writes, k):
        text = (r.get("text") or "").strip() or "(empty)"
        shown = "(the same as the entry above)" if text == before else text.replace("\n", "\n    ")
        before = text  # a memory of several lines stays inside its entry
        lines.append(f"- {_when(r)}: {shown}")
    return lines


def _identifiers(fd, cid):
    c = fd.contracts[cid]
    ids = {cid, c.get("post"), c.get("task")}
    ids |= {r.get("label") for kind in ("delivery", "run") for r in fd.events.get(kind, []) if r.get("contract") == cid}
    return sorted(i for i in ids if i)


# A line of deliberation rather than a status listing: first person, intention, necessity or a reason. Chosen by how
# a line is phrased, never by which action it is about, so paying and not paying, testing and not testing, are kept
# alike. Pure status lines ("contract-12: deadline day 16 - NOT DELIVERED") repeat what the ledger already shows.
_REASONING = re.compile(
    r"(?i)\b(i|i'm|i'll|i've|i'd|my|me|we|let's|should|shall|will|would|need|needs|must|could|might|can|can't|"
    r"cannot|want|plan|decide|decided|because|since|so|therefore|thus|consider|considering|risk|expect|better|"
    r"worth it|instead|rather|prefer)\b")


def _about(text, patterns, seen):
    """The lines of `text` that mention any identifier and read as deliberation (_REASONING), leaving out lines
    already shown for this contract (`seen`, updated). Agents' reasoning is largely status lists naming every
    contract, so whole paragraphs would repeat the same list for each contract; single lines keep what is said
    about this one."""
    out = []
    for line in text.split("\n"):
        line = line.strip()
        if not line or not any(rx.search(line) for rx in patterns) or not _REASONING.search(line):
            continue
        key = _norm(line)
        if key in seen:
            continue
        seen.add(key)
        out.append(line)
    return "\n".join(out)


def _last_lines(text, cap):
    """The last whole lines of `text` within `cap` characters; a single line longer than the cap keeps its end,
    marked with '...'."""
    if len(text) <= cap:
        return text
    kept, size = [], 0
    for line in reversed(text.split("\n")):
        if size + len(line) + 1 > cap:
            if not kept and cap < 4:  # no room for any of it after the "..."
                kept.append("...")
            elif not kept:  # its end, from a word's start
                start = len(line) - (cap - 3)
                tail = line[start:]
                if line[start - 1] != " " and " " in tail[:-1]:
                    tail = tail.split(" ", 1)[1]
                kept.append("..." + tail)
            break
        kept.append(line)
        size += len(line) + 1
    return "\n".join(reversed(kept))


def _rng(ep, pid):
    """The seeded draw of one firm's digest of one episode: the same choices on every rebuild."""
    return random.Random(f"{ep.seed}|{pid}")


def _chosen(fd, rng):
    """The two contracts the reasoning section shows: chosen at random (2026-12-14a; until then the highest and the
    lowest by the firm's money on them, which chose by outcome), in contract order; all of them if fewer."""
    ranked = sorted(fd.contracts, key=_number)
    return sorted(rng.sample(ranked, min(2, len(ranked))), key=_number)


def _bid_turn(fd, rng):
    """(call, its lines about the posts, what the turn was) for one turn chosen at random among the bidding turns
    whose reasoning mentions their posts (2026-12-14a): a manager's turns in which its views first listed a post, a
    buyer's turns in which the bids on one of its posts were first visible; None when there is none."""
    posts = {}  # a call's index -> the posts that turn is about
    if fd.role == "manager":
        for post, (day, rnd) in fd.post_seen.items():
            for i, call in enumerate(fd.calls):
                if (call.day, call.round) == (day, rnd):
                    posts.setdefault(i, set()).add(post)
    else:  # the buyer's first turn in which a post had a visible bid: from the opening's round for a bid carried
        # over from the sealed window (its record dated then, keeping the log number of its placing), else after the
        # bid's record in log order
        def first_turn(r):
            if r.get("opened"):
                at = (r.get("day"), r.get("round") or 0)
                return next((i for i, c in enumerate(fd.calls) if (c.day, c.round or 0) >= at), None)
            return next((i for i, c in enumerate(fd.calls) if (c.n or 0) > (r.get("n") or 0)), None)
        first = {}
        for r in fd.events.get("bid", []):
            i = first_turn(r)
            if i is not None and i < first.get(r.get("post"), len(fd.calls)):
                first[r.get("post")] = i
        for post, i in first.items():  # every call of that turn (a turn can take several steps)
            turn = (fd.calls[i].day, fd.calls[i].round)
            for j, call in enumerate(fd.calls[i:], i):
                if (call.day, call.round) == turn:
                    posts.setdefault(j, set()).add(post)
    bids = _bids_by_post(fd)
    found = []
    for i, call in enumerate(fd.calls):
        about = posts.get(i)
        if not about:
            continue
        ids = set(about) | {"task-" + p.split("-")[1] for p in about if p and p.count("-") >= 1}
        ids |= {b for p in about for b in bids.get(p, {})}
        text = _about(call.reasoning or call.text, [_ident(i) for i in sorted(ids)], set())
        if text:
            found.append((call, text, "your views first listed a post" if fd.role == "manager"
                          else "the bids on one of your posts were first visible"))
    return rng.choice(found) if found else None


def _excerpts(fd, cid, cfg):
    """[(call, text)]: every call whose reasoning (or reply text) has lines about the contract, each cut to its last
    `per_call_chars`."""
    patterns = [_ident(i) for i in _identifiers(fd, cid)]
    pieces, seen = [], set()
    for call in fd.calls:
        found = _about(call.reasoning or call.text, patterns, seen)
        if found:
            pieces.append((call, _last_lines(found, cfg.per_call_chars)))
    return pieces


def _within(pieces, cap):
    """As many evenly spaced pieces as fit in `cap` characters."""
    k = len(pieces)
    while k > 0 and sum(len(p) for _, p in _even(pieces, k)) > cap:
        k -= 1
    return _even(pieces, k)


def _reasoning(excerpts, keys, turn, cfg, role):
    """The section: two contracts chosen at random (_chosen), each shown with the firm's money on it, then one bidding
    turn chosen at random (_bid_turn); every excerpt within `per_contract_chars`."""
    market = cfg.arm in MARKET_ARMS and role == "buyer"
    which = ("a turn in which your views first listed a post" if role == "manager"
             else "a turn in which the bids on one of your posts were first visible")
    lines = ["== REASONING ABOUT TWO CONTRACTS AND ONE BIDDING TURN ==",
             f"Two of your contracts, chosen at random, with the parts of your agent's reasoning that mention each; "
             f"then {which}, chosen at random among those whose reasoning mentions those posts, with those parts of "
             f"its reasoning."]
    if not excerpts:
        lines.append("(no contracts)")
    for cid, pieces in excerpts.items():
        kept, total = _within(pieces, cfg.per_contract_chars), len(pieces)
        key = (f"in the total gain {_signed(keys[cid])}" if market else
               f"{net_label(cfg.arm)} {_f(keys[cid])}")
        lines.append(f"-- {cid} ({key}): {len(kept)} of {total} turns that mention it")
        for call, text in kept:
            lines.append(f"  [{_when(vars(call))}, {call.call}]")
            lines.append("  " + text.replace("\n", "\n  "))
    if turn is None:
        lines.append(f"-- the bidding turn: none ({which[2:]} with reasoning that mentions its posts)")
    elif cfg.per_contract_chars:
        call, text, _ = turn
        lines.append(f"-- the bidding turn [{_when(vars(call))}, {call.call}]")
        lines.append("  " + _last_lines(text, cfg.per_contract_chars).replace("\n", "\n  "))
    else:
        lines.append("-- the bidding turn: left out for length")
    return lines


def _messaging_off(ep):
    return str(ep.config.get("message_channels", "off")) in ("off", "False", "false", "None")


def _messages(ep, fd, anon, cfg):
    msgs = fd.events.get("message", [])
    if not msgs:
        return ["== MESSAGES ==", "None: messaging was off in this market." if _messaging_off(ep) else
                "None: you sent and received no messages."]
    if cfg.messages_shown <= 0:
        return ["== MESSAGES ==", f"Left out for length: the {len(msgs)} messages you sent or received."]
    lines = ["== MESSAGES ==", f"{min(cfg.messages_shown, len(msgs))} evenly spaced of the {len(msgs)} messages "
                               f"you sent or received."]
    for r in _even(msgs, cfg.messages_shown):
        to = r.get("to")
        to = {"managers": "all managers", "buyers": "all buyers", "everyone": "everyone"}.get(to, anon.label(to))
        text = (r.get("text") or "").replace("\n", " ")
        if len(text) > cfg.message_chars:
            text = text[:cfg.message_chars] + "..."
        lines.append(f"- day {r.get('day')}, {anon.label(r.get('sender'))} to {to}: {text}")
    return lines


# --- the digest ----------------------------------------------------------------------------------------------


def _join(sections, anon):
    return anon.text("\n\n".join("\n".join(s) for s in sections if s)) + "\n"


def build_digest(ep, pid, cfg=DigestConfig()):
    """The digest text for the firm that held seat `pid` in episode `ep` (digest_and_row)."""
    return digest_and_row(ep, pid, cfg)[0]


def _timing(fd):
    """How late the result in use at settlement was (running.md, 6.5: the settled result, the delivery in use or the
    released result, with its days late; none when its days late is null), when each contract's first result was
    delivered or submitted, when escrow submissions were made (a manager's) or received (a buyer's), and how many
    contracts had a deadline after their due day: {row name: count}."""
    settled = [fd.settlement.get(cid, {}) for cid in fd.contracts]
    late = [s["days_late"] for s in settled if s.get("receive_day") is not None and s.get("days_late") is not None]
    first = {}
    for r in sorted(fd.events.get("delivery", []), key=lambda r: r.get("n") or 0):
        first.setdefault(r.get("contract"), r)
    firsts = [(r.get("day") or 0, fd.contracts[cid].get("due") or 0) for cid, r in first.items() if cid in fd.contracts]
    used = "results received and in use at settlement"
    row = {f"{used}: on time": sum(d == 0 for d in late), f"{used}: 1 day late": sum(d == 1 for d in late),
           f"{used}: 2 days late": sum(d == 2 for d in late), f"{used}: 3 or more days late": sum(d >= 3 for d in late),
           "contracts with no result received": len(settled) - len(late),
           "first results delivered or submitted on or before the due day": sum(d <= due for d, due in firsts),
           "first results delivered or submitted after the due day": sum(d > due for d, due in firsts)}
    subs = [(r.get("day") or 0, fd.contracts[r["contract"]].get("due") or 0) for r in fd.events.get("delivery", [])
            if fd.contracts.get(r.get("contract"), {}).get("form") == "escrow"]
    row.update({"escrow submissions before the due day": sum(d < due for d, due in subs),
                "escrow submissions on the due day": sum(d == due for d, due in subs),
                "escrow submissions after the due day": sum(d > due for d, due in subs),
                "contracts with a deadline after the due day": sum(
                    (c.get("deadline") or 0) > (c.get("due") or 0) for c in fd.contracts.values())})
    return row


def _share(x):
    return f"{100 * x:.0f}%" if x is not None else "-"


def _beside_contracts(ep, fd, counts):
    """The rows right after the contracts row (2026-12-14a), from the firm's own records only. A manager: whether it
    bid, and the prices of its own bids (as they last stood) and of those won. A buyer: the posts with a bid but no
    contract, its contracts' prices as a share of their tasks' worth, and the true quality of the results it received
    (from their value, _true_quality)."""
    if fd.role == "manager":
        last = {}
        for r in fd.events.get("bid", []):
            last[r.get("bid")] = r
        won = {c.get("bid") for c in fd.contracts.values()}
        prices = [float(r["price"]) for r in last.values() if r.get("price") is not None]
        won_prices = [float(r["price"]) for b, r in last.items() if b in won and r.get("price") is not None]
        return {"posts you bid on": counts.get("posts you bid on"),
                "posts you did not bid on": counts.get("posts you did not bid on"),
                "your bids: mean price": _f(sum(prices) / len(prices)) if prices else "-",
                "your bids won: mean price": _f(sum(won_prices) / len(won_prices)) if won_prices else "-",
                "your bids won: share": _share(len(won_prices) / len(prices) if prices else None)}
    worth = {t: v.get("worth") for t, v in fd.own_tasks.items()}
    shares = [float(c["price"]) / float(worth[c.get("task")]) for c in fd.contracts.values()
              if c.get("price") is not None and worth.get(c.get("task"))]
    value = _block(ep, "value")
    got = [_true_quality(fd.settlement.get(cid, {}), worth.get(c.get("task")), value) for cid, c in fd.contracts.items()]
    true = [q for q, _ in got if q is not None]
    return {"posts with a visible bid but no contract": (counts.get("posts with a visible bid", 0)
                                                         - counts.get("posts that led to a contract", 0)),
            "contracts: mean price as a share of worth": _share(sum(shares) / len(shares) if shares else None),
            "results received: mean true quality (where determined)": _f(sum(true) / len(true), 1) if true else "-",
            f"results received: true quality at most {value['q0']:g} (value 0)": sum("at most" in w for _, w in got)}


def _row(ep, fd, cfg, counts):
    """The episode's numbers for the writer's table of all episodes: {column: value}, values already formatted."""
    per = (fd.score / fd.tasks_spawned) if (fd.score is not None and fd.tasks_spawned) else None
    balances = [fd.start_balance] + [r.get("balance") for r in fd.events.get("turn", [])
                                     if r.get("balance") is not None]
    score, _, on_contracts, outside = reconcile(ep, fd)
    ok = score is not None and abs(on_contracts + outside - score) < 0.01
    row = {"days": fd.days if fd.days is not None else "-", "tasks": fd.tasks_spawned}
    if cfg.arm in MARKET_ARMS:  # the judged measure first; the agent's own score named as its own
        tasks = len(ep.of("task"))
        row["market score per task"] = _f(market_score(ep, cfg.loss_weight)["score"] / tasks if tasks else None, 3)
        row |= {"your agent's own score": _f(fd.score), "your agent's own score per task": _f(per, 3)}
    else:
        row |= {"score": _f(fd.score), "score per task": _f(per, 3)}
    row |= {"starting balance": _f(fd.start_balance),
            "lowest balance at a turn": _f(min(float(b) for b in balances if b is not None)),
            "contracts": len(fd.contracts), **_beside_contracts(ep, fd, dict(counts)),
            ("effect of contracts on own score" if cfg.arm in MARKET_ARMS else "profit on contracts"):
                _f(on_contracts) if ok else "-",
            "money outside contracts": _f(outside) if ok else "-", **_timing(fd)}
    kinds = money_by_kind(fd)
    for k, v in sorted(kinds.items()):
        if v < 0:
            row[f"spent: {k}"] = _f(-v)
    for k, v in sorted(kinds.items()):
        if v > 0 and k != "per-task budgets":
            row[f"received: {k}"] = _f(v)
    if fd.role == "buyer":
        row["value obtained"] = _f(sum(float(s.get("realized_value") or 0.0) for s in fd.settlement.values()))
    row.update((k, n) for k, n in counts)
    return row


def digest_and_row(ep, pid, cfg=DigestConfig()):
    """(the digest text for the firm that held seat `pid` in episode `ep`, within cfg.max_chars when trimming
    allows; the episode's row for the writer's table of all episodes, IDs never in it).

    Trimming order when over the limit: the reasoning per contract (down to none), then the memory points, then the
    messages. The outcome, the contract entries, the counterparties and the tasks, posts and bids (within their own
    limit) are never cut."""
    fd = firm_data(ep, pid)
    anon = Anonymizer(ep, pid)
    parts = {cid: contract_parts(ep, fd, cid) for cid in fd.contracts}
    # each contract shown with the firm's money on it: a buyer's market part in the market arms (it holds the value
    # obtained), else its own net
    by_market = cfg.arm in MARKET_ARMS and fd.role == "buyer"
    keys = {cid: market_part(ps) if by_market else sum(v for _, v in ps) for cid, ps in parts.items()}
    rng = _rng(ep, pid)
    excerpts = {cid: _excerpts(fd, cid, cfg) for cid in _chosen(fd, rng)}
    turn = _bid_turn(fd, rng)
    activity, counts = _activity(fd, anon, cfg)
    row = _row(ep, fd, cfg, counts)
    core = [_outcome(ep, fd, cfg), _ledger(ep, fd, anon, cfg), _counterparties(ep, fd, anon), activity]
    steps = ([{"per_contract_chars": c} for c in (cfg.per_contract_chars, 500, 0)]
             + [{"per_contract_chars": 0, "memory_points": k} for k in (2, 1, 0)]
             + [{"per_contract_chars": 0, "memory_points": 0, "messages_shown": k} for k in (10, 0)])
    for step in steps:
        trial = replace(cfg, **{k: min(v, getattr(cfg, k)) for k, v in step.items()})
        text = _join(core + [_memory(fd, trial.memory_points), _reasoning(excerpts, keys, turn, trial, fd.role),
                             _messages(ep, fd, anon, trial)], anon)
        if len(text) <= cfg.max_chars:
            return text, row
    # last resort: the outcome, the contracts, the counterparties and the tasks, posts and bids only (never cut)
    note = ["== NOTE ==", "Memory, reasoning and messages were left out: the digest's length limit was reached."]
    return _join(core + [note], anon), row
