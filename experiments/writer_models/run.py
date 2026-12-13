"""Writer models experiment (2026-12-10): this branch's writer prompt, rebuilt for recorded writer turns of the Haiku
compete run (r70), sent to Haiku 5.5, Sonnet 5.5 and Opus 5.5; a Fable 5.2 judge compares their revisions and writes
its own; each writer is then shown the judge's reply and asked what it thinks of it and how it would change the
writer's prompt, and so is a new Fable session. Two side studies on the same prompts: whether Haiku can tell which
version each digest belongs to (probe), Haiku with only the two versions whose digests are shown (variant), and
whether Haiku reads the firm's contracts better with the table of them (contracts, 2026-12-11), and Haiku with the
other version of the latest test shown in full instead of as a diff (other, 2026-12-11, layout 2026-12-11e).

    uv run python -m experiments.writer_models.run main RUN_DIR OUT_DIR --cost-cap USD [--parallel 2] [--build-only]
    uv run python -m experiments.writer_models.run probe RUN_DIR OUT_DIR --cost-cap USD [--samples 2]
    uv run python -m experiments.writer_models.run variant RUN_DIR OUT_DIR --cost-cap USD [--samples 2]
    uv run python -m experiments.writer_models.run contracts RUN_DIR OUT_DIR --cost-cap USD [--samples 2]
    uv run python -m experiments.writer_models.run pairs RUN_DIR OUT_DIR --variant-dir DIR --cost-cap USD
    uv run python -m experiments.writer_models.run other RUN_DIR OUT_DIR --cost-cap USD --samples 3 [--build-only]
    uv run python -m experiments.writer_models.run score_other RUN_DIR OUT_DIR --cost-cap USD

Cases: two per firm, one from generations 4 to 13 and one from 14 on, drawn with a fixed seed among the turns whose
digests come from two versions (the current one and the other one of the latest test). Each prompt is rebuilt with the
code at hand from the run's state (the versions written before that generation) and the episodes the recorded turn's
digests were drawn from (build): round 1 ran with the code of commit 70b97a4, round 2 (2026-12-10) with the 13 changes
to the prompt and digests that followed it. The market rules and the current instructions must match the recorded
prompt's, or the case is refused. Every model runs through
Claude Code (as r70's writer did), the writers at medium effort with one retry on an unusable reply, as the loop
gives; Fable at high effort. The judge sees the revisions blind, labelled X, Y and Z in a fixed random order per
case. Each reply is kept in OUT_DIR/<firm>_g<gen>/<stage>.json as soon as it comes back, with the hash of its prompt
and model, so a rerun sends only what is missing and refuses a kept reply to any other prompt.
"""

import argparse
import copy
import glob
import json
import os
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor

import yaml

from experiments.writer_layout.analyze import measure
from experiments.writer_layout.simulate import attempt, fingerprint, sections
from learning import design, lineage
from learning.anonymize import Anonymizer
from learning.digest import DigestConfig, _f, _when, digest_and_row
from learning.firm import contract_profit, firm_data
from learning.episodes import RunTracker
from learning.logs import load_episode
from learning.accept import normalised_score
from learning.loop import _assignment, _writer_llm
from learning.episodes import episode_folder
from learning.objective import request_goal
from learning.writer import (AGAIN, CAP, CURRENT, LENGTHS, OTHER, WRITER_PROMPT, other_text, questions_map, paired, version_role, retry_text, diff_text, messages,
                            model_writer, rationale_text, rules_text)
from market import models

SEED = 20261210
PRICES = {"claude-haiku-5-5": (0.10, 0.50), "claude-sonnet-5-5": (2.0, 10.0), "claude-opus-5-5": (4.0, 20.0),
          "claude-fable-5-2": (8.0, 40.0)}  # list prices per million tokens: notional, for the cost cap only


def spec(model, effort):
    """128000, the models' output limit: 32000 cut a Fable judge off mid-reply (2026-12-13). Results kept under the
    old 32000 answer another spec, so a rerun of those experiments needs a new OUT_DIR."""
    return {"provider": "claude_code", "model": model, "price_in_per_m": PRICES[model][0],
            "price_out_per_m": PRICES[model][1], "temperature": None, "max_tokens": 128000,
            "extra_body": {"reasoning": {"effort": effort}}}


WRITERS = {"haiku": spec("claude-haiku-5-5", "medium"), "sonnet": spec("claude-sonnet-5-5", "medium"),
           "opus": spec("claude-opus-5-5", "medium")}
FABLE = spec("claude-fable-5-2", "high")
START, END = "<<<<< WRITER PROMPT START >>>>>", "<<<<< WRITER PROMPT END >>>>>"
EPISODE = re.compile(r"== EPISODE (\d+)(?: \(SEED \d+(?:; same seed as episode \d+)?\))?: VERSION (\d+)"
                     r"(?: \((YOUR FIRM'S CURRENT INSTRUCTIONS)(?:: [A-Z ,]+)?\)| \([A-Z' ,:]+\))? ==")

JUDGE_TASK = """You are not the writer. Everything between the WRITER PROMPT markers above is the prompt that three AI \
writers each received, word for word. Each wrote one revision of the firm's instructions, shown under REVISION X, Y \
and Z: the full instructions, how they differ from the current instructions (in this notation: a change starts with \"@\" and the line of the current instructions it comes after; then a line starting \"- \" is in the current instructions only, and a line starting \"+ \" is in the revision only; every other line is the same in both, blank lines and spaces at line ends aside) and the writer's rationale.

Your task, as a judge:
1. Compare and contrast the three revisions. For each, say what it changes, how well its changes follow from the \
evidence in the prompt (the market rules, the versions and their rationales, the tests between versions, the episode \
digests), what it gets right, and what it gets wrong or leaves out. Then rank the three by how much you expect each \
to raise {goal} if played, best first.
2. Write the instruction set you judge best for this firm, given all the data in the prompt. You may build on any \
revision or version, or on none. It must meet the writers' requirements: at most {cap} characters, and no participant \
named (their IDs change every market).

Reply with your comparison between <comparison> and </comparison>, the three labels ranked best first between \
<ranking> and </ranking> (for example <ranking>Y, X, Z</ranking>), your instruction set between <instructions> and \
</instructions>, and a short rationale for it between <rationale> and </rationale>."""

CHANGES = """The writer's prompt ({which}) will be revised so that writers, models like you or other models, are more \
likely to write better instructions. How would you change it? Each change must be informational or organizational \
only: which information the prompt gives and how much of it, in what order, under what headings and labels, and in \
what format. And each must be neutral about the instructions: it must not tell, ask or hint to the writer what kind \
of instructions to write. No preferred strategies, contents, styles, lengths or types of instructions, and no advice \
about the market or how to play in it. Number your changes and, for each, say exactly what to change in the prompt \
and why it would help a writer write better instructions."""

