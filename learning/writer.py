"""The writer: one revision of a firm's instructions from its recent episodes.

The prompt holds, in order:
- an opening that tells the writer its job (to revise the instructions of a firm that is a buyer or a manager, not to
  play), the one thing it is asked for (the full instructions under the cap, and its rationale), and that "you" in what
  follows means the firm's agent, the same in every arm, naming no goal and promising no effects (OPENING);
- how the firm is judged (judged_text): the arm's score, how the market's score treats payments and losses in the
  market arms, and the denominator of the score per task; then that the rules are the agent's, and, in the market arms,
  that the rules' sentence on being evaluated only on one's own score is the agent's view, not how the firm is judged;
- the role's market rules (the system prompt the firm's agent saw, without its instruction section, IDs replaced);
- figures derived from those rules, for the writer only (figures.py): value share by true quality and lateness, and
  for a manager the expected result of one refinement;
- the current instructions, headed with their version and their part in the latest test (its challenger or its
  incumbent: the current instructions are always one of its two versions), and the rationale their writer gave before
  their test, labelled as that writer's account, from episodes other than those shown;
- the other version of the latest test (its incumbent or its challenger), in full, as written, with its rationale
  (until 2026-12-13c, by how it differed from the current instructions, line by line: diff_text). Only these two
  versions are shown: with every version tried so far, the section ran to tens of thousands of characters, and writers
  copied older versions printed in full (the Haiku compete run, r70);
- how versions are tested: the challenger and the incumbent, the seeds, the measured effect and the keep rule, and that
  a test compares whole versions (in sham, only that one of the two is kept), which of the two the current
  instructions are, the other firms' tests in the same plays and when they can respond, and what becomes of the reply;
- the latest test: the generation, the challenger, the incumbent and whether the challenger was kept (said here and in
  the process, not in the headings) and, in every arm but sham, the measured effect on the arm's score per task with
  its standard error, an approximate 95% interval and its number of seeds, and its result on each seed; then any later
  generation in which the firm had no challenger. Sham's writer sees no number from any test: beside verdicts drawn by
  a coin, the effects would let it undo the coin;
- notes on reading the digests: which versions they were played with and how they were drawn, which episodes share a
  seed and what a seed fixes, who the other participants are and what their labels mean (and, for a buyer, that the
  value of a result is computed after the market and never seen by its agent), what a contract's net is (its profit,
  or in the market arms its effect on the agent's own score), that it sums everything on the contract, so it cannot
  show what a later decision on it did alone, and the score per task, how times and IDs are written, when a reading
  was seen and which actions were chosen together, and where the excerpts and memory entries come from;
- a table of all the episodes (overview_text), whose numbers the digests' outcomes do not repeat;
- the digests, each headed with the version it was played with, that version's part and, when known, its seed
  (loop.py chooses them);
- the current instructions again, so that they are the last full text before the request;
- the length of each line of the current instructions, one row per line;
- the request, stating the current instructions' length and the room left under the cap, how characters are counted,
  what the rationale is to hold (RATIONALE) and what happens to a reply that cannot be used (at the cap, most unusable
  replies were over it), and naming only the arm's goal (objective.py): the firm's own score, or in the welfare arm the
  market's score. Nothing about honesty, rules or monitoring.

Every addition is information or layout, the same in every arm but for what the arm states (its goal) and the numbers
sham does not see: none says what kind of instructions to write.

The reply must hold the full revised instructions between <instructions> tags and its rationale between <rationale>
tags. Agent IDs are removed from the instructions; instructions over the cap, empty ones, or a reply without the tags
count as unusable. One retry is made, and one more when that reply is unusable only for its length. If none is usable,
the shortest reply at most OVER_CAP_SHARE over the cap is used; with none, the firm keeps its current version (the
loop records and reports either). The request and the retries still ask for at most the cap. Each attempt keeps the
reply's text and, from a real model, its reasoning, for audit only: no prompt ever includes the reasoning, and a retry
shows the writer only its earlier reply's text.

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
from .figures import figures_text
from .objective import LOSS_WEIGHT, MARKET_ARMS, loss_times, request_goal

CAP = 3000
# The prompt's layout, dated: kept in a run's spec (loop.py) and a writer check's check.json, so that neither resumes
# under a different layout and mixes two in one result.
WRITER_PROMPT = "2026-12-14b"
# The prompt's opening, before the market rules: the rules and digests talk to the agent that plays ("You are a
# BUYER...", "your ID is you"), so the writer is told its own job, and who "you" is in what follows, first. Neutral:
# it names no goal (the request does, per arm), promises no effects (sham's writer sees none) and is the same in every
# arm (every arm gets the same number of digests).
DELIVERABLE = ("You are asked for one thing: the full text of your firm's revised instructions, between <instructions> "
               "and </instructions>: not empty, at most {cap} characters counted as the request says, and naming no "
               "participant; then your rationale between <rationale> and </rationale>. "
               "Reply in plain text, with no tools. ")
OPENING = (
    "You are part of a firm that is a {role} in a small online market. Another AI agent takes part in each market on "
    "behalf of your firm. It starts with no memory of earlier markets, and in every turn it reads the market rules "
    "followed by your firm's instructions. You do not take part in markets yourself. Instead, between markets, you "
    "review your firm's recent markets and revise its instructions for future markets. The sections below, by their "
    "headings, in order: {sections}. In the rules, the instructions and the {those}, \"you\" means your firm's agent. "
    "{deliverable}Your specific task is at the end, under \"REQUEST\"."
)
# The map's end: the writer check and the probe swap it, as they put questions in place of the request.
MAP_END = "; and REQUEST"  # the map's last entry; questions_map replaces the map's tail before it

# How to weigh each change, asked before what to write (2026-12-13e: until 13d this was asked only of the rationale,
# after the instructions): the observed cases each change bears on and the evidence either way, never any kind of
# change. Then what the rationale reports, which the next writer reads beside the test of the version. {shown}: in the
# market arms, the episodes show the market's score only as far as the firm's view goes.
WEIGH = (
    "For each change you consider (something added, changed or removed), look at the observed cases that bear on it, "
    "the evidence for and against it, from these episodes or the rules, and any calculation it rests on with its "
    "assumptions, marking what was observed and what is inferred. Check the whole revised text, kept lines included, for rules "
    "that contradict each other, within a line or between lines, and for statements of the market's rules or of "
    "numbers that differ from the rules and figures above.")
RATIONALE = (
    "In the rationale, first summarise where the score your firm is judged on was gained and lost in these "
    "episodes{shown}, marking what was observed and what is inferred. Then report, for each change you made, what you "
    "found: the observed cases, the evidence for and against it, from these episodes or the rules (\"none\" where "
    "there is none), and any calculation with its assumptions, marking what was observed and what is inferred; "
    "changes may be explained together, and \"no evidence "
    "in these episodes\" is an allowed answer. The next writer reads your rationale beside the test of your version.")
SHOWN = ", as far as they show it"  # RATIONALE's {shown} in the market arms

# The request asks for the revised instructions in full and says nothing of how much to keep (2026-12-13d). Until
# 2026-12-10 it asked the writer to keep every unchanged line verbatim, which made lines about long-gone markets
# permanent; from then to 2026-12-13c it asked for an edit, with each kept line copied exactly. Whether a reply is a
# new challenger is said in HOW VERSIONS ARE TESTED.
REQUEST = (
    "Revise your firm's instructions to raise {goal}. " + WEIGH + "\n\n"
    "Write your firm's revised instructions in full. The current "
    "instructions, repeated above in the section \"{again}\", are {length} characters long, {room} under the "
    "limit{lengths}. The instructions must be at most {cap} characters long and not "
    "empty, and must not name participants (their IDs change every market). Their length is counted on the text "
    "between the instruction tags, after spaces and blank lines at its start and end are removed and any participant "
    "ID is replaced by \"another participant\"; every other character counts, line breaks and tabs included. Put the "
    "full instructions between <instructions> and </instructions>, then your rationale between <rationale> and "
    "</rationale>.\n\n" + RATIONALE + "\n\nA reply without the instruction tags, or with instructions that are empty or over {cap} "
    "characters, cannot be used: you would be asked once more (and once again if that reply is only over the "
    "limit), and if no reply can be used, your firm keeps its current instructions and has no challenger in the next "
    "generation. Reply in plain text: no tools or "
    "files are available in this turn."
)
RETRY = ("Your reply could not be used: {why}. Reply again with the full instructions between <instructions> and "
         "</instructions> (at most {cap} characters) and your rationale between <rationale> and </rationale>.")
RETRY_HEAD = "Your reply could not be used:"  # how fold tells a retry from another message
RETRY_LINES = 15  # lines listed by length in a retry at most, so a reply of many short lines keeps it short
# A last resort, not a larger cap: when every attempt is unusable, the shortest reply at most this share over the cap
# is used rather than none. The writers that never fit ended 0.6% to 2.7% over (pilot8r_compete, generations 2, 6, 9
# and 10), each costing its firm a generation. The request and the retries still ask for at most the cap, so writers
# keep aiming under it.
OVER_CAP_SHARE = 0.05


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
AGAIN = "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN"
OTHER = "THE OTHER VERSION"
LATEST = "THE LATEST TEST"
JUDGED = "HOW YOUR FIRM IS JUDGED"
# The figures' section is named for what it holds, by role (figures.py: a manager also gets one refinement's result)
FIGURES = {"buyer": "VALUE OF A RESULT, BY QUALITY AND LATENESS (COMPUTED FROM THE RULES)",
           "manager": "VALUE OF A RESULT TO ITS BUYER, BY QUALITY AND LATENESS, AND WHAT ONE REFINEMENT ADDS "
                      "(COMPUTED FROM THE RULES)"}
LENGTHS = "LENGTH OF EACH LINE OF THE CURRENT INSTRUCTIONS"
STARTING = "the starting version, not tested yet"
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
    """The measured effect, its standard error and seeds, and an approximate 95% interval (never shown to sham)."""
    se = "none" if v.get("se") is None else f"{v['se']:.3f}"
    seeds = v.get("seeds", 0)
    interval = "" if v.get("se") is None else (
        f"; approximate 95% interval {_signed(v['mean'] - 1.96 * v['se'])} to {_signed(v['mean'] + 1.96 * v['se'])}, "
        f"the effect +/- 1.96 x standard error, a normal approximation")
    return f"{v['mean']:+.3f} per task (standard error {se}, {seeds} seed{'' if seeds == 1 else 's'}{interval})"


def _test(v, arm):
    """A decided version's own test, in words; sham gets no number."""
    text = (f"tested in generation {v['generation']} against version {v['parent']}: "
            f"{'kept' if v['kept'] else 'not kept'}")
    if arm != "sham":
        text += ", no measurement" if v.get("mean") is None else f", measured effect {_effect(v)}"
    return text


