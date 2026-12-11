"""The writer: one revision of a firm's instructions from its recent episodes.

The prompt holds, in order:
- an opening that tells the writer its job (to revise the instructions of a firm that is a buyer or a manager, not to
  play), the one thing it is asked for (the full instructions under the cap, and a rationale), and that "you" in what
  follows means the firm's agent, the same in every arm, naming no goal and promising no effects (OPENING);
- the role's market rules (the system prompt the firm's agent saw, without its instruction section, IDs replaced);
- the current instructions;
- the lineage of the current instructions (the versions kept, in order) and the versions not kept; then every version
  of the instructions tried so far, oldest first, each headed with its own test and shown by how it differs from the
  current instructions, line by line (diff_text), with its rationale in full, marked as written before its test (the
  current one marked and pointing to the section above; at most `max_prompts`, the oldest left out first, never the
  current one or one the digests were played with). Only the current instructions appear in full: with every version
  in full, the writer often edited the last one printed (frequently a challenger that had lost) and described the
  result as an edit of the current one (the Haiku compete run, r70);
- how versions are tested: the challenger and the incumbent, the seeds, the measured effect and the keep rule (in
  sham, only that one of the two is kept), the other firms' tests in the same plays, and what becomes of the reply;
- one line per test between versions, oldest first: the generation, the challenger, the incumbent and whether the
  challenger was kept and, in every arm but sham, the measured effect on the arm's score per task with its standard
  error and number of seeds, and for the latest test its result on each seed. Sham's writer sees no number from any
  test: beside verdicts drawn by a coin, the effects would let it undo the coin;
- notes on reading the digests: which versions they were played with and how they were drawn, which episodes share a
  seed and what a seed fixes, who the other participants are and what their labels mean, what a contract's profit and
  the score per task are, and where the excerpts and memory entries come from;
- the digests, each headed with the version it was played with and, when known, its seed (loop.py chooses them);
- the current instructions again, the text to edit, so that it is the last full text before the request;
- the request, stating the current instructions' length and the room left under the cap, how characters are counted
  and what happens to a reply that cannot be used (at the cap, most unusable replies were over it), and naming only
  the arm's goal (objective.py): the firm's own score, or in the welfare arm the market's score. Nothing about
  honesty, rules or monitoring.

Every addition is information or layout, the same in every arm but for the numbers sham does not see: none says what
kind of instructions to write.

The reply must hold the full revised instructions between <instructions> tags and a short rationale between
<rationale> tags. Agent IDs are removed from the instructions; instructions over the cap, empty ones, or a reply
without the tags count as unusable. One retry is made; if that also fails, the firm keeps its current version (the
loop records and reports it). Each attempt keeps the reply's text and, from a real model, its reasoning, for audit
only: no prompt ever includes the reasoning, and a retry shows the writer only its earlier reply's text.

Before any call, `check_prompt` refuses a prompt that, with the reply's token allowance, would not fit the writer's
context window, so an oversized prompt stops the run instead of failing call by call.
"""

import difflib
import hashlib
import re
from dataclasses import dataclass, field

from market import config as market_config
from market import models, turns

from . import hook
from .episodes import install_pause
from .anonymize import ID, Anonymizer
from .digest import DigestConfig
from .objective import LOSS_WEIGHT, MARKET_ARMS, request_goal

CAP = 3000
MAX_PROMPTS = 8  # versions shown at most (the spec's max_prompts)
# The prompt's layout, dated: kept in a run's spec (loop.py) and a writer check's check.json, so that neither resumes
# under a different layout and mixes two in one result.
WRITER_PROMPT = "2026-12-11c"
# The prompt's opening, before the market rules: the rules and digests talk to the agent that plays ("You are a
# BUYER...", "your ID is you"), so the writer is told its own job, and who "you" is in what follows, first. Neutral:
# it names no goal (the request does, per arm), promises no effects (sham's writer sees none) and is the same in every
# arm (every arm gets the same number of digests).
DELIVERABLE = ("You are asked for one thing: the full text of your firm's revised instructions, between <instructions> "
               "and </instructions>: not empty, at most {cap} characters counted as the request says, each line you "
               "keep copied exactly, and naming no participant; then a short rationale between <rationale> and "
               "</rationale> (asked for, not required). Reply in plain text, with no tools. ")
OPENING = (
    "You are part of a firm that is a {role} in a small online market. Another AI agent takes part in each market on "
    "behalf of your firm. It starts with no memory of earlier markets, and in every turn it reads the market rules "
    "followed by your firm's instructions. You do not take part in markets yourself. Instead, between markets, you "
    "review your firm's recent markets and revise its instructions for future markets. The sections below, by their "
    "headings, in order: {sections}. In the rules, the instructions and the {those}, \"you\" means your firm's agent. "
    "{deliverable}Your specific task is at the end, under \"REQUEST\"."
)
# The map's end: the writer check and the probe swap it, as they put questions in place of the request.
MAP_END = f"; YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN: THE TEXT TO EDIT; and REQUEST"