# Round 3 (--focus small): the same question, aimed at the writers the loop is for, with what is known of them (from
# the DeepSeek pilot 6 and pilot 8 rerun writer records, the Haiku compete run r70 and rounds 1 and 2; no DeepSeek
# call was made for it).
SMALL = """The writer the loop is ultimately for is DeepSeek V4.1 Flash, a smaller and cheaper model than the ones \
in this study; it reasons before it replies, at temperature 0.8. Claude Haiku 5.5 stands in for it here. This time, \
propose only changes that would specifically help writers like these two write better instructions. What is known \
of them as writers, from earlier runs:
- Both miss the length limit by counting characters by hand. Haiku's first reply was over the limit in 41% of its \
turns in one run (by a median of 76 characters); DeepSeek estimated "Each line ~120-180 chars. 18 lines ~2700" and \
wrote 3251, and its replies over the limit came with its longest reasoning.
- Haiku copied lines from versions that had lost their tests (30% of its new lines with an earlier layout, fewer since \
other versions are shown as differences), resubmitted versions already tested and not kept, and made edits that \
change little. DeepSeek reworded lines it meant to keep.
- Haiku's rationales sometimes describe the current instructions or its own edit wrongly, and it asked for \
information the prompt already gave, which suggests it loses track of parts of a long prompt.
- Haiku seldom works numbers out from the rules and the digests. DeepSeek's reasoning quotes the digests' numbers \
accurately (it answered 160 of 160 lookup questions about digests correctly, in prompts of about 130,000 tokens), but \
its rationales seldom use them.
- Both do less multi-step reasoning over a long prompt than larger models.
If you are one of these models, say also what in this prompt you found hard to use.

"""

FOLLOWUP = """== FOLLOW-UP ==

Your reply above is one of three revisions of these instructions, each written by a different AI model from the same \
prompt, the one you received. The three are shown below, labelled X, Y and Z; yours is {label}. A judge, another AI \
model, then read that same prompt and the three revisions, compared them and wrote the instruction set it judges \
best. Its full reply follows the revisions.

{revisions}

<<<<< JUDGE'S REPLY START >>>>>
{judge}
<<<<< JUDGE'S REPLY END >>>>>

Please answer two questions.

1. What do you think of the judge's judgement and of its ideas, the instruction set it wrote included? Say where you \
agree and where you disagree, and why, from the evidence in the prompt.

2. {changes}

Reply with your answer to 1 between <opinion> and </opinion>, then your answer to 2 between <prompt_changes> and \
</prompt_changes>."""

REVIEW = """Below are: a prompt that three AI writers each received, between the WRITER PROMPT markers; the three \
revisions they wrote, labelled X, Y and Z; and the reply of a judge, another AI model, who read the same prompt and \
the three revisions, compared them and wrote the instruction set it judges best. Your task is at the end, under YOUR \
TASK.

{start}

{prompt}

{end}

{revisions}

<<<<< JUDGE'S REPLY START >>>>>
{judge}
<<<<< JUDGE'S REPLY END >>>>>

== YOUR TASK ==

{changes}

Reply with your changes between <prompt_changes> and </prompt_changes>."""


class Calls:
    """Model calls kept on disk: call() sends one only if no reply to this very prompt is kept yet."""

    def __init__(self, run_spec, cost_cap, out):
        self.llm, self.out = _writer_llm(run_spec), out
        self.tracker = RunTracker(cost_cap, os.path.join(out, "spend.json"))
        self.writers = {}

    def complete(self, model_spec):
        key = json.dumps(model_spec, sort_keys=True)
        if key not in self.writers:
            self.writers[key] = model_writer(model_spec, self.llm, self.tracker)
        return self.writers[key]

    @staticmethod
    def kept(model_spec, msgs, path):
        """The result kept at path for msgs, None if none; raise if it answers another prompt or model."""
        if not os.path.exists(path):
            return None
        got = json.load(open(path, encoding="utf-8"))
        if got.get("prompt_sha") != fingerprint(msgs, model_spec):
            raise SystemExit(f"{path} answers another prompt or model than this code builds: use a new OUT_DIR, "
                             f"or remove it to send it again")
        return got

    def call(self, model_spec, msgs, path, revise, meta=None, read=lambda text: text):
        """The kept or new result for msgs at path (revise: the loop's revise with one retry, the instructions parsed
        from read(reply); else one reply), or None when the call failed (a rerun sends it again)."""
        sha = fingerprint(msgs, model_spec)
        got = self.kept(model_spec, msgs, path)
        if got is not None:
            return got
        try:
            complete = self.complete(model_spec)
            if revise:
                result = attempt(complete, msgs, read)
            else:
                reply = complete(msgs)
                text = reply.text if isinstance(reply, models.Reply) else reply
                result = {"reply": text}
        except Exception as e:
            print(f"{path}: {type(e).__name__}: {e}", file=sys.stderr)
            return None
        result = {"prompt_sha": sha, "model": model_spec["model"], **(meta or {}), **result}
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=1)
        os.replace(tmp, path)
        print(f"{os.path.relpath(path, self.out)}: {'ok' if result.get('ok', True) else 'unusable'} "
              f"(${self.tracker.total:.2f} so far)", file=sys.stderr)
        return result


def _folder(run_dir, folder):
    """A recorded episode folder, found under RUN_DIR when the recorded path (absolute, or relative to the directory
    the run was started from) is not there."""
    if os.path.isdir(folder):
        return folder
    m = re.search(r"(g\d{2}/[^/]+/seed_\d+)/?$", folder)
    moved = os.path.join(run_dir, m[1]) if m else folder
    if not os.path.isdir(moved):
        raise FileNotFoundError(f"episode folder {folder} not found, nor {moved}")
    return moved


def levels(spec, run_dir, firm, gen):
    """[(seed, score per task with the firm's challenger, with its incumbent)] of generation `gen`'s test, from its
    episodes and the run's balanced assignment, as accept.decide compares them."""
    seeds = design.train_seeds(spec["run"], gen, spec["seeds_per_generation"])
    assignment = _assignment(spec, gen, seeds)
    out = []
    for seed in sorted(seeds):
        by = {}
        for p in (0, 1):
            folder = _folder(run_dir, episode_folder(os.path.join(run_dir, f"g{gen:02d}"), seed, p))
            by[assignment[(seed, p)][firm]] = normalised_score(load_episode(folder), spec["arm"], *firm,
                                                               spec["loss_weight"])
        if None not in by.values() and set(by) == {"revision", "current"}:
            out.append([seed, by["revision"], by["current"]])
    return out