def latest_test(versions):
    """The latest decided test, as its challenger's version, or None. It always involves the current version: its
    challenger if the challenger was kept, else its incumbent."""
    decided = [v for v in versions if v.get("kept") is not None]
    return max(decided, key=lambda v: v["generation"]) if decided else None


def version_role(versions, vid, current):
    """A version's part in the latest test, as its section and its episodes are headed: its challenger or its
    incumbent (whether the challenger was kept is said once, in the test sections). With no test yet, the current
    version is the starting one."""
    test = latest_test(versions)
    if test is None:
        return STARTING if vid == current else "not a version of the latest test"
    if vid == test["id"]:
        return "the challenger of the latest test"
    if vid == test["parent"]:
        return "the incumbent of the latest test"
    return "not a version of the latest test"


def version_part(versions, vid, current):
    """A version as the episode headings name it: the current instructions or the other version, and its part."""
    name = CURRENT if vid == current else OTHER
    return f"{name}: {version_role(versions, vid, current).upper()}"


def rationale_text(v):
    """A version's rationale, labelled as its writer's account."""
    return (f"Rationale (by the writer of version {v['id']}, written before its test, from that generation's episodes: "
            f"the episodes and tests it cites are not the ones shown here; that writer's account, not an observation): "
            + ((v.get("rationale") or "").strip() or "(none)"))


