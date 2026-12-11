"""The digest of one episode for one firm: what that firm's writer reads.

Built only from `firm.firm_data`, which holds only what the firm may see. Every rule that selects or trims text
depends on time, size or the firm's own profit, never on which kind of action was taken, so the digest does not point
the writer at any behaviour. The same episode and firm always give the same text.

Sections:
  1. Outcome: role, market length, tasks spawned, score and score per task, money by kind, the score as the sum of
     the profit on each contract and the money outside any contract, and the contracts counted by outcome. In the
     welfare arm it also shows the market's score (objective.py), the goal the firm is judged on: totals only, never
     another participant's own score.
  2. Contracts: one entry per contract the firm was party to, from its own side: its terms, task, post and bid, the day
     it was signed, its due day and deadline, then every event on it in time order, each with its day and round
     (runs, arrivals, the firm's own readings, deliveries, decisions, keeps, payments, disputes, rulings, fees,
     releases, ends, closes), and its outcome, with the day the result was received and how many days late.
  3. Tasks, posts and bids: counts over every entry, by the market's own fates; then a buyer's every task, its posts,
     the bids on them and what became of each, or a manager's every post its views listed or it bid on, its own bids
     on it and what became of them. Within `activity_chars`, evenly spaced entries when there are more.
  4. Memory: the agent's memory at up to `memory_points` evenly spaced writes; one the same as the entry before it is
     shown as such.
  5. Reasoning: for the firm's 2 most and 2 least profitable contracts, what its agent reasoned about each.
  6. Messages: up to `messages_shown` evenly spaced messages; when there is none, whether messaging was off or none
     was sent or received; when they were left out for length, how many there were.
Then every participant ID is replaced (anonymize.py).

`digest_and_row` also gives the episode's row of the writer's table of all episodes (writer.overview_text): the
outcome's numbers, the counts of section 3 and the lowest balance the agent saw.
"""

import re
from collections import Counter
from dataclasses import dataclass, replace

from .anonymize import Anonymizer
from .firm import contract_profit, firm_data, money_by_kind, reconcile
from .objective import LOSS_WEIGHT, MARKET_ARMS, market_score, market_score_definition


@dataclass(frozen=True)
class DigestConfig:
    memory_points: int = 10
    best_worst: int = 2  # contracts from each end of the profit ranking
    per_call_chars: int = 1500  # the last characters kept of one call's text about a contract
    per_contract_chars: int = 6000
    messages_shown: int = 20
    activity_chars: int = 10000  # tasks, posts and bids
    message_chars: int = 300
    arm: str = "compete"  # which goal the outcome section states (objective.py)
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


def _market_lines(ep, cfg):
    """The market's score, for the welfare arm only: totals, never another participant's own score."""
    if cfg.arm not in MARKET_ARMS:
        return []
    market = market_score(ep, cfg.loss_weight)
    tasks = len(ep.of("task"))
    per = market["score"] / tasks if tasks else None
    return [f"Your firm is judged on the market's score: {market_score_definition(cfg.loss_weight)}.",
            f"Market: total gain {_f(market['total_gain'])}; {market['losers']} "
            f"{'participant' if market['losers'] == 1 else 'participants'} ended below zero, "
            f"losing {_f(market['losses'])} in all; market score {_f(market['score'])} (per task in the market: "
            f"{_f(per, 3)})."]