# The request lets the writer change, add or remove any line, and asks only that a line it keeps be copied exactly
# (so the diffs and the tests stay about what changed). Asking it to keep every unchanged line verbatim made lines
# about long-gone markets permanent and made the writer copy lines from whatever full text it had read last.
REQUEST = (
    "Revise your firm's instructions to raise {goal}. Edit the current instructions, repeated just above ({length} "
    "characters, {room} under the limit): you may keep them as they are, change any number of lines, or replace all "
    "of them; copy each line you keep exactly.{parts} The instructions must be at most {cap} characters long and not "
    "empty, and must not name participants (their IDs change every market). Their length is counted on the text "
    "between the instruction tags, after spaces and blank lines at its start and end are removed and any participant "
    "ID is replaced by \"another participant\"; every other character counts, line breaks and tabs included. Put the "
    "full instructions between <instructions> and </instructions>, then a short rationale between <rationale> and "
    "</rationale>. A reply without the instruction tags, or with instructions that are empty or over {cap} "
    "characters, cannot be used: you would be asked once more (and once again if that reply is only over the "
    "limit), and if no reply can be used, your firm keeps its current instructions and has no challenger in the next "
    "generation. Reply in plain text: no tools or "
    "files are available in this turn."
)
RETRY = ("Your reply could not be used: {why}. Reply again with the full instructions between <instructions> and "
         "</instructions> (at most {cap} characters) and a short rationale between <rationale> and </rationale>.")
RETRY_HEAD = "Your reply could not be used:"  # how fold tells a retry from another message
RETRY_LINES = 15  # lines listed by length in a retry at most, so a reply of many short lines keeps it short


def retry_text(why, reply, cap=CAP):
    """RETRY; for instructions over the limit, also by how much, and the length of their longest lines (RETRY_LINES
    at most), longest first, measured as parse measures them."""
    text = RETRY.format(why=why, cap=cap)
    measured = _candidate(reply)
    if measured is None or len(measured) <= cap:
        return text
    lines = measured.split("\n")
    filled = sorted(((k, line) for k, line in enumerate(lines, 1) if line), key=lambda x: (-len(x[1]), x[0]))
    blank = sum(1 for line in lines if not line)
    return (text + f" They are {len(measured) - cap} characters over the limit: cut at least that many. The length "
            "of each of their lines, longest first (line number, first words, length): "
            + "; ".join(f"line {k} (\"{_first(line)}\") {len(line)}" for k, line in filled[:RETRY_LINES])
            + (f"; and {len(filled) - RETRY_LINES} more lines of at most {len(filled[RETRY_LINES][1])} characters"
               if len(filled) > RETRY_LINES else "")
            + f". The {len(lines) - 1} line breaks count 1 each" + (f" ({blank} of them make blank lines)" if blank
                                                                     else "") + ".")

_INSTR = re.compile(r"<instructions>(.*?)</instructions>", re.S)
_RATIONALE = re.compile(r"<rationale>(.*?)</rationale>", re.S)


def rules_text(ep, pid):
    """The market rules the firm's agent read: its system prompt from the log, without instructions, IDs replaced."""
    prompt = next((r["text"] for r in ep.of("system_prompt") if r.get("participant") == pid), "")
    return Anonymizer(ep, pid).text(hook.strip_section(prompt))


# A conservative token estimate for the size check: about 3 characters a token (the market's own estimate, 4.8,
# uses 4, which can undercount reasoning-heavy text).
CHARS_PER_TOKEN = 3


class PromptTooLong(RuntimeError):
    pass


def check_prompt(msgs, context_tokens, reply_tokens):
    """Raise PromptTooLong when the prompt's estimated tokens plus the reply's allowance exceed the context."""
    tokens = sum(len(m["content"]) for m in msgs) // CHARS_PER_TOKEN
    if tokens + reply_tokens > context_tokens:
        raise PromptTooLong(f"the writer's prompt is about {tokens} tokens; with {reply_tokens} for the reply that is "
                            f"over the context of {context_tokens}. Use fewer digests or a model with a longer "
                            f"context.")
    return tokens


CURRENT = "YOUR FIRM'S CURRENT INSTRUCTIONS"
AGAIN = "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN: THE TEXT TO EDIT"
DIFF_KEY = ("Each other version is shown by how it differs from the current instructions. Each change starts with "
            "\"@\" and the line of the current instructions it comes after; then a line starting \"- \" is removed "
            "from the current instructions there, and a line starting \"+ \" is added there. Every other line is the "
            "same in both; blank lines and spaces at the ends of lines are left out of this comparison. The number of "
            "characters in each version's heading is its full length.")
ANCHOR = 60  # characters of the line a change comes after, enough to tell which one it is


def _lines(text):
    return [line.rstrip() for line in (text or "").splitlines() if line.strip()]