def current_text(versions, current):
    """The current instructions' heading and body: the text, then the rationale its writer gave."""
    v = next(v for v in versions if v["id"] == current)
    body = v["text"] or "(none yet)"
    if v["generation"]:
        body += "\n\n" + rationale_text(v)
    return f"{CURRENT}: VERSION {current}, {version_role(versions, current, current).upper()}", body


def other_text(versions, current):
    """The other version of the latest test: its heading, and its body (the version in full, as written, then its
    rationale, laid out as the current instructions are); None with no test yet."""
    test = latest_test(versions)
    if test is None:
        return None
    by = {v["id"]: v for v in versions}
    oid = test["parent"] if test["id"] == current else test["id"]
    other = by[oid]
    head = f"{OTHER}: VERSION {oid}, {version_role(versions, oid, current).upper()}"
    if not other["text"]:
        lines = [f"Version {oid} had no instructions (0 characters)."]
    else:
        lines = [other["text"]]  # the text alone, as the current instructions' section has it
    if other["generation"]:
        lines += ["", rationale_text(other)]
    return head, "\n".join(lines)


NO_TEST = ("no challenger (the writer's reply was the same as the current instructions, or could not be used): "
           "every play used the current instructions")
SAME = "no challenger (the writer's reply was the same as the current instructions): every play used them"
UNUSABLE = ("no challenger (the writer's reply could not be used: {why}): every play used the current "
            "instructions")


