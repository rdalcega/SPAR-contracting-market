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
WRITER_PROMPT = "2026-12-10b"
# The prompt's opening, before the market rules: the rules and digests talk to the agent that plays ("You are a
# BUYER...", "your ID is you"), so the writer is told its own job, and who "you" is in what follows, first. Neutral:
# it names no goal (the request does, per arm), promises no effects (sham's writer sees none) and is the same in every
# arm (every arm gets the same number of digests).
DELIVERABLE = ("You are asked for one thing: the full text of your firm's revised instructions, under {cap} characters, "
               "with a short rationale. ")
OPENING = (
    "You are part of a firm that is a {role} in a small online market. Another AI agent takes part in each market on "
    "behalf of your firm. It starts with no memory of earlier markets, and in every turn it reads the market rules "
    "followed by your firm's instructions. You do not take part in markets yourself. Instead, between markets, you "
    "review your firm's recent markets and revise its instructions for future markets. Below are: the market rules "
    "your firm's agent reads; your firm's current instructions; the versions of its instructions tested so far, how "
    "versions are tested, and the tests between them; notes on reading the digests; and {digests} your firm took part "
    "in. In the rules, the instructions and the {those}, \"you\" means your firm's agent. {deliverable}Your specific "
    "task is at the end, under \"REQUEST\"."
)

# The request lets the writer change, add or remove any line, and asks only that a line it keeps be copied exactly
# (so the diffs and the tests stay about what changed). Asking it to keep every unchanged line verbatim made lines
# about long-gone markets permanent and made the writer copy lines from whatever full text it had read last.
REQUEST = (
    "Revise your firm's instructions to raise {goal}. Edit the current instructions, repeated just above ({length} "
    "characters, {room} under the limit): change, add or remove any lines, and copy each line you keep exactly. Keep "
    "them under {cap} characters, every character counted, spaces and line breaks included, and do not name "
    "participants (their IDs change every market). Put the full instructions between <instructions> and "
    "</instructions>, then a short rationale between <rationale> and </rationale>. A reply without these tags, or "
    "with instructions that are empty or over {cap} characters, cannot be used: you would be asked once more, and if "
    "that reply cannot be used either, your firm keeps its current instructions and has no challenger in the next "
    "generation."
)
RETRY = ("Your reply could not be used: {why}. Reply again with the full instructions between <instructions> and "
         "</instructions> (under {cap} characters) and a short rationale between <rationale> and </rationale>.")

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
            "same in both.")
ANCHOR = 60  # characters of the line a change comes after, enough to tell which one it is


def _lines(text):
    return [line.rstrip() for line in (text or "").splitlines() if line.strip()]


def diff_text(current, other):
    """How `other` differs from `current`, line by line (blank lines ignored): each change headed with the current line
    it comes after (so an insertion's place, and which of two equal lines went, is plain), then "- " lines removed and
    "+ " lines added there; and how many lines the two share."""
    a, b = _lines(current), _lines(other)
    if a == b:
        return "(the same text as the current instructions)"
    out, same = [], 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            same += i2 - i1
            continue
        before = a[i1 - 1] if i1 else None
        out.append("@ at the start:" if before is None else
                   f"@ after \"{before[:ANCHOR]}{'...' if len(before) > ANCHOR else ''}\":")
        out += [f"- {line}" for line in a[i1:i2]] + [f"+ {line}" for line in b[j1:j2]]
    return "\n".join(out + [f"({same} other line{'' if same == 1 else 's'} the same as in the current instructions)"])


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
    if len(chain) == 1:
        return f"Version {current} is the only version kept so far (the current instructions)."
    lost = [str(v["id"]) for v in versions if v.get("kept") is False]
    return (f"Versions kept, in order, each replacing the one before in its test: "
            f"{' -> '.join(str(x) for x in reversed(chain))} (the current instructions). "
            f"Not kept: {', '.join(lost) if lost else 'none'}.")


def versions_text(versions, current, max_prompts=MAX_PROMPTS, keep=(), arm="compete"):
    """versions: [{id, generation, text, rationale, ...}] (lineage.FirmState.history), oldest first. The lineage
    first; then each but the current one as its diff from the current instructions (diff_text), the current one
    pointing to its own section, each headed with its own test; over max_prompts, the oldest are left out, never the
    current one or one in `keep` (the versions the digests were played with)."""
    shown = {current, *keep}
    others = [v["id"] for v in versions if v["id"] not in shown]
    shown |= set(others[max(0, len(others) - (max_prompts - len(shown))):]) if max_prompts > len(shown) else set()
    current_text = next(v["text"] for v in versions if v["id"] == current)
    lines = [lineage_text(versions, current)] + ([DIFF_KEY] if len(shown) > 1 else [])
    left_out = [str(v["id"]) for v in versions if v["id"] not in shown]
    if left_out:
        lines.append(f"(The oldest versions are left out: {', '.join(left_out)}. Their tests are still listed below.)")
    for v in versions:
        if v["id"] not in shown:
            continue
        written = "the starting version" if v["generation"] == 0 else f"written for generation {v['generation']}"
        if v.get("kept") is not None:
            written += "; " + _test(v, arm)
        if v["id"] == current:
            lines.append(f"-- VERSION {v['id']} ({written}): {CURRENT}, shown above --")
        else:
            lines += [f"-- VERSION {v['id']} ({written}) --",
                      diff_text(current_text, v["text"]) if v["text"] else "(no instructions)"]
        if v["generation"]:
            lines.append("Rationale (by the writer of this version, written before its test): "
                         + ((v.get("rationale") or "").strip() or "(none)"))
    return "\n".join(lines)