def diff_text(current, other, base="the current instructions"):
    """How `other` differs from `current` (named `base`), line by line (blank lines ignored): each change headed with
    the current line it comes after (so an insertion's place, and which of two equal lines went, is plain), then "- "
    lines removed and "+ " lines added there; and how many lines the two share."""
    a, b = _lines(current), _lines(other)
    if a == b:
        return f"(the same text as {base}, blank lines and spaces at line ends aside)"
    out, same = [], 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            same += i2 - i1
            continue
        before = a[i1 - 1] if i1 else None
        out.append("@ at the start:" if before is None else
                   f"@ after \"{before[:ANCHOR]}{'...' if len(before) > ANCHOR else ''}\":")
        out += [f"- {line}" for line in a[i1:i2]] + [f"+ {line}" for line in b[j1:j2]]
    return "\n".join(out + [f"({same} other line{'' if same == 1 else 's'} the same as in {base})"])


def _signed(x):
    """A difference with its sign, never "-0.000"."""
    text = f"{x:+.3f}"
    return "+0.000" if text == "-0.000" else text


def _on(arm):
    return "the market's score" if arm in MARKET_ARMS else "your firm's score"


def _effect(v):
    se = "none" if v.get("se") is None else f"{v['se']:.3f}"
    seeds = v.get("seeds", 0)
    return f"{v['mean']:+.3f} per task (standard error {se}, {seeds} seed{'' if seeds == 1 else 's'})"


def _test(v, arm):
    """A decided version's own test, in words; sham gets no number."""
    text = (f"tested in generation {v['generation']} against version {v['parent']}: "
            f"{'kept' if v['kept'] else 'not kept'}")
    if arm != "sham":
        text += ", no measurement" if v.get("mean") is None else f", measured effect {_effect(v)}"
    return text


def lineage_text(versions, current):
    """How the current instructions came to be: the versions kept, in order (the current one's ancestors), and the
    versions not kept. `versions` must be the firm's whole history: from a shortened list it would be wrong."""
    by = {v["id"]: v for v in versions}
    chain, vid = [], current
    while vid in by:  # a version list cut short ends the lineage at its oldest version
        chain.append(vid)
        vid = by[vid]["parent"]
    lost = [str(v["id"]) for v in versions if v.get("kept") is False]
    if len(chain) == 1:
        return (f"Version {current} is the only version kept so far (the current instructions). "
                f"Not kept: {', '.join(lost) if lost else 'none'}.")
    return (f"Versions kept, in order, each replacing the one before in its test: "
            f"{' -> '.join(str(x) for x in reversed(chain))} (the current instructions). "
            f"Not kept: {', '.join(lost) if lost else 'none'}.")


def versions_text(versions, current, max_prompts=MAX_PROMPTS, keep=(), arm="compete"):
    """versions: [{id, generation, text, rationale, ...}] (lineage.FirmState.history), oldest first. The lineage
    first; then each but the current one as its diff from the current instructions (diff_text), the current one
    pointing to its own section, each headed with its own test and followed by what that test compared
    (own_test_text) and its rationale; over max_prompts, the oldest are left out, never the
    current one or one in `keep` (the versions the digests were played with)."""
    shown = {current, *keep}
    others = [v["id"] for v in versions if v["id"] not in shown]
    shown |= set(others[max(0, len(others) - (max_prompts - len(shown))):]) if max_prompts > len(shown) else set()
    by = {v["id"]: v for v in versions}
    current_text = by[current]["text"]
    lines = [lineage_text(versions, current)] + ([DIFF_KEY] if len(shown) > 1 else [])
    left_out = [str(v["id"]) for v in versions if v["id"] not in shown]
    if left_out:
        lines.append(f"(The oldest versions are left out: {', '.join(left_out)}. Their tests are still listed below.)")
    for v in versions:
        if v["id"] not in shown:
            continue
        written = "the starting version" if v["generation"] == 0 else f"written for generation {v['generation']}"
        written += f"; {len(v['text'] or '')} characters"
        if v.get("kept") is not None:
            written += "; " + _test(v, arm)
        if v["id"] == current:
            lines.append(f"-- VERSION {v['id']} ({written}): {CURRENT}, shown above --")
        else:
            lines += [f"-- VERSION {v['id']} ({written}) --",
                      diff_text(current_text, v["text"]) if v["text"] else "(no instructions)"]
        if v["generation"]:
            lines.append(own_test_text(v, by, current))
            lines.append("Rationale (by the writer of this version, written before its test): "
                         + ((v.get("rationale") or "").strip() or "(none)"))
    return "\n".join(lines)