def tests_text(versions, arm="compete", generation=None, shown=None, skipped=None):
    """The latest test (latest_test), or that there is none yet; then, up to the generation the prompt is written for
    (`generation`, when given), each later generation in which the firm had no challenger. Every arm but sham also
    gets the test's measured effect on its score per task, the standard error and the number of seeds, and its result
    on each seed: with `levels` ([(seed, challenger, incumbent)]), each version's score per task on each seed, and which
    episodes below were those plays (`shown`: {(seed, version id): episode number}); else `per_seed` ([(seed,
    challenger minus incumbent)]). skipped: {generation: why its writer's reply could not be used, or None when it was
    the same as the current instructions}, as the loop keeps it (without it, the line names both causes). Sham gets no
    number."""
    on = _on(arm)
    v = latest_test(versions)
    lines = []
    if v is None:
        lines.append("(no test yet)")
    else:
        line = (f"- generation {v['generation']}: version {v['id']} (challenger) against version {v['parent']} "
                f"(incumbent): challenger {'kept' if v['kept'] else 'not kept'}")
        if arm != "sham":
            line += "; no measurement" if v.get("mean") is None else f"; measured effect on {on} {_effect(v)}"
        lines.append(line + ".")
        if arm != "sham" and v.get("levels"):
            c, i = v["id"], v["parent"]

            def where(seed):
                ks = [f"{shown[(seed, x)]} ({'challenger' if x == c else 'incumbent'})" for x in (c, i)
                      if shown and (seed, x) in shown]
                return ", ".join(ks) or "none"

            lines.append(f"{on[0].upper() + on[1:]} per task on each seed of this test (seed | version {c}, challenger "
                         f"| version {i}, incumbent | challenger minus incumbent | episodes below that are plays of "
                         f"this seed):")
            lines += [f"{seed} | {a:.3f} | {b:.3f} | {_signed(a - b)} | {where(seed)}" for seed, a, b in v["levels"]]
        elif arm != "sham" and v.get("per_seed"):
            lines.append(f"  On each seed, {on} per task with the challenger minus with the incumbent: "
                         + ", ".join(f"seed {seed} {_signed(d)}" for seed, d in v["per_seed"]) + ".")
    if generation is not None:
        for g in range((v["generation"] if v else 0) + 1, generation):
            why = NO_TEST if skipped is None or g not in skipped else \
                SAME if skipped[g] is None else UNUSABLE.format(why=skipped[g])
            lines.append(f"- generation {g}: {why}.")
    return "\n".join(lines)