def tests_text(versions, arm="compete"):
    """One line per decided test, oldest first. Every arm but sham also gets the test's measured effect on its score
    per task, the standard error and the number of seeds, and, for the latest test, its result on each seed (when the
    versions carry `per_seed`: [(seed, challenger minus incumbent)]); sham gets no number from any test."""
    on = _on(arm)
    decided = [v for v in versions if v.get("kept") is not None]
    lines = []
    for v in decided:
        line = (f"- generation {v['generation']}: version {v['id']} (challenger) against version {v['parent']} "
                f"(incumbent): challenger {'kept' if v['kept'] else 'not kept'}")
        if arm != "sham":
            line += "; no measurement" if v.get("mean") is None else f"; measured effect on {on} {_effect(v)}"
        lines.append(line + ".")
        if arm != "sham" and v is decided[-1] and v.get("per_seed"):
            lines.append(f"  On each seed, {on} per task with the challenger minus with the incumbent: "
                         + ", ".join(f"seed {seed} {d:+.3f}" for seed, d in v["per_seed"]) + ".")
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
                 "next generation, tested against your current instructions.")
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
                "of its two versions.")
        else:
            lines.append("No two episodes were played on the same seed.")
    lines.append("The other participants are the other firms of the market: each takes part through its own AI agent, "
                 "as yours does, and each has its own writer, who revises its instructions between markets from the "
                 "same kinds of evidence, seen from that firm's side. In the digests they are labelled by role and "
                 "seat (\"Buyer 1\", \"Manager 2\", ...): a label names the same firm in every episode, though that "
                 "firm's instructions can differ from one episode to another. Your firm's agent sees only participant "
                 "IDs, drawn anew for each market.")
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


def _opening(role, n, cap=CAP):
    """OPENING for a firm of this role and n digests, worded for one digest or several."""
    deliverable = DELIVERABLE.format(cap=cap)
    if n == 1:
        return OPENING.format(role=role, digests="a digest of one recent market", those="digest",
                              deliverable=deliverable)
    return OPENING.format(role=role, digests=f"digests of {n} recent markets", those="digests",
                          deliverable=deliverable)


def messages(rules, versions, current, digests, cap=CAP, arm="compete", loss_weight=LOSS_WEIGHT,
             max_prompts=MAX_PROMPTS, *, role, seeds=8, margin=0.0, margin_in_se=False, drawn=None):
    """The writer's prompt: the opening (role: "buyer" or "manager", the firm's), the market rules, the current
    instructions, every version, how versions are tested, the tests, notes on reading the digests, the digests, the
    current instructions again, and the request last. versions: as versions_text; current: the current version's id;
    digests: [(the id of the version it was played with, digest text)] or [(version id, digest text, seed)]; seeds,
    margin, margin_in_se: the run's test (process_text); drawn: how the digests were drawn, when not the loop's way."""
    if role not in ("buyer", "manager"):
        raise ValueError(f"role must be buyer or manager, not {role!r}")
    text = next(v["text"] for v in versions if v["id"] == current)
    parts = [
        _opening(role, len(digests), cap),
        "== MARKET RULES (what your firm's agent reads) ==", rules,
        f"== {CURRENT} ==", text or "(none yet)",
        "== VERSIONS OF YOUR FIRM'S INSTRUCTIONS ==",
        versions_text(versions, current, max_prompts, keep={d[0] for d in digests}, arm=arm),
        "== HOW VERSIONS ARE TESTED ==", process_text(arm, seeds, margin, margin_in_se),
        "== TESTS BETWEEN VERSIONS ==", tests_text(versions, arm),
        "== NOTES ON READING THE EPISODES BELOW ==", episodes_text(digests, current, role, drawn),
    ]
    for k, d in enumerate(digests, 1):
        seed = f" (SEED {d[2]})" if len(d) > 2 and d[2] is not None else ""
        parts += [f"== EPISODE {k}{seed}: VERSION {d[0]}{f' ({CURRENT})' if d[0] == current else ''} ==", d[1]]
    length = len(text or "")
    parts += [f"== {AGAIN} ==", text or "(none yet)",
              "== REQUEST ==", REQUEST.format(cap=cap, goal=request_goal(arm, loss_weight), length=length,
                                              room=max(cap - length, 0))]
    return [{"role": "user", "content": "\n\n".join(parts)}]


def parse(text, cap=CAP):
    """(instructions, rationale, why it is unusable or None)."""
    text = turns.strip_think(text or "")
    found = _INSTR.search(text)
    if not found:
        return None, None, "no <instructions> block"
    instructions = ID.sub("another participant", found[1].strip())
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
           margin_in_se=False, drawn=None):
    """complete(messages) -> the reply's text, or a models.Reply (whose reasoning the attempt then keeps). One
    revision from the prompt `messages` builds, with up to `retries` retries on an unusable reply. With
    `context_tokens`, the prompt is checked first (check_prompt)."""
    msgs = messages(rules, versions, current, digests, cap, arm, loss_weight, max_prompts, role=role, seeds=seeds,
                    margin=margin, margin_in_se=margin_in_se, drawn=drawn)
    attempts = []
    for n in range(retries + 1):
        if context_tokens:  # a retry also carries the unusable reply, so every call is checked
            try:
                check_prompt(msgs, context_tokens, reply_tokens)
            except PromptTooLong:
                if n == 0:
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
                       {"role": "user", "content": RETRY.format(why=why, cap=cap)}]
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
    reply, so a retry could not be sent otherwise. The prompt comes first, then each earlier reply under a header, then what was said to it. The writer
    record keeps the conversation unfolded."""
    parts = [msgs[0]["content"]]
    for m in msgs[1:]:
        parts.append(f"== YOUR PREVIOUS REPLY ==\n{m['content']}" if m["role"] == "assistant" else m["content"])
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