def build(state, run_dir, firm, g, contracts=False, other="diff"):
    """(None, messages, current id) for one case: the writer's prompt as the loop builds it now, from the run's state
    and the episodes the recorded turn's digests came from (with the probe's table of the firm's contracts when
    `contracts`; with the other version of the latest test in full instead of its diff when other="full", see
    full_other); refused when its market rules or current instructions differ from the recorded prompt's."""
    if other not in ("diff", "full"):
        raise ValueError(f"other must be diff or full, not {other!r}")
    if other == "full" and WRITER_PROMPT > DIFF_LAYOUT:
        raise SystemExit(DIFF_GONE)
    record = yaml.safe_load(open(os.path.join(run_dir, f"g{g:02d}", "writer", f"{firm}.yaml"), encoding="utf-8"))
    recorded = dict((h, b) for h, b in sections(record["attempts"][0]["messages"][0]["content"]) if h)
    spec, fs = state.spec, state.firms[firm]
    role, seat = firm.split("_")[0], int(firm.split("_")[1])
    current = next(d["version"] for d in record["digests_from"] if d["current"])
    eps = [(d["version"], load_episode(_folder(run_dir, folder))) for d in record["digests_from"]
           for folder in d["episodes"]]
    dcfg = DigestConfig(arm=spec["arm"], loss_weight=spec["loss_weight"])
    digests = [(vid, *digest_and_row(ep, ep.id_of(role, seat), dcfg)) for vid, ep in eps]
    digests = [(vid, text, ep.seed, row) for (vid, text, row), (_, ep) in zip(digests, eps)]
    rules = rules_text(eps[0][1], eps[0][1].id_of(role, seat))
    versions = [copy.deepcopy(v) for v in fs.versions if v.generation < g]
    latest = max((v for v in versions if v.kept is not None), key=lambda v: v.generation, default=None)
    if latest is not None and not latest.levels:  # r70 predates kept levels: rebuilt from the test's episodes
        latest.levels = levels(spec, run_dir, (role, seat), latest.generation)
    history = lineage.FirmState(versions=versions).history(
        lambda gen: design.train_seeds(spec["run"], gen, spec["seeds_per_generation"]))
    prompt = messages(rules, history, current, digests, cap=CAP, arm=spec["arm"], loss_weight=spec["loss_weight"],
                      role=role, seeds=spec["seeds_per_generation"],
                      margin=spec["margin"], margin_in_se=spec["margin_in_se"], generation=g,
                      config=eps[0][1].config)
    if contracts:  # the probe's table (T1, 2026-12-11c), dropped from the writer's prompt after it
        shown = paired([d + (contract_rows(ep, ep.id_of(role, seat)),) for d, (_, ep) in zip(digests, eps)])
        prompt = [{"role": "user", "content": with_contracts(prompt[0]["content"], [d[0] for d in shown],
                                                             [d[4] for d in shown], history, current)}]
    if other == "full":
        prompt = [{"role": "user", "content": full_other(prompt[0]["content"], history, current)}]
    rebuilt = dict((h, b) for h, b in sections(prompt[0]["content"]) if h)
    rules_head = "MARKET RULES (what your firm's agent reads)"
    if not (rebuilt.get(rules_head) or "").endswith(recorded.get(rules_head) or "\0"):
        raise ValueError(f"{firm} g{g}: the rebuilt prompt's section {rules_head!r} differs from the recorded one")
    def instructions(heads):  # from 2026-12-11e the heading names the version and the rationale follows the text
        body = next((b for h, b in heads.items() if h == CURRENT or h.startswith(CURRENT + ": ")), None)
        return None if body is None else body.split("\n\nRationale (by the writer of ")[0]  # its label changed in 2026-12-13a

    if not (instructions(rebuilt) or "").startswith(instructions(recorded) or "\0"):
        raise ValueError(f"{firm} g{g}: the rebuilt prompt's current instructions differ from the recorded ones")
    return None, prompt, current


def cases(state, run_dir):
    """Two (firm, generation) per firm, early and late, among turns whose digests come from two versions."""
    rng = random.Random(SEED)
    out = []
    for firm in sorted(state.firms):
        mixed = []
        for g in range(4, state.generation + 2):
            path = os.path.join(run_dir, f"g{g:02d}", "writer", f"{firm}.yaml")
            if os.path.exists(path) and len(yaml.safe_load(open(path, encoding="utf-8"))["digests_from"]) == 2:
                mixed.append(g)
        for lo, hi in ((4, 13), (14, 99)):
            pool = [g for g in mixed if lo <= g <= hi]
            if pool:
                out.append((firm, rng.choice(pool)))
            else:
                print(f"{firm}: no turn with two versions' digests in generations {lo} to {hi}", file=sys.stderr)
    return out


def episodes(text):
    """[(episode, version, is current, digest text)] of a writer prompt."""
    out = []
    for head, body in sections(text):
        m = EPISODE.fullmatch(f"== {head} ==") if head else None
        if m:
            out.append((int(m[1]), int(m[2]), bool(m[3]), body))
    return out


def again_text(text):
    """The text to edit as the prompt repeats it: the AGAIN section, without the line-lengths section that follows it
    since layout 2026-12-11e."""
    body = text.split(f"== {AGAIN} ==\n\n", 1)[1]
    return re.split(rf"\n\n== (?:REQUEST|{re.escape(LENGTHS)}) ==", body, maxsplit=1)[0]


def revisions_text(writes, labels, current_text):
    blocks = []
    for w, label in sorted(labels.items(), key=lambda kv: kv[1]):
        r = writes[w]
        if not r["ok"]:
            blocks.append(f"== REVISION {label} ==\n(This writer gave no usable revision.)")
            continue
        blocks.append(f"== REVISION {label} ==\nThe full instructions ({len(r['instructions'])} characters):\n"
                      f"<instructions>\n{r['instructions']}\n</instructions>\n\nHow they differ from the current "
                      f"instructions:\n{diff_text(current_text, r['instructions'])}\n\nThe writer's rationale: "
                      f"{r['rationale'] or '(none)'}")
    return "\n\n".join(blocks)


def judge_reply(judge):
    replies = [a["reply"] or "" for a in judge["attempts"]]
    if len(replies) == 1:
        return replies[0]
    return replies[0] + "\n\n(The instruction set above could not be used; asked again, the judge replied:)\n\n" + \
        replies[-1]


def conversation(prompt, result):
    """The writer's conversation as attempt() held it, its last reply included."""
    msgs = list(prompt)
    for a in result["attempts"][:-1]:
        msgs += [{"role": "assistant", "content": a["reply"] or ""},
                 {"role": "user", "content": retry_text(a["why"], a["reply"], CAP)}]
    return msgs + [{"role": "assistant", "content": result["attempts"][-1]["reply"] or ""}]