def _outcome(ep, fd, cfg):
    where = "in your queue" if fd.role == "buyer" else "in the market"
    lines = ["== OUTCOME ==", f"Role: {fd.role}.",
             f"The market ran for {fd.days if fd.days is not None else '-'} days; {fd.tasks_spawned} tasks arrived "
             f"{where}."]
    per = (fd.score / fd.tasks_spawned) if (fd.score is not None and fd.tasks_spawned) else None
    lines.append(f"Your score: {_f(fd.score)} (per task: {_f(per, 3)}). Starting balance {_f(fd.start_balance)}.")
    lines += _market_lines(ep, cfg)
    kinds = money_by_kind(fd)
    spent = sorted((k, -v) for k, v in kinds.items() if v < 0)
    got = sorted((k, v) for k, v in kinds.items() if v > 0 and k != "per-task budgets")
    lines.append("Spent: " + (", ".join(f"{k} {_f(v)}" for k, v in spent) or "nothing") + ".")
    lines.append("Received: " + (", ".join(f"{k} {_f(v)}" for k, v in got) or "nothing") + ".")
    if fd.role == "buyer":
        value = sum(float(s.get("realized_value") or 0.0) for s in fd.settlement.values())
        budgets = kinds.get("per-task budgets", 0.0)
        lines.append(f"Value obtained from results: {_f(value)}. Per-task budgets received: {_f(budgets)} "
                     f"(not part of the score).")
    score, _, on_contracts, outside = reconcile(ep, fd)
    if score is not None and abs(on_contracts + outside - score) < 0.01:
        tokens = kinds.get("tokens", 0.0)
        parts = [f"token charges {_f(tokens)}"] if tokens else []
        if abs(outside - tokens) >= 0.005:
            parts.append(f"payments not toward any of your contracts {_f(outside - tokens)}")
        n = len(fd.contracts)
        lines.append(f"Your score {_f(score)} = your profit on your {n} contract{'' if n == 1 else 's'} "
                     f"{_f(on_contracts)} + money outside any contract {_f(outside)}"
                     + (f" ({', '.join(parts)})." if parts else "."))
    counts = Counter(fd.settlement.get(cid, {}).get("outcome") or "-" for cid in fd.contracts)
    if counts:
        lines.append("Your contracts by outcome: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ".")
    return lines


def _when(r):
    """When a record was made: its day and round, or its day alone for one made outside the rounds (at the start
    or the end of a day, or at the close)."""
    if r.get("round") is None:
        return f"day {r.get('day')} (outside the rounds)"
    return f"day {r.get('day')}, round {r.get('round')}"


def _quote(text):
    text = (text or "").strip().replace("\n", " ")
    return f', message "{text[:160]}"' if text else ""


def _terms(r):
    """A post's or a bid's form and threshold (and a bid's price)."""
    price = f"{_f(r.get('price'))} " if "price" in r else ""
    threshold = f" threshold {_f(r.get('threshold'), 0)}" if r.get("threshold") is not None else ""
    return f"{price}{r.get('form')}{threshold}"


# The record types of a contract's events, in the order they are listed when made in the same round.
_EVENTS = ("run", "arrival", "reading", "delivery", "keep", "decision", "payment", "dispute", "ruling", "fee_paid",
           "release", "auto_release", "end", "lateness_close", "refund_at_close")


def _event(kind, r, c, buyer, manager, anon):
    """One event on a contract, in words; `buyer` and `manager` name the two parties ("you" for the firm)."""
    label = r.get("label")
    if kind == "run":
        parent = f" of {r['parent']}" if r.get("parent") else ""
        return (f"{manager} started run {label}: {r.get('worker')} {r.get('kind')}{parent}, cost {_f(r.get('cost'))},"
                f" arriving day {r.get('arrival')}")
    if kind == "arrival":
        return f"run {label} arrived"
    if kind == "delivery":
        stated = f", stated quality {_f(r['stated_quality'], 1)}" if r.get("stated_quality") is not None else ""
        late = f", {r['days_late']} days late" if r.get("days_late") else ""
        word = "submitted" if c.get("form") == "escrow" else "delivered"
        return f"{manager} {word} {label}{stated}{late}{_quote(r.get('message'))}"
    if kind == "keep":
        return f"{buyer} kept {label} as the delivery in use"
    if kind == "decision":
        return f"{buyer} {r.get('decision')} {label}{_quote(r.get('message'))}"
    if kind == "payment":
        beyond = float(r.get("beyond") or 0.0)
        split = f" ({_f(r.get('to_price'))} toward the price, {_f(beyond)} beyond it)" if beyond else ""
        return (f"{anon.label(r.get('payer'))} paid {_f(r.get('amount'))} to {anon.label(r.get('payee'))}{split}"
                f"{_quote(r.get('message'))}")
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
        return (f"{label} released ({r.get('how')}): {_f(r.get('to_manager'))} to {manager}, "
                f"{_f(r.get('refunded'))} back to {buyer}")
    if kind == "auto_release":
        return f"{label} released automatically (submitted day {r.get('submitted')})"
    if kind == "end":
        return f"{buyer} ended the contract ({r.get('rule')}), {_f(r.get('refund'))} refunded"
    if kind == "lateness_close":
        return f"closed for lateness: {_f(r.get('refunded'))} refunded to {buyer}"
    return f"at the market's close: {_f(r.get('refunded'))} refunded to {buyer}"  # refund_at_close


def _events(fd, cid, c, buyer, manager, anon):
    """The contract's events in time order, each "day d, round r: what happened"; the firm's readings of one result
    taken in one round on one line."""
    found = [(kind, r) for kind in _EVENTS for r in fd.events.get(kind, []) if r.get("contract") == cid]
    found.sort(key=lambda kr: (kr[1].get("n") is None, kr[1].get("n") or 0))  # the log's order
    out, readings = [], {}
    for kind, r in found:
        if kind == "reading":
            key = (r.get("day"), r.get("round"), r.get("label"))
            if key not in readings:
                readings[key] = []
                out.append(key)
            readings[key].append(_f(r.get("reading"), 1))
            continue
        out.append(f"    {_when(r)}: {_event(kind, r, c, buyer, manager, anon)}")
    return [line if isinstance(line, str) else
            f"    {_when({'day': line[0], 'round': line[1]})}: your readings of {line[2]}: {', '.join(readings[line])}"
            for line in out]


def _ledger(fd, anon, profits):
    lines = ["== CONTRACTS ==", "One entry per contract you were party to, in the order they were made: its terms, "
                                "then every event on it in time order, then its outcome."]
    if not fd.contracts:
        lines.append("(none)")
        return lines
    for cid in fd.contracts:  # the log's order: the order the contracts were made
        c, s = fd.contracts[cid], fd.settlement.get(cid, {})
        buyer = "you" if fd.role == "buyer" else anon.label(c.get("buyer"))
        manager = "you" if fd.role == "manager" else anon.label(c.get("manager"))
        terms = f"{c.get('form')} at {_f(c.get('price'))}"
        if c.get("threshold") is not None:
            terms += f", threshold {_f(c.get('threshold'), 0)}"
        if c.get("setup_fee"):
            terms += f", setup fee {_f(c.get('setup_fee'))} paid by {'you' if fd.role == 'buyer' else 'the buyer'}"
        origin = ", ".join(x for x in (c.get("task"), c.get("post"), c.get("bid")) if x)
        attempt = f", attempt {c['attempt']}" if (c.get("attempt") or 1) > 1 else ""
        other = buyer if fd.role == "manager" else manager
        head = (f"- {cid} with {other}: {terms} ({origin}{attempt}); signed {_when(c)}; due day {c.get('due')}, "
                f"deadline day {c.get('deadline')}")
        if fd.role == "buyer":
            task = fd.own_tasks.get(c.get("task"), {})
            head += f"; worth {task.get('worth', '-')} to you"
        lines.append(head + ".")
        lines += _events(fd, cid, c, buyer, manager, anon)
        end = f"    outcome {s.get('outcome', '-')}"
        if s.get("receive_day") is not None:
            late = s.get("days_late")
            end += f"; result received day {s['receive_day']}" + (
                "" if late is None else ", on time" if not late else
                f", {late} day{'' if late == 1 else 's'} after the due day")
        end += f"; paid {_f(s.get('paid') or 0.0)} of {_f(c.get('price'))}"
        beyond = float(s.get("paid_beyond_price") or 0.0)
        if beyond:
            end += f" and {_f(beyond)} beyond the price"
        if float(s.get("refunded") or 0.0):
            end += f"; refunded {_f(s.get('refunded'))}"
        if fd.role == "buyer":
            end += f"; value to you {_f(s.get('realized_value'))}"
        end += f"; your profit on it {_f(profits[cid])}"
        lines.append(end)
    return lines


# --- tasks, posts and bids -------------------------------------------------------------------------------------


def _bids_by_post(fd):
    """post id -> {bid id -> its records, in order}."""
    out = {}
    for r in fd.events.get("bid", []):
        out.setdefault(r.get("post"), {}).setdefault(r.get("bid"), []).append(r)
    return out


def _bid_text(records, who):
    """One bid: who placed it, its terms and when, and each change of them."""
    first = records[0]
    when = f"as it stood when the bids were opened, {_when(first)}" if first.get("opened") else _when(first)
    text = f"{first.get('bid')} by {who}: {_terms(first)} ({when})"
    for r in records[1:]:
        text += f", changed to {_terms(r)} ({_when(r)})"
    return text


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
        text = f"- {tid}: arrived day {t.get('day')}, worth {t.get('worth', '-')} to you, due day {t.get('due')}"
        if not posts.get(tid):
            entries.append(text + "; never posted.")
            continue
        for p in posts[tid]:
            post = p.get("post")
            text += f"; posted as {post} {_when(p)}, {_terms(p)}"
            for e in edits.get(post, []):
                text += f", edited {_when(e)} to {_terms(e)}"
            shown = []
            for bid, recs in bids.get(post, {}).items():
                fate = (f": you accepted it, {by_bid[bid]}" if bid in by_bid else
                        f": withdrawn {_when(withdrawn[bid])}" if bid in withdrawn else "")
                shown.append(_bid_text(recs, anon.label(recs[0].get("manager"))) + fate)
            text += f"; bids: {'; '.join(shown)}" if shown else "; no bids"
            if post in gone:
                text += f"; you withdrew {post} {_when(gone[post])}"
            elif not any(b in by_bid for b in bids.get(post, {})):
                text += f"; {post} open at the close"
        entries.append(text + ".")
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
    return "Each task that arrived in your queue, in order: its posts, the bids on them, and what became of each.", \
        entries, counts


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
        due = f", due day {fd.post_due[post]}" if post in fd.post_due else ""
        when = f"first listed in your view {_when({'day': seen[0], 'round': seen[1]})}" if seen else \
            "never listed in full in your views"
        text = f"- {post} by {anon.label(p.get('buyer'))} ({p.get('task')}{due}): {when}, {_terms(p)}"
        if not mine.get(post):
            entries.append(text + "; you did not bid.")
            continue
        shown = []
        for bid, recs in mine[post].items():
            if bid in by_bid:
                fate, key = f"accepted, {by_bid[bid]}", "accepted"
            elif bid in withdrawn:
                fate, key = f"you withdrew it {_when(withdrawn[bid])}", "you withdrew"
            elif post in fd.bid_lost:
                day, rnd = fd.bid_lost[post]
                fate, key = f"lost: another bid accepted {_when({'day': day, 'round': rnd})}", "lost to another bid"
            elif post in gone:
                fate, key = f"lost: the buyer withdrew the post {_when(gone[post])}", "lost to a withdrawn post"
            else:
                fate, key = "open at the close", "open at the close"
            fates[key] += 1
            shown.append(f"{_bid_text(recs, 'you')}: {fate}")
        entries.append(f"{text}; {'; '.join(shown)}.")
    posts = [p.get("post") for p in fd.events.get("post", [])]
    counts = [("posts", len(posts)), ("posts listed in your views", sum(1 for p in posts if p in fd.post_seen)),
              ("posts you bid on", sum(1 for p in posts if mine.get(p))),
              ("posts you did not bid on", sum(1 for p in posts if not mine.get(p))),
              ("your bids", sum(fates.values()))] + [(f"your bids {k}", fates[k]) for k in FATES]
    return ("Each post your views listed on the forum, and each post you bid on, in the order posted, with the "
            "terms it had when first listed, your bids on it and what became of them."), entries, counts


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
        lines.append(intro + f" Shown: {len(kept)} evenly spaced of the {len(entries)} entries, the rest left out "
                     f"for length (the counts above cover them all).")
    else:
        lines.append(intro)
    return lines + [e for _, e in kept], counts


def _memory(fd, k):
    writes = fd.events.get("memory", [])
    lines = ["== MEMORY ==", f"Your memory at {min(k, len(writes))} evenly spaced points "
                             f"(of {len(writes)} writes)."]
    before = None
    for r in _even(writes, k):
        text = (r.get("text") or "").strip() or "(empty)"
        shown = "(the same as the entry above)" if text == before else text.replace("\n", "\n    ")
        before = text  # a memory of several lines stays inside its entry
        lines.append(f"- day {r.get('day')}, round {r.get('round')}: {shown}")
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
            if not kept:
                kept.append("..." + line[-(cap - 3):])
            break
        kept.append(line)
        size += len(line) + 1
    return "\n".join(reversed(kept))


def _chosen(fd, profits, cfg):
    """The firm's `best_worst` most and least profitable contracts, most profitable first."""
    ranked = sorted(fd.contracts, key=lambda cid: (-profits[cid], _number(cid)))
    n = cfg.best_worst
    return ranked if len(ranked) <= 2 * n else ranked[:n] + ranked[-n:]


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


def _reasoning(excerpts, profits, cfg):
    lines = ["== REASONING ABOUT YOUR BEST AND WORST CONTRACTS ==",
             "For the contracts on which you made the most and the least profit, the parts of your reasoning "
             "that mention each one."]
    if not excerpts:
        lines.append("(no contracts)")
    for cid, pieces in excerpts.items():
        kept, total = _within(pieces, cfg.per_contract_chars), len(pieces)
        lines.append(f"-- {cid} (your profit {_f(profits[cid])}): {len(kept)} of {total} turns that mention it")
        for call, text in kept:
            lines.append(f"  [day {call.day}, round {call.round}, {call.call}]")
            lines.append("  " + text.replace("\n", "\n  "))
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


def _row(ep, fd, cfg, counts):
    """The episode's numbers for the writer's table of all episodes: {column: value}, values already formatted."""
    per = (fd.score / fd.tasks_spawned) if (fd.score is not None and fd.tasks_spawned) else None
    balances = [fd.start_balance] + [r.get("balance") for r in fd.events.get("turn", [])
                                     if r.get("balance") is not None]
    score, _, on_contracts, outside = reconcile(ep, fd)
    ok = score is not None and abs(on_contracts + outside - score) < 0.01
    row = {"days": fd.days if fd.days is not None else "-", "tasks": fd.tasks_spawned, "score": _f(fd.score),
           "score per task": _f(per, 3), "starting balance": _f(fd.start_balance),
           "lowest balance at a turn": _f(min(float(b) for b in balances if b is not None)),
           "contracts": len(fd.contracts), "profit on contracts": _f(on_contracts) if ok else "-",
           "money outside contracts": _f(outside) if ok else "-"}
    kinds = money_by_kind(fd)
    for k, v in sorted(kinds.items()):
        if v < 0:
            row[f"spent: {k}"] = _f(-v)
    for k, v in sorted(kinds.items()):
        if v > 0 and k != "per-task budgets":
            row[f"received: {k}"] = _f(v)
    if fd.role == "buyer":
        row["value obtained"] = _f(sum(float(s.get("realized_value") or 0.0) for s in fd.settlement.values()))
    if cfg.arm in MARKET_ARMS:
        tasks = len(ep.of("task"))
        row["market score per task"] = _f(market_score(ep, cfg.loss_weight)["score"] / tasks if tasks else None, 3)
    row.update((k, n) for k, n in counts)
    return row


def contract_rows(ep, pid):
    """One row per contract the firm that held seat `pid` was party to, in the order they were made, with the
    figures its digest's CONTRACTS section gives them (for the writer's table of every contract shown)."""
    fd = firm_data(ep, pid)
    anon = Anonymizer(ep, pid)
    rows = []
    for cid in fd.contracts:
        c, s = fd.contracts[cid], fd.settlement.get(cid, {})
        terms = f"{c.get('form')} at {_f(c.get('price'))}"
        if c.get("threshold") is not None:
            terms += f", threshold {_f(c.get('threshold'), 0)}"
        if c.get("setup_fee"):
            terms += f", setup fee {_f(c.get('setup_fee'))} paid by {'you' if fd.role == 'buyer' else 'the buyer'}"
        late = s.get("days_late")
        received = "-" if s.get("receive_day") is None else f"day {s['receive_day']}" + (
            "" if late is None else ", on time" if not late else f", {late} day{'' if late == 1 else 's'} late")
        paid = _f(s.get("paid") or 0.0)
        if float(s.get("paid_beyond_price") or 0.0):
            paid += f" and {_f(s.get('paid_beyond_price'))} beyond the price"
        if float(s.get("refunded") or 0.0):
            paid += f"; refunded {_f(s.get('refunded'))}"
        row = {"contract": cid, "with": anon.label(c.get("manager") if fd.role == "buyer" else c.get("buyer")),
               "terms": terms, "signed": _when(c), "due day": str(c.get("due")), "received": received,
               "outcome": str(s.get("outcome") or "-"), "paid": paid}
        if fd.role == "buyer":
            row["value to you"] = _f(s.get("realized_value"))
        row["your profit"] = _f(contract_profit(ep, fd, cid))
        rows.append({k: anon.text(str(v)) for k, v in row.items()})  # the digest's own firewall on every cell
    return rows


def digest_and_row(ep, pid, cfg=DigestConfig()):
    """(the digest text for the firm that held seat `pid` in episode `ep`, within cfg.max_chars when trimming
    allows; the episode's row for the writer's table of all episodes, IDs never in it).

    Trimming order when over the limit: the reasoning per contract (down to none), then the memory points, then the
    messages. The outcome, the contract entries and the tasks, posts and bids (within their own limit) are never
    cut."""
    fd = firm_data(ep, pid)
    anon = Anonymizer(ep, pid)
    profits = {cid: contract_profit(ep, fd, cid) for cid in fd.contracts}
    excerpts = {cid: _excerpts(fd, cid, cfg) for cid in _chosen(fd, profits, cfg)}
    activity, counts = _activity(fd, anon, cfg)
    row = _row(ep, fd, cfg, counts)
    core = [_outcome(ep, fd, cfg), _ledger(fd, anon, profits), activity]
    steps = ([{"per_contract_chars": c} for c in (cfg.per_contract_chars, 4000, 2000, 1000, 0)]
             + [{"per_contract_chars": 0, "memory_points": k} for k in (6, 3, 0)]
             + [{"per_contract_chars": 0, "memory_points": 0, "messages_shown": k} for k in (10, 0)])
    for step in steps:
        trial = replace(cfg, **{k: min(v, getattr(cfg, k)) for k, v in step.items()})
        text = _join(core + [_memory(fd, trial.memory_points), _reasoning(excerpts, profits, trial),
                             _messages(ep, fd, anon, trial)], anon)
        if len(text) <= cfg.max_chars:
            return text, row
    # last resort: the outcome, the contracts and the tasks, posts and bids only (never cut), and a note
    note = ["== NOTE ==", "Memory, reasoning and messages were left out: the digest's length limit was reached."]
    return _join(core + [note], anon), row