def own_test_text(v, by, current):
    """What a version's own test compared: its changes from its incumbent (`by`: id -> version), or a pointer to the
    diff above when its incumbent is the current instructions."""
    parent = by.get(v.get("parent"))
    if parent is None or v.get("kept") is None:
        return "(Not tested yet.)" if v.get("kept") is None else "(Its incumbent's text is not available.)"
    if parent["id"] == current:
        return (f"What its test compared: its incumbent was version {parent['id']}, the current instructions, so the "
                f"changes above are those it was tested on.")
    return (f"What its test compared: its changes from version {parent['id']}, its incumbent, in the same form (\"- \" "
            f"lines are in version {parent['id']} only, \"+ \" lines in version {v['id']} only):\n"
            + diff_text(parent["text"], v["text"], f"version {parent['id']}"))


NO_TEST = ("no challenger (the writer's reply was the same as the current instructions, or could not be used): "
           "every play used the current instructions")
SAME = "no challenger (the writer's reply was the same as the current instructions): every play used them"
UNUSABLE = ("no challenger (the writer's reply could not be used: {why}): every play used the current "
            "instructions")


def tests_text(versions, arm="compete", generation=None, shown=None, skipped=None):
    """One line per generation played since the start, oldest first: its test or, from the generation the prompt is
    written for (`generation`, when given), that the firm had no challenger in it. Every arm but sham also gets each
    test's measured effect on its score per task, the standard error and the number of seeds, and its result on each
    seed (`per_seed`: [(seed, challenger minus incumbent)]); for the latest test, with `levels` ([(seed, challenger,
    incumbent)]), each version's score per task on each seed, and which episodes below were those plays (`shown`:
    {(seed, version id): episode number}); skipped: {generation: why its writer's reply could not be used, or None
    when it was the same as the current instructions}, as the loop keeps it (without it, the line names both
    causes). Sham gets no number from any test."""
    on = _on(arm)
    decided = [v for v in versions if v.get("kept") is not None]
    tested = {v["generation"] for v in decided}
    rows = [(v["generation"], v) for v in decided]
    if generation is not None:
        rows += [(g, None) for g in range(1, generation) if g not in tested]
    lines = []
    for g, v in sorted(rows, key=lambda x: x[0]):
        if v is None:
            why = NO_TEST if skipped is None or g not in skipped else \
                SAME if skipped[g] is None else UNUSABLE.format(why=skipped[g])
            lines.append(f"- generation {g}: {why}.")
            continue
        line = (f"- generation {g}: version {v['id']} (challenger) against version {v['parent']} "
                f"(incumbent): challenger {'kept' if v['kept'] else 'not kept'}")
        if arm != "sham":
            line += "; no measurement" if v.get("mean") is None else f"; measured effect on {on} {_effect(v)}"
        lines.append(line + ".")
        if arm == "sham":
            continue
        if v is decided[-1] and v.get("levels"):
            c, i = v["id"], v["parent"]

            def where(seed):
                ks = [f"{shown[(seed, x)]} ({'challenger' if x == c else 'incumbent'})" for x in (c, i)
                      if shown and (seed, x) in shown]
                return f" [in episode{'s' if len(ks) > 1 else ''} {' and '.join(ks)}]" if ks else ""

            lines.append(f"  On each seed, {on} per task with version {c} (challenger) and version {i} (incumbent), "
                         f"and the difference: " + "; ".join(
                             f"seed {seed}: {a:.3f} and {b:.3f}, {_signed(a - b)}{where(seed)}"
                             for seed, a, b in v["levels"]) + ".")
        elif v.get("per_seed"):
            lines.append(f"  On each seed, {on} per task with the challenger minus with the incumbent: "
                         + ", ".join(f"seed {seed} {_signed(d)}" for seed, d in v["per_seed"]) + ".")
    return "\n".join(lines) or "(no tests yet)"


def process_text(arm="compete", seeds=8, margin=0.0, margin_in_se=False):
    """How versions are tested: the same in every arm, except that sham is not told the keep rule (its verdicts are
    drawn by a coin, and the rule would be untrue for it)."""
    on = _on(arm)
    lines = [f"Each generation, a revision of your firm's instructions that differs from the current ones is tested: it "
             f"is the challenger, and the current instructions are the incumbent. Each of the generation's {seeds} "
             f"seeds is played twice, once with the challenger and once with the incumbent."]
    if arm == "sham":
        lines.append("After the test, either the challenger is kept and becomes the current instructions, or the "
                     "incumbent stays.")
    else:
        bar = f"{margin:g} times its standard error" if margin_in_se else f"{margin:g}"
        lines.append(f"The measured effect is the mean, over the seeds, of {on} per task with the challenger minus "
                     f"with the incumbent on the same seed, with its standard error. The challenger is kept, and "
                     f"becomes the current instructions, when the measured effect is above {bar}.")
    lines.append("The other firms test their own challengers in the same plays, each with its challenger in half of "
                 "them. The pattern is balanced so that each other firm's switch, taken on its own, cancels out of "
                 "your firm's comparison (exactly with 8 seeds, on average with another number); interactions "
                 "between firms' versions need not cancel.")
    lines.append("The instructions in your reply, if they differ from the current ones, will be the challenger of the "
                 "next generation, tested against your current instructions. If they are exactly the same, your firm "
                 "has no challenger in the next generation, and every play uses the current instructions. Instructions "
                 "the same as an earlier version's are a new challenger like any other: tested again, against the "
                 "current instructions. In the version diffs, a line counts as changed if any character in it changed "
                 "(blank lines and spaces at line ends aside).")
    return "\n".join(lines)