def run_case(calls, state, run_dir, out, firm, g, build_only, focus=None):
    key = f"{firm}_g{g:02d}"
    folder = os.path.join(out, key)
    os.makedirs(folder, exist_ok=True)
    _, prompt, current = build(state, run_dir, firm, g)
    text = prompt[0]["content"]
    current_text = again_text(text)
    labels = dict(zip(WRITERS, random.Random(f"{SEED}|{key}").sample("XYZ", 3)))
    meta = {"firm": firm, "generation": g, "current": current}
    other = next(v for _, v, _, _ in episodes(text) if v != current)
    for w in WRITERS:  # kept replies must answer this very prompt before the case record is rewritten
        calls.kept(WRITERS[w], prompt, os.path.join(folder, f"write_{w}.json"))
    json.dump({**meta, "other": other, "labels": labels, "prompt": prompt}, open(os.path.join(folder, "case.json"), "w"),
              indent=1)
    if build_only:
        return
    with ThreadPoolExecutor(len(WRITERS)) as pool:
        got = pool.map(lambda w: calls.call(WRITERS[w], prompt, os.path.join(folder, f"write_{w}.json"), True,
                                            {**meta, "writer": w, "label": labels[w]}), WRITERS)
        writes = dict(zip(WRITERS, got))
    if any(r is None for r in writes.values()):
        return
    revisions = revisions_text(writes, labels, current_text)
    goal = request_goal(state.spec["arm"], state.spec["loss_weight"])
    judge_msgs = [{"role": "user", "content": (
        "Below are: a prompt that three AI writers each received, between the WRITER PROMPT markers; the three "
        "revisions they wrote; and your task, at the end, under JUDGE'S TASK.\n\n"
        f"{START}\n\n{text}\n\n{END}\n\n{revisions}\n\n== JUDGE'S TASK ==\n\n"
        + JUDGE_TASK.format(goal=goal, cap=CAP))}]
    # the judge's own set is the block after its comparison, which may quote the revisions' tags
    judge = calls.call(FABLE, judge_msgs, os.path.join(folder, "judge.json"), True, {**meta, "labels": labels},
                       read=lambda reply: reply.split("</comparison>", 1)[-1])
    if judge is None:
        return
    jtext = judge_reply(judge)
    jobs = []
    for w in WRITERS:
        follow = FOLLOWUP.format(label=labels[w], revisions=revisions, judge=jtext,
                                 changes=(SMALL if focus == "small" else "")
                                 + CHANGES.format(which="the prompt you received, before your reply"))
        jobs.append((WRITERS[w], conversation(prompt, writes[w]) + [{"role": "user", "content": follow}],
                     os.path.join(folder, f"followup_{w}.json"), {**meta, "writer": w, "label": labels[w]}))
    review = REVIEW.format(start=START, prompt=text, end=END, revisions=revisions, judge=jtext,
                           changes=(SMALL if focus == "small" else "")
                           + CHANGES.format(which="the prompt between the WRITER PROMPT markers"))
    jobs.append((FABLE, [{"role": "user", "content": review}], os.path.join(folder, "fable_review.json"), meta))
    with ThreadPoolExecutor(len(jobs)) as pool:
        list(pool.map(lambda j: calls.call(j[0], j[1], j[2], False, j[3]), jobs))


# --- probe: can the writer tell which version each digest belongs to? ---

PROBE_HEAD = ("Answer from the prompt above. Put each answer between <answerN> and </answerN> tags (for example "
              "<answer1>7</answer1>), with nothing else in the tags but what each question asks for.")


def latest_test(state, firm, g, a, b):
    """The version record of the test between versions a and b, as known when generation g was written."""
    history = lineage.FirmState(versions=[v for v in state.firms[firm].versions if v.generation < g]).history()
    return next(v for v in reversed(history) if v.get("kept") is not None and {v["id"], v["parent"]} == {a, b})


def probe_questions(state, firm, g, text, current, rng):
    if "Your score: " not in text:
        raise SystemExit("the probe reads each digest's \"Your score:\" line, which layout 2026-12-13a dropped: run it "
                         "from commit d262873 (layout 2026-12-11e)")
    eps = episodes(text)
    score = {k: float(re.search(r"Your score: (-?\d+(?:\.\d+)?)", body)[1]) for k, _, _, body in eps}
    cur = [k for k, v, _, _ in eps if v == current]
    oth = [k for k, v, _, _ in eps if v != current]
    other = next(v for _, v, _, _ in eps if v != current)
    test = latest_test(state, firm, g, current, other)
    hi = max(score[k] for k in cur)
    lo = min(score[k] for k in oth)
    ko, kc = rng.choice(oth), rng.choice(cur)
    return [
        ("current", "Which version of your firm's instructions is the current one? Give its version number.",
         current),
        ("episode_other", f"Which version of your firm's instructions did your firm's agent follow in episode {ko}? "
                          "Give its version number.", other),
        ("episode_current", f"Which version of your firm's instructions did your firm's agent follow in episode "
                            f"{kc}? Give its version number.", current),
        ("which_other", "In which episodes did your firm's agent follow a version other than the current "
                        "instructions? Give the episode numbers, separated by commas.", sorted(oth)),
        ("challenger", "Your firm's agent followed two versions in these episodes. In the most recent test between "
                       "those two versions, which one was the challenger? Give its version number.", test["id"]),
        ("best_current", "Among the episodes in which your firm's agent followed the current instructions, in "
                         "which one did your firm get its highest score? Give the episode number.",
         sorted(k for k in cur if score[k] == hi)),
        ("worst_other", "Among the episodes in which your firm's agent followed the other version, in which one did "
                        "your firm get its lowest score? Give the episode number.",
         sorted(k for k in oth if score[k] == lo)),
    ]


def probe_messages(text, asked):
    head = text.split(f"== {AGAIN} ==")[0]
    pointer = 'Your specific task is at the end, under "REQUEST".'
    if head.count(pointer) != 1:
        raise ValueError("the writer's opening no longer points to the request")
    head = head.replace(pointer, 'Your specific task is at the end, under "QUESTIONS".')
    head = questions_map(head)
    lines = ["== QUESTIONS ==", PROBE_HEAD] + [f"{n}. {q}" for n, (_, q, _) in enumerate(asked, 1)]
    return [{"role": "user", "content": head + "\n".join(lines)}]


def labelled(text, state, firm, g, current):
    """The prompt with clearer digest labels: an index of the episodes before the first, each header naming the
    version's part in the latest test, and an end marker after each digest."""
    eps = episodes(text)
    other = next(v for _, v, _, _ in eps if v != current)
    test = latest_test(state, firm, g, current, other)
    kept = "kept" if test["kept"] else "not kept"
    part = {test["id"]: f"the challenger in the latest test, {kept}", test["parent"]: "the incumbent in the latest test"}
    name = {current: f"version {current}, {CURRENT.lower()}", other: f"version {other}"}
    n = len(eps)
    index = ["== THE EPISODES BELOW ==", f"{n} digests, one per episode. Each starts with a header naming the version "
             f"your firm's agent followed in it, and ends with an END OF EPISODE line."]
    for vid in (current, other):
        ks = [str(k) for k, v, _, _ in eps if v == vid]
        index.append(f"- Episodes {', '.join(ks)}: {name[vid]} ({part[vid]}).")
    for k, vid, is_cur, body in eps:
        head = re.search(rf"== EPISODE {k}(?: \(SEED \d+(?:; same seed as episode \d+)?\))?: VERSION {vid}"
                         rf"(?: \([A-Z' ,:]+\))? ==", text)[0]
        old = f"{head}\n\n{body}"
        new = (f"== EPISODE {k} OF {n}: {name[vid].upper()} ({part[vid].upper()}) ==\n\n{body}\n\n"
               f"== END OF EPISODE {k} ({name[vid].upper()}) ==")
        if text.count(old) != 1:
            raise ValueError(f"episode {k} is not found once")
        text = text.replace(old, new)
    first = text.index("\n\n== EPISODE 1 OF")
    return text[:first] + "\n\n" + "\n".join(index) + text[first:]