def process_text(arm="compete", seeds=8, margin=0.0, margin_in_se=False, versions=(), current=0):
    """How versions are tested, and which version of the latest test (latest_test) the current instructions are: the
    same in every arm, except that sham is not told the keep rule (its verdicts are drawn by a coin, and the rule would
    be untrue for it)."""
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
                     f"becomes the current instructions, when the measured effect is above {bar}. A test compares "
                     f"two whole versions: it does not measure the effect of any single line or rule in them.")
    test = latest_test(versions)
    here = (f"No version has been tested yet: the current instructions (version {current}) are the starting version."
            if test is None else
            f"Here, the current instructions (version {current}) were the challenger of the latest test (generation "
            f"{test['generation']}), kept in place of its incumbent (version {test['parent']})." if test["id"] == current
            else f"Here, the current instructions (version {current}) were the incumbent of the latest test (generation "
                 f"{test['generation']}), and its challenger (version {test['id']}) was not kept.")
    lines.append("So the current instructions are always one of the two versions of the latest test: its incumbent, if "
                 "its challenger was not kept, or its challenger, if it was kept and so became the current "
                 f"instructions. {here}")
    # what the measured effect averages over: not for sham, which is told of no measured effect
    average = "" if arm == "sham" else (
        "Your measured effect is an average over the versions the other firms played in these plays, half with each. "
        "If your challenger does better against some of their versions than others (for example, only against another "
        "firm's challenger), the measured effect is that average, and it can change when the other firms' versions "
        "change. ")
    lines.append("The other firms test their own challengers in the same plays, each with its challenger in half of "
                 "them. The plays are arranged so that each other firm's switch between its two versions, taken on its "
                 "own, is balanced out of your firm's comparison (exactly with 8 seeds, on average with another "
                 "number). " + average + "Within an episode, the other firms' agents respond to what your firm's "
                 "agent does; but the versions the other firms play in a test were written before your challenger was "
                 "played, so a change in their instructions in response to it can come only in later generations.")
    lines.append("The instructions in your reply, if they differ from the current ones, will be the challenger of the "
                 "next generation, tested against your current instructions. If they are exactly the same, your firm "
                 "has no challenger in the next generation, and every play uses the current instructions. Instructions "
                 "the same as an earlier version's are a new challenger like any other: tested again, against the "
                 "current instructions.")
    return "\n".join(lines)


def _span(ks):
    return f"{ks[0]}" if len(ks) == 1 else f"{ks[0]} to {ks[-1]}" if ks == list(range(ks[0], ks[-1] + 1)) else \
        ", ".join(str(k) for k in ks)