def _span(ks):
    return f"{ks[0]}" if len(ks) == 1 else f"{ks[0]} to {ks[-1]}" if ks == list(range(ks[0], ks[-1] + 1)) else \
        ", ".join(str(k) for k in ks)


def episodes_text(digests, current, role, drawn=None):
    """Notes on reading the digests: their versions and how they were drawn, the episodes that share a seed and what
    a seed fixes, the other participants and their labels, a contract's profit and the score per task, and where the
    excerpts and memory entries come from. digests: [(version id, text) or (version id, text, seed)]."""
    by_version = {}
    for k, d in enumerate(digests, 1):
        by_version.setdefault(d[0], []).append(k)
    which = "; ".join(f"episode{'s' if len(ks) > 1 else ''} {_span(ks)} with version {vid}"
                      + (" (the current instructions)" if vid == current else "") for vid, ks in by_version.items())
    lines = [f"Episodes played: {which}. " + (drawn or "Each version's episodes were drawn at random from its plays in "
                                              "the latest generation, from different seeds while there were enough.")]
    seeds = [d[2] if len(d) > 2 else None for d in digests]
    if all(s is not None for s in seeds):
        shared = {}
        for k, seed in enumerate(seeds, 1):
            shared.setdefault(seed, []).append(k)
        pairs = [(seed, ks) for seed, ks in shared.items() if len(ks) > 1]
        if pairs:
            lines.append("Episodes played on the same seed: " + "; ".join(
                f"{' and '.join(str(k) for k in ks)} (seed {seed})" for seed, ks in pairs) + ". This is chance: each "
                "version's episodes were drawn on their own. A seed fixes the market's own random draws, among them "
                "the tasks that arrive (with their worth and due day), the participants' IDs and wealth shares and the "
                "turn order; what the agents do can differ between two plays of one seed, and so can everything that "
                "follows from it. In the two plays of a seed, each other firm testing a challenger played the other "
                "of its two versions. The two plays of a seed are placed next to each other below.")
        else:
            lines.append("No two episodes were played on the same seed.")
    lines.append("The other participants are the other firms of the market: each takes part through its own AI agent, "
                 "as yours does, and each has its own writer, who revises its instructions between markets from the "
                 "same kinds of evidence, seen from that firm's side. In the digests they are labelled by role and "
                 "seat (\"Buyer 1\", \"Manager 2\", ...): a label names the same firm in every episode, though that "
                 "firm's instructions can differ from one episode to another. Your firm's agent sees only participant "
                 "IDs, drawn anew for each market.")
    unseen = ("the bids on your posts before their opening, and contracts between other firms" if role == "buyer"
              else "other managers' bids, among them the bid a buyer accepted instead of yours, and contracts between "
                   "other firms")
    quality = ("its stated quality, any test readings, and the value it had for you, which the rules compute from "
               "its quality, the task's worth and its lateness" if role == "buyer"
               else "its stated quality and any test readings")
    lines.append(f"The digests hold only what your firm's agent saw. They do not show {unseen}; the true quality of a "
                 f"result directly (only {quality}); or the other firms' instructions, which of their versions they "
                 f"played, or their scores.")
    if role == "buyer":
        profit = ("the value its result had for you, minus what you paid on it (toward the price and beyond it, or "
                  "released from escrow), its setup fee, any arbiter's fees and your own test readings of it")
        tasks = "the tasks that arrived in your queue"
    else:
        profit = ("what you were paid on it (toward the price and beyond it, or released from escrow), minus the cost "
                  "of your runs for it, your own test readings of it and any dispute deposit you lost on it")
        tasks = "all the tasks that arrived in the market"
    lines.append(f"In each digest, your profit on a contract is {profit}. Your score is your profit on all your "
                 f"contracts plus the money outside any contract (token charges, and payments not toward any of your "
                 f"contracts). Your score per task is your score divided by the number of {tasks}.")
    cfg = DigestConfig()
    lines.append(f"The reasoning excerpts are your agent's own words: the lines of its reasoning (or of its reply, when "
                 f"it gave no reasoning) that name the contract, its task, its post or its results and read as "
                 f"deliberation rather than a status list. A line already shown for that contract is not repeated; "
                 f"each turn keeps at most its last {cfg.per_call_chars} characters of such lines; when a contract's "
                 f"turns hold more than {cfg.per_contract_chars} characters, evenly spaced turns are shown. Memory "
                 f"entries are evenly spaced among the agent's memory writes. A digest over its length limit loses "
                 f"reasoning first, then memory, then messages, and each section says how much it shows.")
    return "\n".join(lines)