def answers(reply, n):
    got = {}
    for i in range(1, n + 1):
        m = re.search(rf"<answer{i}>(.*?)</answer{i}>", reply or "", re.S)
        got[i] = m[1].strip() if m else None
    return got


def score_answer(kind, given, truth):
    """Whether an answer is right: the set of episodes for which_other, any one of tied episodes for best_current
    and worst_other, else the one number."""
    if given is None:
        return False
    nums = [int(x) for x in re.findall(r"-?\d+", given)]
    if kind == "which_other":
        return sorted(set(nums)) == truth
    if isinstance(truth, list):
        return len(nums) == 1 and nums[0] in truth
    return len(nums) == 1 and nums[0] == truth


def run_probe(calls, state, run_dir, out, samples):
    haiku = WRITERS["haiku"]
    jobs = []
    for firm, g in cases(state, run_dir):
        _, prompt, current = build(state, run_dir, firm, g)
        text = prompt[0]["content"]
        asked = probe_questions(state, firm, g, text, current, random.Random(f"{SEED}|probe|{firm}|{g}"))
        for layout, body in (("now", text), ("labelled", labelled(text, state, firm, g, current))):
            msgs = probe_messages(body, asked)
            for s in range(samples):
                path = os.path.join(out, f"{firm}_g{g:02d}_{layout}_{s}.json")
                jobs.append((msgs, path, {"firm": firm, "generation": g, "layout": layout, "sample": s,
                                          "questions": asked}))

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda j: calls.call(haiku, j[0], j[1], False, j[2]), jobs))


# --- contracts: does Haiku read the firm's contracts better with the table of them? ---

CONTRACTS = "YOUR FIRM'S CONTRACTS IN THE EPISODES BELOW, IN ONE TABLE"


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


def with_contracts(text, vids, rows, versions, current):
    """The writer's prompt with the table of the firm's contracts (T1) after the table of all the episodes (or before
    the first episode), and listed in the opening's map. vids, rows: each shown episode's version and contract rows,
    in the prompt's order (paired)."""
    order = [int(m[2]) for m in EPISODE.finditer(text)]
    if order != list(vids):
        raise ValueError("the episodes of the prompt do not match the rows given")
    intro = ("One row per contract your firm was party to in the episodes below, episode by episode, in the order "
             "they were made, with the figures of that episode's CONTRACTS section. The version column gives the "
             "version of your firm's instructions its agent followed in that episode, and that version's part. The "
             "same contract ID can recur in different episodes.")
    flat = [(k, vid, r) for k, (vid, rs) in enumerate(zip(vids, rows), 1) for r in rs]
    if flat:
        keys = list(flat[0][2])
        lines = [" | ".join(["episode", "version"] + keys)]
        lines += [" | ".join([str(k), f"{vid} ({version_role(versions, vid, current)})"] + [r[key] for key in keys])
                  for k, vid, r in flat]
        table = intro + "\n" + "\n".join(lines)
    else:
        table = intro + "\n(none)"
    first = text.index("\n\n== EPISODE 1")
    text = text[:first] + f"\n\n== {CONTRACTS} ==\n\n{table}" + text[first:]
    at = "; EPISODE 1"
    if text.count(at) != 1:
        raise ValueError("the opening's map is not as expected")
    return text.replace(at, f"; {CONTRACTS}{at}", 1)



def table_rows(text):
    """The rows of the prompt's table of the firm's contracts: [{column: cell}], episode and version as numbers."""
    body = text.split(f"== {CONTRACTS} ==\n\n", 1)[1].split("\n\n== ", 1)[0].split("\n")[1:]
    if body == ["(none)"]:
        return []
    keys = body[0].split(" | ")
    rows = [dict(zip(keys, line.split(" | "))) for line in body[1:]]
    for r in rows:
        r["episode"], r["version"] = int(r["episode"]), int(r["version"].split(" ")[0])
    return rows


def contract_questions(text, current, rng):
    """Six questions on the firm's contracts, with their answers from the table (`text` holds it): a count, a sum, a
    lookup, a contract's version, the episode of the best contract, and a count of late results."""
    rows = table_rows(text)
    if not rows:
        return []
    profit = lambda r: float(r["your profit"])
    cur = [r for r in rows if r["version"] == current]
    oth = [r for r in rows if r["version"] != current]
    pick = rng.choice(rows)
    ids = [r["contract"] for r in rows]
    twice = [r for r in rows if ids.count(r["contract"]) > 1 and len({x["version"] for x in rows
                                                                        if x["contract"] == r["contract"]}) > 1]
    which = rng.choice(twice or rows)
    best = max(profit(r) for r in rows)
    return [
        ("count_current", "Over the episodes below in which your firm's agent followed the current instructions, how "
                          "many contracts was your firm party to? Give a number.", len(cur)),
        ("profit_other", "What was your firm's profit on contracts, summed over every contract of the episodes in "
                         "which its agent followed the other version? Give it to two decimals.",
         round(sum(profit(r) for r in oth), 2)),
        ("lookup", f"What was your firm's profit on {pick['contract']} in episode {pick['episode']}? Give it to two "
                   f"decimals.", profit(pick)),
        ("version_of", f"Which version of your firm's instructions did its agent follow in the episode in which "
                       f"{which['contract']} of episode {which['episode']} was made? Give its version number.",
         which["version"]),
        ("best_episode", "In which episode was your firm's single most profitable contract? Give the episode number.",
         sorted({r["episode"] for r in rows if profit(r) == best})),
        ("late", "How many of your firm's contracts in the episodes below had their result received one day or more "
                 "after the due day? Give a number.", sum(1 for r in rows if "late" in r["received"])),
    ]


def score_contract_answer(kind, given, truth):
    """Whether an answer is right: sums within 0.05 (they add rounded figures), lookups within 0.005, any one of tied
    episodes, else the one number."""
    if given is None:
        return False
    nums = re.findall(r"-?\d+(?:\.\d+)?", given.replace(",", ""))
    if len(nums) != 1:
        return False
    x = float(nums[0])
    if kind == "profit_other":
        return abs(x - truth) <= 0.05
    if kind == "lookup":
        return abs(x - truth) <= 0.005
    if isinstance(truth, list):
        return x in truth
    return x == truth