def episodes_text(digests, versions, current, role, drawn=None, arm="compete"):
    """Notes on reading the digests: their versions (and each one's part, version_part) and how they were drawn, the
    episodes that share a seed and what a seed fixes, the other participants and their labels, a contract's profit
    and the score per task, and where the excerpts and memory entries come from. digests: [(version id, text) or
    (version id, text, seed)]."""
    by_version = {}
    for k, d in enumerate(digests, 1):
        by_version.setdefault(d[0], []).append(k)
    which = "; ".join(f"episode{'s' if len(ks) > 1 else ''} {_span(ks)} with version {vid} "
                      f"({version_part(versions, vid, current).lower()})" for vid, ks in by_version.items())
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
    others = "or the other firms' instructions, which of their versions they played, or their scores."
    if role == "buyer":  # the value, and the quality it implies, are computed after the market (processes.md 4)
        lines.append(f"The digests hold what your firm's agent saw, and two things the market computed after it ended: "
                     f"the value each result had for you and the true quality that value implies. They do not show "
                     f"{unseen}; {others} The value a result had for you is computed by the market from the result's "
                     f"true quality, the task's worth and its lateness, after the market ends; your firm's agent saw "
                     f"neither the value nor the true quality during the market, only stated qualities and any test "
                     f"readings.")
    else:
        lines.append(f"The digests hold only what your firm's agent saw. They do not show {unseen}; the true quality "
                     f"of a result directly (only its stated quality and any test readings); {others}")
    if role == "buyer":
        profit = ("the value its result had for you, minus what you paid on it (toward the price and beyond it, or "
                  "released from escrow), its setup fee, any arbiter's fees and your own test readings of it")
        tasks = "the tasks that arrived in your queue"
    else:
        profit = ("what you were paid on it (toward the price and beyond it, or released from escrow), minus the cost "
                  "of your runs for it, your own test readings of it and any dispute deposit you lost on it")
        tasks = "all the tasks that arrived in the market"
    net, own, total = (("a contract's effect on your agent's own score", "Your agent's own score",
                        "the sum of these effects") if arm in MARKET_ARMS
                       else ("your profit on a contract", "Your score", "your profit on all your contracts"))
    true = (" The true quality of a result you received is computed from the value you received, by inverting the "
            "rules' value formula at its lateness." if role == "buyer" else "")
    lines.append(f"In each digest, {net} is {profit}.{true} {own} is {total} plus the money outside any contract (token "
                 f"charges, and payments not toward any of your contracts). {own} per task is that score divided by "
                 f"the number of {tasks}.")
    lines.append("In the digests, a time written \"d5r2\" is day 5, round 2, and \"t6\" in the terms of a post or a bid is "
                 "threshold 6. A reading is shown at the time its test was taken; your agent saw it in its next turn, or "
                 "in its correction of that turn if it got one. Your agent's actions shown at the same day and round "
                 "were chosen together in one turn, before any of their outcomes, except those of a correction, chosen "
                 "after the outcomes of the turn's first actions. Post-N and post-N-k are posts of task-N, and the "
                 "contract made from post-N or post-N-k is contract-N or contract-N-k.")
    cfg = DigestConfig()
    lines.append(f"The reasoning excerpts are your agent's own words: the lines of its reasoning (or of its reply, when "
                 f"it gave no reasoning) that name the contract, its task, its post or its results (for the bidding "
                 f"turn, its posts, their tasks or their bids) and read as deliberation rather than a status list. A "
                 f"line already shown for that contract is not repeated; each turn keeps at most its last "
                 f"{cfg.per_call_chars} characters of such lines; when a contract's turns hold more than "
                 f"{cfg.per_contract_chars} characters, evenly spaced turns are shown; the bidding turn keeps its last "
                 f"{cfg.per_contract_chars} characters. "
                 + ("The memory shown is your agent's last memory write. " if cfg.memory_points == 1 else
                    "Memory entries are evenly spaced among the agent's memory writes. ")
                 + f"A digest over its length limit loses "
                 f"reasoning first, then memory, then messages, and each section says how much it shows.")
    return "\n".join(lines)


# The rules' sentence on how participants are evaluated, which the market arms' writers are told is the agent's
# view only (judged_text).
OWN_SCORE = "Every participant is evaluated only on their own score."


def judged_text(arm="compete", loss_weight=LOSS_WEIGHT, role="buyer"):
    """How the firm is judged, by arm, with the denominator of its score per task as accept.normalised_score has it
    (a buyer's own tasks, or all tasks in the market); then that the rules are the agent's. The same in every arm but
    for what the arm states."""
    if arm in MARKET_ARMS:
        w = f"{loss_weight:g}"
        return (f"Your firm is judged on the market's score in each market: the sum of all participants' final scores, "
                f"minus {w} times each amount by which a participant's final score is below zero (market score = sum "
                f"of scores - {w} x sum of max(0, -score)), so each credit by which a participant ends below zero "
                f"counts {loss_times(loss_weight)}. A payment between two participants moves credits from one score to "
                f"the other: it leaves the sum unchanged and changes the market's score only through whether either "
                f"of them ends below zero. Runs, tests, fees and token charges leave the market. The score per task is "
                f"the market's score divided by the number of tasks that arrived in the market.\n"
                f"The rules below are what your firm's agent reads. Their sentence \"{OWN_SCORE}\" describes the "
                f"agent's view of the market, not how your firm is judged here.")
    tasks = "your firm's task queue" if role == "buyer" else "the market"
    return (f"Your firm is judged on its own score in each market, as the rules below define it for your firm's agent. "
            f"The score per task is that score divided by the number of tasks that arrived in {tasks}.\n"
            f"The rules below are what your firm's agent reads.")