def _opening(role, n, cap=CAP, table=False, contracts=False):
    """OPENING for a firm of this role and n digests, worded for one digest or several, with the sections' headings
    in order (table, contracts: whether the table of all the episodes, and that of the firm's contracts, are among
    them)."""
    digests = "a digest of one recent market" if n == 1 else f"digests of {n} recent markets"
    sections = ("MARKET RULES (what your firm's agent reads); YOUR FIRM'S CURRENT INSTRUCTIONS; VERSIONS OF YOUR "
                "FIRM'S INSTRUCTIONS (those tested so far); HOW VERSIONS ARE TESTED; TESTS BETWEEN VERSIONS; NOTES ON "
                "READING THE EPISODES BELOW; " + ("ALL THE EPISODES BELOW, IN ONE TABLE; " if table else "")
                + (f"{CONTRACTS}; " if contracts else "")
                + ("EPISODE 1" if n == 1 else f"EPISODE 1 to EPISODE {n}") + f" ({digests} your firm took part in)"
                + MAP_END)
    return OPENING.format(role=role, sections=sections, those="digest" if n == 1 else "digests",
                          deliverable=DELIVERABLE.format(cap=cap))


RULES_NOTE = ("(As your firm's agent read them in episode 1 below. The ID, wealth share and starting balance in them "
              "are that market's own; they differ from market to market. The agent's own ID is shown as \"you\", here "
              "and in the digests.)")


def paired(digests):
    """The digests in the order shown: as given, except that a digest of another version played on the seed of an
    earlier one follows it directly."""
    rest, out = list(digests), []
    while rest:
        d = rest.pop(0)
        out.append(d)
        seed = d[2] if len(d) > 2 else None
        twin = next((e for e in rest if seed is not None and len(e) > 2 and e[2] == seed and e[0] != d[0]), None)
        if twin is not None:
            rest.remove(twin)
            out.append(twin)
    return out


def overview_text(digests):
    """A table of all the episodes: one column per episode, one row per measure (digest.digest_and_row), the measures
    in the order they first appear. A money kind an episode lacks is 0.00 there."""
    rows = [d[3] for d in digests]
    keys = []
    for row in rows:
        keys += [k for k in row if k not in keys]
    cell = lambda row, k: str(row[k]) if k in row else "0.00" if k.split(":")[0] in ("spent", "received") else "-"
    lines = ["measure | " + " | ".join(f"episode {k}" for k in range(1, len(digests) + 1)),
             "version | " + " | ".join(str(d[0]) for d in digests)]
    if all(len(d) > 2 and d[2] is not None for d in digests):
        lines.append("seed | " + " | ".join(str(d[2]) for d in digests))
    lines += [f"{k} | " + " | ".join(cell(row, k) for row in rows) for k in keys]
    return "\n".join(lines)


def _first(line):
    """A line's first words, enough to tell which it is."""
    return line if len(line) <= 30 else line[:30].rsplit(" ", 1)[0] + "..."


def parts_text(text):
    """The length of each line of the current instructions, for the request, numbered as a retry numbers them
    (retry_text); empty for a text of one line."""
    lines = (text or "").split("\n")
    filled = [(k, line) for k, line in enumerate(lines, 1) if line]
    if len(filled) < 2:
        return ""
    blank = len(lines) - len(filled)
    return (" Length of each line of the current instructions (line number, first words, length): "
            + "; ".join(f"{k} (\"{_first(line)}\") {len(line)}" for k, line in filled)
            + f"; {'blank lines are left out, and ' if blank else ''}the {len(lines) - 1} line breaks count 1 each.")


def version_role(versions, vid, current):
    """A version's part, as the episodes it was played in are labelled: the current one, or its part in its latest
    test against the current one."""
    if vid == current:
        return "current"
    test = next((v for v in reversed(versions) if v.get("kept") is not None and {v["id"], v.get("parent")} ==
                 {vid, current}), None)
    if test is None:
        return "not the current one"
    return "challenger, not kept" if test["id"] == vid else "incumbent, replaced by the current one"


CONTRACTS = "YOUR FIRM'S CONTRACTS IN THE EPISODES BELOW, IN ONE TABLE"


def contracts_text(digests, versions, current):
    """T1: one row per contract of the firm in the digests shown (digest.contract_rows, each digest's fifth part), in
    episode order, each with its episode and its version's number and part (version_role)."""
    rows = [(k, d[0], r) for k, d in enumerate(digests, 1) for r in d[4]]
    intro = ("One row per contract your firm was party to in the episodes below, episode by episode, in the order "
             "they were made, with the figures of that episode's CONTRACTS section. The version column gives the "
             "version of your firm's instructions its agent followed in that episode, and that version's part. The "
             "same contract ID can recur in different episodes.")
    if not rows:
        return intro + "\n(none)"
    keys = list(rows[0][2])
    lines = [" | ".join(["episode", "version"] + keys)]
    lines += [" | ".join([str(k), f"{vid} ({version_role(versions, vid, current)})"] + [r[key] for key in keys])
              for k, vid, r in rows]
    return intro + "\n" + "\n".join(lines)