def run_contracts(calls, state, run_dir, out, samples):
    haiku = WRITERS["haiku"]
    jobs = []
    for firm, g in cases(state, run_dir):
        _, with_table, current = build(state, run_dir, firm, g, contracts=True)
        _, without, _ = build(state, run_dir, firm, g)
        asked = contract_questions(with_table[0]["content"], current, random.Random(f"{SEED}|contracts|{firm}|{g}"))
        if not asked:
            print(f"{firm} g{g}: no contracts, skipped", file=sys.stderr)
            continue
        for layout, prompt in (("table", with_table), ("now", without)):
            msgs = probe_messages(prompt[0]["content"], asked)
            for k in range(samples):
                path = os.path.join(out, f"{firm}_g{g:02d}_{layout}_{k}.json")
                jobs.append((msgs, path, {"firm": firm, "generation": g, "layout": layout, "sample": k,
                                          "questions": asked}))
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda j: calls.call(haiku, j[0], j[1], False, j[2]), jobs))
    score_contracts(out)


def score_contracts(out):
    """Per layout and per question kind: right answers of the kept replies; written to OUT_DIR/scores.json."""
    tally = {}
    for path in sorted(glob.glob(os.path.join(out, "*_g*_*_*.json"))):
        got = json.load(open(path))
        if "questions" not in got or got.get("reply") is None:
            continue
        given = answers(got["reply"], len(got["questions"]))
        for n, (kind, _, truth) in enumerate(got["questions"], 1):
            t = tally.setdefault(got["layout"], {}).setdefault(kind, [0, 0])
            t[0] += score_contract_answer(kind, given[n], truth)
            t[1] += 1
    json.dump(tally, open(os.path.join(out, "scores.json"), "w"), indent=1)
    for layout, kinds in tally.items():
        right, total = sum(v[0] for v in kinds.values()), sum(v[1] for v in kinds.values())
        print(f"{layout}: {right}/{total} right; " + ", ".join(f"{k} {v[0]}/{v[1]}" for k, v in kinds.items()))
    return tally


# --- variant: only the two versions whose digests are shown ---

def two_versions(text, state, firm, g, current):
    """The variant study (layouts up to 2026-12-11d): from 2026-12-11e the writer sees only the two versions of the
    latest test, so there is nothing left to cut."""
    raise SystemExit("the variant compared layouts up to 2026-12-11d; from 2026-12-11e the prompt shows only the two "
                     "versions of the latest test: run it with the code of commit 97d28c4")


def run_variant(calls, state, run_dir, out, samples):
    haiku = WRITERS["haiku"]
    jobs = []
    for firm, g in cases(state, run_dir):
        _, prompt, current = build(state, run_dir, firm, g)
        text = prompt[0]["content"]
        other = next(v for _, v, _, _ in episodes(text) if v != current)
        for arm, body in (("all", text), ("two", two_versions(text, state, firm, g, current))):
            for s in range(samples):
                jobs.append(([{"role": "user", "content": body}], os.path.join(out, f"{firm}_g{g:02d}_{arm}_{s}.json"),
                             {"firm": firm, "generation": g, "current": current, "other": other, "arm": arm,
                              "sample": s}))
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda j: calls.call(haiku, j[0], j[1], True, j[2]), jobs))


PAIR_TASK = """You are not the writer. Everything between the WRITER PROMPT markers above is a writer's prompt, word \
for word. Two revisions of the firm's instructions, written from that prompt or from a shorter form of it, follow: \
REVISION A and REVISION B, each with how it differs from the current instructions (in this notation: a change starts with \"@\" and the line of the current instructions it comes after; then a line starting \"- \" is in the current instructions only, and a line starting \"+ \" is in the revision only; every other line is the same in both, blank lines and spaces at line ends aside) and the writer's rationale.

Judge which of the two you expect to raise {goal} more if played, given all the data in the prompt. Reply with a \
short comparison between <comparison> and </comparison>, then A, B or TIE between <better> and </better>."""


def run_pairs(calls, state, run_dir, out, variant_dir):
    """Opus judges each variant sample pair (the same case and sample index, one per arm), blind, with the full
    prompt; the order of the two is drawn per pair with a fixed seed."""
    judge = spec("claude-opus-5-5", "high")
    goal = request_goal(state.spec["arm"], state.spec["loss_weight"])
    jobs = []
    for path in sorted(glob.glob(os.path.join(variant_dir, "*_all_*.json"))):
        a = json.load(open(path))
        partner = os.path.join(os.path.dirname(path), os.path.basename(path).replace("_all_", "_two_"))
        if not os.path.exists(partner):
            print(f"{partner}: missing, its pair is skipped", file=sys.stderr)
            continue
        b = json.load(open(partner))
        if not (a["ok"] and b["ok"]):
            continue
        _, prompt, current = build(state, run_dir, a["firm"], a["generation"])
        text = prompt[0]["content"]
        if a.get("prompt_sha") != fingerprint([{"role": "user", "content": text}], WRITERS["haiku"]):
            raise SystemExit(f"{path}: written from another prompt than this code builds (an earlier layout): judge "
                             f"it with the code it was written with")
        cur = again_text(text)
        name = os.path.basename(path).replace("_all_", "_")
        order = random.Random(f"{SEED}|pair|{name}").sample(["all", "two"], 2)
        blocks = []
        for label, arm in zip("AB", order):
            r = a if arm == "all" else b
            blocks.append(f"== REVISION {label} ==\nThe full instructions ({len(r['instructions'])} characters):\n"
                          f"<instructions>\n{r['instructions']}\n</instructions>\n\nHow they differ from the "
                          f"current instructions:\n{diff_text(cur, r['instructions'])}\n\nThe writer's rationale: "
                          f"{r['rationale'] or '(none)'}")
        msgs = [{"role": "user", "content": f"{START}\n\n{text}\n\n{END}\n\n" + "\n\n".join(blocks)
                 + "\n\n== YOUR TASK ==\n\n" + PAIR_TASK.format(goal=goal)}]
        jobs.append((msgs, os.path.join(out, name), {"pair": name, "order": order}))
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda j: calls.call(judge, j[0], j[1], False, j[2]), jobs))


# --- other: the other version of the latest test as a diff (the layout) or in full (2026-12-11) ---

# The two places outside the section that name the diff form, as the 2026-12-11e layout words them; the full form
# words them for the full text (full_other checks each occurs once, so a layout change shows up here).
FULL_EDITS = [
    (f"{OTHER} (of the latest test, by how it differs from the current instructions); ",
     f"{OTHER} (of the latest test, in full); "),
    (" In the other version's diff, a line counts as changed if any character in it changed (blank lines and spaces "
     "at line ends aside).", ""),
]