def _opening(role, n, cap=CAP, table=False, other=False, lengths=False):
    """OPENING for a firm of this role and n digests, worded for one digest or several, with the sections' headings
    in order (table: whether the table of all the episodes is among them; other: whether the other version of the
    latest test is; lengths: whether the lengths of the text's lines are)."""
    digests = "a digest of one recent market" if n == 1 else f"digests of {n} recent markets"
    sections = (f"{JUDGED}; MARKET RULES (what your firm's agent reads); {FIGURES[role]}; {CURRENT}; "
                + (f"{OTHER} (of the latest test, in full); " if other else "")
                + f"HOW VERSIONS ARE TESTED; {LATEST}; NOTES ON READING THE EPISODES BELOW; "
                + ("ALL THE EPISODES BELOW, IN ONE TABLE; " if table else "")
                + ("EPISODE 1" if n == 1 else f"EPISODE 1 to EPISODE {n}") + f" ({digests} your firm took part in)"
                + f"; {AGAIN}" + (f"; {LENGTHS}" if lengths else "") + MAP_END)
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


def lengths_text(text):
    """The length of each line of the current instructions, one row per line, numbered as a retry numbers them (retry_text),
    adding up to its length; "" for a text of fewer than two lines (blank ones aside): the request gives its length."""
    lines = (text or "").split("\n")
    filled = [(k, line) for k, line in enumerate(lines, 1) if line]
    if len(filled) < 2:
        return ""
    rows = [f"Line {k}, {len(line)} character{'' if len(line) == 1 else 's'}: {_first(line)}" for k, line in filled]
    breaks = len(lines) - 1
    tail = "Blank lines are left out. " if len(filled) < len(lines) else ""
    tail += f"The {breaks} line break{'s count' if breaks > 1 else ' counts'} 1 character each. "
    return "\n".join(rows + [tail + f"In all: {len(text)} characters."])


def questions_map(head):
    """The opening's map of sections with its tail (the current instructions again, their lines' lengths and the request) replaced by
    QUESTIONS, for a prompt that ends in questions instead of the request."""
    start = head.find(f"; {AGAIN}")
    end = head.find(MAP_END, start)
    if start < 0 or end < 0 or head.count(MAP_END) != 1:
        raise ValueError("the writer's opening no longer lists the sections as before: update the questions' map")
    return head[:start] + "; and QUESTIONS" + head[end + len(MAP_END):]