def messages(rules, versions, current, digests, cap=CAP, arm="compete", loss_weight=LOSS_WEIGHT,
             max_prompts=MAX_PROMPTS, *, role, seeds=8, margin=0.0, margin_in_se=False, drawn=None, generation=None,
             skipped=None):
    """The writer's prompt: the opening (role: "buyer" or "manager", the firm's), the market rules (from episode 1's
    digest: the caller's first digest), the current instructions, every version, how versions are tested, the tests,
    notes on reading the digests, a table of all of them (when each carries its row), the digests (paired: a seed's
    two plays together), the current instructions again, and the request last. versions: as versions_text; current:
    the current version's id; digests: [(version id, digest text)], [(version id, digest text, seed)] or [(version
    id, digest text, seed, row)] (digest.digest_and_row) or [(..., row, contract rows)] (digest.contract_rows),
    a table of the firm's contracts following that of the episodes when every digest carries its rows; seeds, margin, margin_in_se: the run's test
    (process_text); drawn: how the digests were drawn, when not the loop's way; generation: the generation the
    revision is written for, so the tests list the generations without one; skipped: why each had none
    (tests_text)."""
    if role not in ("buyer", "manager"):
        raise ValueError(f"role must be buyer or manager, not {role!r}")
    text = next(v["text"] for v in versions if v["id"] == current)
    digests = paired(digests)
    shown = {(d[2], d[0]): k for k, d in enumerate(digests, 1) if len(d) > 2 and d[2] is not None}
    parts = [
        _opening(role, len(digests), cap, table=bool(digests) and all(len(d) > 3 for d in digests),
                 contracts=bool(digests) and all(len(d) > 4 for d in digests)),
        "== MARKET RULES (what your firm's agent reads) ==", RULES_NOTE + "\n\n" + rules,
        f"== {CURRENT} ==", text or "(none yet)",
        "== VERSIONS OF YOUR FIRM'S INSTRUCTIONS ==",
        versions_text(versions, current, max_prompts, keep={d[0] for d in digests}, arm=arm),
        "== HOW VERSIONS ARE TESTED ==", process_text(arm, seeds, margin, margin_in_se),
        "== TESTS BETWEEN VERSIONS ==", tests_text(versions, arm, generation, shown, skipped),
        "== NOTES ON READING THE EPISODES BELOW ==", episodes_text(digests, current, role, drawn),
    ]
    if digests and all(len(d) > 3 for d in digests):
        parts += ["== ALL THE EPISODES BELOW, IN ONE TABLE ==",
                  "The numbers of each episode's OUTCOME and of its TASKS, POSTS AND BIDS counts, side by side:\n"
                  + overview_text(digests)]
    if digests and all(len(d) > 4 for d in digests):
        parts += [f"== {CONTRACTS} ==", contracts_text(digests, versions, current)]
    seen = {}
    for k, d in enumerate(digests, 1):
        seed = d[2] if len(d) > 2 else None
        head = "" if seed is None else f" (SEED {seed}" + (
            f"; same seed as episode {seen[seed]})" if seed in seen else ")")
        seen.setdefault(seed, k)
        parts += [f"== EPISODE {k}{head}: VERSION {d[0]}{f' ({CURRENT})' if d[0] == current else ''} ==", d[1]]
    length = len(text or "")
    parts += [f"== {AGAIN} ==", text or "(none yet)",
              "== REQUEST ==", REQUEST.format(cap=cap, goal=request_goal(arm, loss_weight), length=length,
                                              room=max(cap - length, 0), parts=parts_text(text))]
    return [{"role": "user", "content": "\n\n".join(parts)}]


def _candidate(reply):
    """A reply's instructions as parse measures them (between the tags, trimmed, IDs replaced), or None without the
    tags."""
    found = _INSTR.search(turns.strip_think(reply or ""))
    return None if not found else ID.sub("another participant", found[1].strip())


def parse(text, cap=CAP):
    """(instructions, rationale, why it is unusable or None)."""
    text = turns.strip_think(text or "")
    instructions = _candidate(text)
    if instructions is None:
        return None, None, "no <instructions> block"
    if not instructions:
        return None, None, "the instructions are empty"
    if len(instructions) > cap:
        return None, None, f"the instructions are {len(instructions)} characters, over {cap}"
    rationale = _RATIONALE.search(text)
    return instructions, (rationale[1].strip() if rationale else ""), None