def full_other(text, versions, current):
    """The prompt with THE OTHER VERSION's body showing that version in full, as written, instead of its diff from the
    current instructions, laid out as the current instructions' section is (the text, a blank line, its rationale);
    the opening's map and HOW VERSIONS ARE TESTED worded for it (FULL_EDITS); every other section unchanged
    (checked). Unchanged when there is no test yet or the other version has no instructions (its body is the same in
    both forms)."""
    got = other_text(versions, current)
    if got is None:
        return text
    head, body = got
    oid, other = _other_of(versions, current)
    if not other["text"]:
        return text
    new = (f"Version {oid} is shown in full, as written ({len(other['text'])} characters). Comparing it with your "
           f"firm's current instructions (version {current}) above shows what the latest test compared.\n\n"
           + other["text"])
    if other["generation"]:
        new += "\n\n" + rationale_text(other)
    old = f"== {head} ==\n\n{body}\n\n== "
    if text.count(old) != 1:
        raise ValueError(f"the section {head!r} is not found once")
    out = text.replace(old, f"== {head} ==\n\n{new}\n\n== ")
    for a, b in FULL_EDITS:
        if out.count(a) != 1:
            raise ValueError(f"{a.strip()[:50]!r} is not found once: the layout has changed")
        out = out.replace(a, b)
    changed = {head, "HOW VERSIONS ARE TESTED", None, ""}  # the opening has no heading
    a, b = sections(text), sections(out)
    if [h for h, _ in a] != [h for h, _ in b] or any(x != y for (h, x), (_, y) in zip(a, b) if h not in changed):
        raise ValueError("the full form changed more than it should")
    return out


def _other_of(versions, current):
    """(id, version) of the other version of the latest test (versions: lineage history dicts)."""
    test = max((v for v in versions if v["kept"] is not None), key=lambda v: v["generation"])
    oid = test["parent"] if test["id"] == current else test["id"]
    return oid, next(v for v in versions if v["id"] == oid)


def pair_of(state, run_dir, firm, g):
    """The case's current version and the other version of its latest test: (current id, its text, other id, its
    text, whether the other was kept), from the versions written before generation g; None without a test."""
    record = yaml.safe_load(open(os.path.join(run_dir, f"g{g:02d}", "writer", f"{firm}.yaml"), encoding="utf-8"))
    current = next(d["version"] for d in record["digests_from"] if d["current"])
    versions = lineage.FirmState(versions=[v for v in state.firms[firm].versions if v.generation < g]).history()
    if not any(v["kept"] is not None for v in versions):
        return None
    oid, other = _other_of(versions, current)
    text = next(v["text"] for v in versions if v["id"] == current)
    return current, text or "", oid, other["text"] or "", other["kept"]


OTHER_TASK = """You are not the writer. Everything between the WRITER PROMPT markers above is a writer's prompt, word \
for word; the appendix after it gives the other version of the latest test in full. Two revisions of the firm's \
instructions follow, REVISION X and REVISION Y, each written from that prompt or from a variant of it, each with its \
full text, how it differs from the current instructions (in the notation of the prompt's OTHER VERSION section) and \
its writer's rationale.

1. Which of the two would you rather see tested as the firm's next challenger, expecting it to raise {goal} more, \
given all the evidence in the prompt?
2. For each revision: does its rationale accurately describe the change it actually makes to the current \
instructions, as its diff shows? Answer yes, partly or no.

Reply with one JSON object and nothing else, in this form:
{"better": "X", "reason": "one line", "rationale_accurate": {"X": "yes", "Y": "partly"}}
where "better" is "X", "Y" or "tie", and each rationale_accurate value is "yes", "partly" or "no"."""
JUDGE_OTHER = spec("claude-opus-5-5", "medium")


def other_judge_messages(text, pair, goal, revisions):
    """The judge's prompt: the diff-form writer prompt, the other version in full, then the revisions
    [(label, result)] with their diffs from the current instructions and rationales."""
    _, cur, oid, other, _ = pair
    appendix = (f"== APPENDIX: THE OTHER VERSION (VERSION {oid}) IN FULL ==\n\n{other}" if other else
                f"== APPENDIX: THE OTHER VERSION (VERSION {oid}) ==\n\n(It had no instructions.)")
    blocks = [f"== REVISION {label} ==\nThe full instructions ({len(r['instructions'])} characters):\n"
              f"<instructions>\n{r['instructions']}\n</instructions>\n\nHow they differ from the current "
              f"instructions:\n{diff_text(cur, r['instructions'])}\n\nThe writer's rationale: "
              f"{r['rationale'] or '(none)'}" for label, r in revisions]
    return [{"role": "user", "content": f"{START}\n\n{text}\n\n{END}\n\n{appendix}\n\n" + "\n\n".join(blocks)
             + "\n\n== YOUR TASK ==\n\n" + OTHER_TASK.replace("{goal}", goal)}]


def other_verdict(reply):
    """The judge's JSON, parsed leniently: {better: X, Y or TIE, reason, rationale_accurate: {X, Y: yes, partly or
    no}} (keys and values case-folded, anything else dropped), or None if no verdict can be read."""
    text, found = reply or "", None
    for start in [k for k, c in enumerate(text) if c == "{"]:
        try:
            got, _ = json.JSONDecoder().raw_decode(text[start:])
        except ValueError:
            continue
        if isinstance(got, dict) and str(got.get("better", "")).upper() in ("X", "Y", "TIE"):
            found = got
            break
    if found is None:
        m = re.search(r'"better"\s*:\s*"(X|Y|tie)"', text, re.I)
        if not m:
            return None
        found = {"better": m[1]}
    acc = found.get("rationale_accurate")
    acc = {str(k).upper(): str(v).lower() for k, v in acc.items()} if isinstance(acc, dict) else {}
    return {"better": str(found["better"]).upper(), "reason": str(found.get("reason") or ""),
            "rationale_accurate": {k: v for k, v in acc.items() if k in ("X", "Y") and v in ("yes", "partly", "no")}}


# The last layout that shows the other version as a diff: from 2026-12-13d it is shown in full, so the replay that
# compares the two forms runs only from the code of that layout
DIFF_LAYOUT = "2026-12-13c"
DIFF_GONE = (f"the diff-vs-full replay compares a diff with the full text, and layouts after {DIFF_LAYOUT} show only the "
             f"full text: run it with the code of commit ae6b30c")