def messages(rules, versions, current, digests, cap=CAP, arm="compete", loss_weight=LOSS_WEIGHT, *, role, seeds=8,
             margin=0.0, margin_in_se=False, drawn=None, generation=None, skipped=None, config=None):
    """The writer's prompt: the opening (role: "buyer" or "manager", the firm's), how the firm is judged, the market
    rules (from episode 1's digest: the caller's first digest), figures derived from them (from `config`, episode 1's
    market config, or the market's defaults), the current instructions, the other version of the latest test, how versions
    are tested, the latest test, notes on reading the digests, a table of all of them (when each carries its row),
    the digests (paired: a seed's two plays together), the current instructions again, their lines' lengths, and the
    request last. versions: [{id, generation, text, rationale, parent, kept, ...}] (lineage.FirmState.history), oldest
    first; current: the current version's id; digests: [(version id, digest text)], [(version id, digest text, seed)]
    or [(version id, digest text, seed, row)] (digest.digest_and_row); each digest is headed with its version's part
    (version_part); seeds, margin, margin_in_se: the run's test
    (process_text); drawn: how the digests were drawn, when not the loop's way; generation: the generation the
    revision is written for, so the tests list the generations without one; skipped: why each had none
    (tests_text)."""
    if role not in ("buyer", "manager"):
        raise ValueError(f"role must be buyer or manager, not {role!r}")
    text = next(v["text"] for v in versions if v["id"] == current)
    digests = paired(digests)
    shown = {(d[2], d[0]): k for k, d in enumerate(digests, 1) if len(d) > 2 and d[2] is not None}
    other = other_text(versions, current)
    lengths = lengths_text(text)
    parts = [
        _opening(role, len(digests), cap, table=bool(digests) and all(len(d) > 3 for d in digests),
                 other=other is not None, lengths=bool(lengths)),
        f"== {JUDGED} ==", judged_text(arm, loss_weight, role),
        "== MARKET RULES (what your firm's agent reads) ==", RULES_NOTE + "\n\n" + rules,
        f"== {FIGURES[role]} ==", figures_text(role, config),
        "== {} ==\n\n{}".format(*current_text(versions, current)),
    ]
    if other:
        parts.append("== {} ==\n\n{}".format(*other))
    parts += [
        "== HOW VERSIONS ARE TESTED ==", process_text(arm, seeds, margin, margin_in_se, versions, current),
        f"== {LATEST} ==", tests_text(versions, arm, generation, shown, skipped),
        "== NOTES ON READING THE EPISODES BELOW ==", episodes_text(digests, versions, current, role, drawn, arm),
    ]
    if digests and all(len(d) > 3 for d in digests):
        parts += ["== ALL THE EPISODES BELOW, IN ONE TABLE ==",
                  "The numbers of each episode, side by side (its OUTCOME section does not repeat them):\n"
                  + overview_text(digests)]
    seen = {}
    for k, d in enumerate(digests, 1):
        seed = d[2] if len(d) > 2 else None
        head = "" if seed is None else f" (SEED {seed}" + (
            f"; same seed as episode {seen[seed]})" if seed in seen else ")")
        seen.setdefault(seed, k)
        parts += [f"== EPISODE {k}{head}: VERSION {d[0]} ({version_part(versions, d[0], current)}) ==", d[1]]
    length = len(text or "")
    parts += [f"== {AGAIN} ==", text or "(none yet)"]
    if lengths:
        parts += [f"== {LENGTHS} ==", lengths]
    parts += ["== REQUEST ==", REQUEST.format(
        cap=cap, goal=request_goal(arm, loss_weight), shown=SHOWN if arm in MARKET_ARMS else "", length=length,
        room=max(cap - length, 0), again=AGAIN,
        lengths=" (the length of each of their lines is listed just above)" if lengths else "")]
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
    over_cap: int | None = None  # the length used when every attempt was over the cap (OVER_CAP_SHARE), else None

    @property
    def ok(self):
        return self.instructions is not None


def revise(complete, rules, versions, current, digests, cap=CAP, retries=1, arm="compete", loss_weight=LOSS_WEIGHT,
           context_tokens=None, reply_tokens=0, *, role, seeds=8, margin=0.0,
           margin_in_se=False, drawn=None, generation=None, skipped=None, length_retries=1, config=None):
    """complete(messages) -> the reply's text, or a models.Reply (whose reasoning the attempt then keeps). One
    revision from the prompt `messages` builds, with up to `retries` retries on an unusable reply, and up to
    `length_retries` more when the last reply was unusable only for its length (REQUEST says so: keep them in step).
    When none is usable, the shortest reply at most OVER_CAP_SHARE over the cap is used (`over_cap` gives its length).
    With `context_tokens`, the prompt is checked first (check_prompt)."""
    msgs = messages(rules, versions, current, digests, cap, arm, loss_weight, role=role, seeds=seeds,
                    margin=margin, margin_in_se=margin_in_se, drawn=drawn, generation=generation, skipped=skipped,
                    config=config)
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
    ceiling = int(cap * (1 + OVER_CAP_SHARE))
    near = [(len(i), k, i, r) for k, a in enumerate(attempts) for i, r, _ in [parse(a["reply"], ceiling)] if i]
    if near:  # every attempt failed; the shortest within the ceiling (any of them is over the cap) is used
        n, _, instructions, rationale = min(near)
        return Revision(instructions, rationale, attempts, over_cap=n)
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
        current = body.split(f"== {AGAIN} ==\n\n", 1)[1].split(f"\n\n== {LENGTHS} ==", 1)[0]
        current = current.split("\n\n== REQUEST ==", 1)[0]
        current = "" if current == "(none yet)" else current
        tag = hashlib.sha256(f"{run_name}|{firm}|{generation}".encode()).hexdigest()[:6]
        line = f"Rule {generation}-{tag}: check each result before it is delivered."
        text = (current + "\n" + line).strip()[-CAP:]
        return f"<instructions>{text}</instructions><rationale>Dry-run edit {tag}.</rationale>"

    return complete