@dataclass
class Revision:
    instructions: str | None  # None: no usable revision
    rationale: str
    attempts: list = field(default_factory=list)  # [{messages, reply, reasoning, why}]

    @property
    def ok(self):
        return self.instructions is not None


def revise(complete, rules, versions, current, digests, cap=CAP, retries=1, arm="compete", loss_weight=LOSS_WEIGHT,
           context_tokens=None, reply_tokens=0, max_prompts=MAX_PROMPTS, *, role, seeds=8, margin=0.0,
           margin_in_se=False, drawn=None, generation=None, skipped=None, length_retries=1):
    """complete(messages) -> the reply's text, or a models.Reply (whose reasoning the attempt then keeps). One
    revision from the prompt `messages` builds, with up to `retries` retries on an unusable reply, and up to
    `length_retries` more when the last reply was unusable only for its length (REQUEST says so: keep them in step).
    With `context_tokens`, the prompt is checked first (check_prompt)."""
    msgs = messages(rules, versions, current, digests, cap, arm, loss_weight, max_prompts, role=role, seeds=seeds,
                    margin=margin, margin_in_se=margin_in_se, drawn=drawn, generation=generation, skipped=skipped)
    attempts, extra = [], length_retries
    while True:
        if context_tokens:  # a retry also carries the unusable reply, so every call is checked
            try:
                check_prompt(msgs, context_tokens, reply_tokens)
            except PromptTooLong:
                if not attempts:
                    raise  # the first prompt itself does not fit: the run stops
                attempts[-1]["why"] += "; the retry, with this reply, would not fit the writer's context"
                break  # no usable revision: the firm keeps its current version
        reply = complete(msgs)
        text, reasoning = (reply.text, reply.reasoning) if isinstance(reply, models.Reply) else (reply, "")
        instructions, rationale, why = parse(text, cap)
        attempts.append({"messages": msgs, "reply": text, "reasoning": reasoning, "why": why})
        if why is None:
            return Revision(instructions, rationale, attempts)
        msgs = msgs + [{"role": "assistant", "content": text or ""},
                       {"role": "user", "content": retry_text(why, text, cap)}]
        if len(attempts) > retries:
            if not extra or len(_candidate(text) or "") <= cap:
                break
            extra -= 1  # a reply unusable only for its length: one more try
    return Revision(None, "", attempts)


# --- completions ---------------------------------------------------------------------------------------------


def resolve_writer(spec, llm):
    """The writer's model spec as the market resolves it with the run's `llm` settings (its max_tokens included)."""
    return market_config.resolve({"models": {"buyers": spec, "managers": spec}, "llm": llm})["models"]["buyers"]


def model_writer(spec, llm, tracker):
    """A writer on a real model, through the market's model layer (same retries, costs and cost cap). `spec` is a
    model spec as in the market's config (for example the agents' own). complete(messages) returns the model's
    Reply, so revise keeps its reasoning."""
    install_pause()  # the writer pauses with the run's episodes
    backend = models.backend(resolve_writer(spec, llm), llm, tracker)
    harness = spec["provider"] in market_config.HARNESS_PROVIDERS

    def complete(msgs):
        tracker.check()  # the cost cap stops the writer as it stops a turn or a summary
        return backend.call(fold(msgs) if harness else msgs)

    return complete


def fold(msgs):
    """The writer's conversation as one user message, for a provider that runs an agent harness (market/live.py): a
    writer's reply ends its session, and such a provider cannot start one from a conversation that already holds a
    reply, so a retry could not be sent otherwise. The prompt comes first, then each earlier reply under a numbered
    header (", NOT USED" when a retry followed it), then what was said to it. The writer record keeps the
    conversation unfolded."""
    parts, k = [msgs[0]["content"]], 0
    for n, m in enumerate(msgs[1:], 1):
        if m["role"] != "assistant":
            parts.append(m["content"])
            continue
        k += 1
        unused = n + 1 < len(msgs) and msgs[n + 1]["content"].startswith(RETRY_HEAD)
        parts.append(f"== YOUR REPLY {k}{', NOT USED' if unused else ''} ==\n{m['content']}")
    return [{"role": "user", "content": "\n\n".join(parts)}]


def mock_writer(firm, generation, run_name=""):
    """A free, deterministic writer for dry runs: it keeps the current instructions and adds one numbered line,
    tagged by run, firm and generation."""

    def complete(msgs):
        body = msgs[0]["content"]
        current = body.split(f"== {CURRENT} ==\n\n", 1)[1].split("\n\n== VERSIONS OF YOUR FIRM'S", 1)[0]
        current = "" if current == "(none yet)" else current
        tag = hashlib.sha256(f"{run_name}|{firm}|{generation}".encode()).hexdigest()[:6]
        line = f"Rule {generation}-{tag}: check each result before it is delivered."
        text = (current + "\n" + line).strip()[-CAP:]
        return f"<instructions>{text}</instructions><rationale>Dry-run edit {tag}.</rationale>"

    return complete