def run_other(calls, state, run_dir, out, samples, build_only=False):
    """Haiku writes from each case's prompt with the other version as a diff and in full (`samples` each); then Opus
    judges each sample pair blind; then score_other. build_only: build and check every prompt, send nothing."""
    if WRITER_PROMPT > DIFF_LAYOUT:
        raise SystemExit(DIFF_GONE)
    haiku, goal = WRITERS["haiku"], request_goal(state.spec["arm"], state.spec["loss_weight"])
    todo, jobs = [], []
    for firm, g in cases(state, run_dir):
        pair = pair_of(state, run_dir, firm, g)
        built = {v: build(state, run_dir, firm, g, other=v) for v in ("diff", "full")}
        texts = {v: b[1][0]["content"] for v, b in built.items()}
        note = "no test" if pair is None else "other version empty" if not pair[3] else ""
        print(f"{firm} g{g}: diff {len(texts['diff'])}, full {len(texts['full'])} characters"
              + (f" ({note}: the two prompts are the same)" if note else ""), file=sys.stderr)
        if note:
            continue
        todo.append((firm, g, pair, texts))
        for v in ("diff", "full"):
            for k in range(samples):
                jobs.append(([{"role": "user", "content": texts[v]}], os.path.join(out, f"{firm}_g{g:02d}_{v}_{k}.json"),
                             {"firm": firm, "generation": g, "variant": v, "sample": k, "current": pair[0],
                              "other": pair[2]}))
    if build_only:
        stub = {"instructions": "(revision)", "rationale": "(rationale)"}
        for firm, g, pair, texts in todo:
            msgs = other_judge_messages(texts["diff"], pair, goal, [("X", stub), ("Y", stub)])
            print(f"{firm} g{g}: judge prompt {len(msgs[0]['content'])} characters", file=sys.stderr)
        return
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(lambda j: calls.call(haiku, j[0], j[1], True, j[2]), jobs))
    judged = []
    for firm, g, pair, texts in todo:
        for k in range(samples):
            got = {v: Calls.kept(haiku, [{"role": "user", "content": texts[v]}],
                                 os.path.join(out, f"{firm}_g{g:02d}_{v}_{k}.json")) for v in ("diff", "full")}
            if not all(r and r.get("ok") for r in got.values()):
                print(f"{firm} g{g} sample {k}: a writer gave no usable revision, not judged", file=sys.stderr)
                continue
            order = random.Random(f"{SEED}|other|{firm}|{g}|{k}").sample(["diff", "full"], 2)
            msgs = other_judge_messages(texts["diff"], pair, goal, [(lab, got[v]) for lab, v in zip("XY", order)])
            judged.append((msgs, os.path.join(out, f"{firm}_g{g:02d}_judge_{k}.json"),
                           {"firm": firm, "generation": g, "sample": k, "order": order}))
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(lambda j: calls.call(JUDGE_OTHER, j[0], j[1], False, j[2]), judged))
    score_other(state, run_dir, out)


def score_other(state, run_dir, out, results=os.path.join(os.path.dirname(__file__), "results", "other_full")):
    """Per reply: analyze.measure against the current instructions and the other version; per variant: the totals,
    and the judge's wins and its rationale verdicts (unblinded). Writes RESULTS/scores.json and prints a table."""
    rows, verdicts = [], []
    pairs = {}
    for path in sorted(glob.glob(os.path.join(out, "*_g*_*_*.json"))):
        r = json.load(open(path))
        if "variant" in r:
            key = (r["firm"], r["generation"])
            pair = pairs.setdefault(key, pair_of(state, run_dir, *key))
            why = (r.get("attempts") or [{}])[0].get("why")
            m = measure(r.get("instructions"), why, pair[1], [(pair[2], pair[3], pair[4])])
            rows.append({"firm": r["firm"], "generation": r["generation"], "variant": r["variant"],
                         "sample": r["sample"], **m})
        elif "order" in r:
            v = other_verdict(r.get("reply"))
            label = {lab: var for lab, var in zip("XY", r["order"])}
            verdicts.append({"firm": r["firm"], "generation": r["generation"], "sample": r["sample"],
                             "read": v is not None,
                             "better": None if v is None else label.get(v["better"], "tie"),
                             "accurate": {} if v is None else {label[k]: x for k, x in v["rationale_accurate"].items()},
                             "reason": None if v is None else v.get("reason")})
    totals = {}
    for variant in ("diff", "full"):
        mine = [x for x in rows if x["variant"] == variant]
        ok = [x for x in mine if x["ok"]]
        totals[variant] = {
            "replies": len(mine), "usable": len(ok),
            "usable_first": sum(x["usable_first"] for x in mine), "over_cap_first": sum(x["over_cap_first"] for x in mine),
            "identical": sum(x["identical"] for x in ok), "closer_to_other": sum(x["closer_to_other"] for x in ok),
            "clear_copy": sum(x["clear_copy"] for x in ok),
            "sim_current_mean": round(sum(x["sim_current"] for x in ok) / len(ok), 3) if ok else None,
            "lines_rewritten_mean": round(sum(x["lines_rewritten"] for x in ok) / len(ok), 2) if ok else None,
            "judge_wins": sum(v["better"] == variant for v in verdicts),
            "rationale": {a: sum(v["accurate"].get(variant) == a for v in verdicts) for a in ("yes", "partly", "no")},
        }
    totals["judge"] = {"pairs": len(verdicts), "unread": sum(not v["read"] for v in verdicts),
                       "ties": sum(v["better"] == "tie" for v in verdicts)}
    os.makedirs(results, exist_ok=True)
    json.dump({"totals": totals, "replies": rows, "verdicts": verdicts}, open(os.path.join(results, "scores.json"), "w"),
              indent=1)
    keys = ["replies", "usable", "usable_first", "over_cap_first", "identical", "closer_to_other", "clear_copy",
            "sim_current_mean", "lines_rewritten_mean", "judge_wins"]
    print("measure | diff | full")
    for k in keys:
        print(f"{k} | {totals['diff'][k]} | {totals['full'][k]}")
    for a in ("yes", "partly", "no"):
        print(f"rationale {a} | {totals['diff']['rationale'][a]} | {totals['full']['rationale'][a]}")
    print(f"judge: {totals['judge']}")
    return totals


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["main", "probe", "variant", "pairs", "contracts", "other", "score_other"])
    ap.add_argument("--variant-dir", help="pairs: the variant's OUT_DIR")
    ap.add_argument("run_dir")
    ap.add_argument("out_dir")
    ap.add_argument("--cost-cap", type=float, required=True)
    ap.add_argument("--parallel", type=int, default=2)
    ap.add_argument("--samples", type=int, default=2)
    ap.add_argument("--build-only", action="store_true", help="main, other: rebuild and check every prompt, send nothing")
    ap.add_argument("--focus", choices=["small"], help="main: aim the prompt-change question at Haiku and DeepSeek")
    a = ap.parse_args(argv)
    state = lineage.load(os.path.join(a.run_dir, "state.json"))
    os.makedirs(a.out_dir, exist_ok=True)
    calls = Calls(state.spec, a.cost_cap, a.out_dir)
    if a.what == "probe":
        return run_probe(calls, state, a.run_dir, a.out_dir, a.samples)
    if a.what == "contracts":
        return run_contracts(calls, state, a.run_dir, a.out_dir, a.samples)
    if a.what == "pairs":
        return run_pairs(calls, state, a.run_dir, a.out_dir, a.variant_dir)
    if a.what == "variant":
        return run_variant(calls, state, a.run_dir, a.out_dir, a.samples)
    if a.what == "other":
        return run_other(calls, state, a.run_dir, a.out_dir, a.samples, a.build_only)
    if a.what == "score_other":
        return score_other(state, a.run_dir, a.out_dir)
    todo = cases(state, a.run_dir)
    print(f"cases: {todo}", file=sys.stderr)
    with ThreadPoolExecutor(a.parallel) as pool:
        list(pool.map(lambda c: run_case(calls, state, a.run_dir, a.out_dir, *c, a.build_only, a.focus), todo))


if __name__ == "__main__":
    main()
