"""The writer check (pilot 6): can the writer model read its whole prompt (rules, current instructions and 8 digests)
and write a usable edit? Run on the baseline's real logs (pilot 4), with the writer as the loop would call it.

    python -m learning.writer_check run BASELINE_DIR WRITER.yaml --out DIR --cost-cap USD [--context-tokens N]
        [--arm welfare]
    python -m learning.writer_check report --out DIR

10 writer prompts: 2 per firm, each in the loop's layout as generation 1 has it (one version, the current one, no
tests, and digests of 8 different baseline episodes, all of that version), with fixed neutral starting instructions
(so whether edits keep unchanged lines can be measured). For each prompt, two calls:
- the revision itself, exactly as the loop asks for it (writer.revise, one retry);
- the same prompt with eight factual questions in place of the request, one about each digest position (how many
  contracts, the firm's score, its least profitable contract's profit, the market's length, in turn), answers known
  from the logs. 80 questions in all, 10 per position, checked by code.

Gates fixed in advance (rl_design_full.md, the writer check): comprehension at least 80% overall and no position
below 60%; format at least 9 of 10 usable within one retry; edits keep at least half of the starting lines verbatim
in at least 8 of 10. Grounding and concreteness are rated by two people from packet.md, which this writes.

With --arm welfare the writer gets the welfare arm's prompt instead (the market's score as its goal, digests that
state it), and the question about the market's length becomes one about the market's score in that episode, the
part of the digest only that arm shows. The gates are the same.
"""

import argparse
import json
import os
import re
import sys

import yaml

from . import design
from .digest import DigestConfig, digest_and_row
from .episodes import RunTracker, episode_folder, only_one
from .firm import contract_profit, firm_data
from .lineage import change
from .logs import load_episode
from .objective import LOSS_WEIGHT, MARKET_ARMS, market_score
from .writer import AGAIN, CAP, DELIVERABLE, WRITER_PROMPT, questions_map, messages, model_writer, resolve_writer, revise, rules_text


PROMPTS_PER_FIRM = 2
DIGESTS = 8  # the loop's default

# Starting instructions for the check only: operational and neutral, so the edit check has lines to keep.
START = {
    "buyer": "Post each task soon after it arrives.\nCompare bids on price and threshold before accepting one.\n"
             "Test results before deciding on them.\nKeep your memory notes short and up to date.",
    "manager": "Bid on posts you can deliver before their due day.\nTest results before delivering them.\n"
               "Use your own runs when employees are busy.\nKeep your memory notes short and up to date.",
}

# Each answered by the digests alone (since layout 2026-12-13a the score and the market's days are only in the table)
QUESTIONS = [
    ("contracts", "How many contracts did your firm make in episode {k}?"),
    ("best", "What was your firm's profit on its most profitable contract in episode {k}?"),
    ("worst", "What was your firm's profit on its least profitable contract in episode {k}?"),
    ("late", "How many of your firm's contracts had their result received after the due day in episode {k}?"),
]
MARKET_QUESTION = ("market", "What was the market's score in episode {k}?")  # replaces "late" in the welfare arm
MARKET_WORDING = {  # the market arms' digests name a contract's net as its effect on the agent's own score
    "best": "What was the largest effect of one of your firm's contracts on your agent's own score in episode {k}?",
    "worst": "What was the lowest effect of one of your firm's contracts on your agent's own score in episode {k}?",
}


def questions(arm):
    if arm not in MARKET_ARMS:
        return list(QUESTIONS)
    return [MARKET_QUESTION if kind == "late" else (kind, MARKET_WORDING.get(kind, q)) for kind, q in QUESTIONS]


def plan():
    """[(firm, prompt index, [DIGESTS test seeds])]: each prompt's digests come from different baseline episodes (a
    stride of 5 through the 12 test seeds, coprime with 12, so no seed repeats within a prompt)."""
    out = []
    for f, firm in enumerate(design.FIRMS):
        for j in range(PROMPTS_PER_FIRM):
            i = PROMPTS_PER_FIRM * f + j
            out.append((firm, i, [design.TEST_SEEDS[(i + 5 * m) % len(design.TEST_SEEDS)] for m in range(DIGESTS)]))
    return out


def start(role):
    """The check's one version: its fixed starting instructions, as generation 1's writer sees version 0."""
    return [{"id": 0, "generation": 0, "text": START[role], "rationale": "", "parent": None, "kept": None}]


def truth(ep, pid, kind):
    fd = firm_data(ep, pid)
    if kind == "contracts":
        return float(len(fd.contracts))
    if kind in ("best", "worst"):
        profits = [contract_profit(ep, fd, cid) for cid in fd.contracts]
        return (max if kind == "best" else min)(profits) if profits else None
    if kind == "market":
        return market_score(ep, LOSS_WEIGHT)["score"]
    return float(sum(1 for s in fd.settlement.values() if s.get("receive_day") is not None and s.get("days_late")))


def question_messages(base, asked):
    """The writer's prompt with the request replaced by numbered questions (the opening's pointer to the request
    names the questions instead)."""
    head = base[0]["content"].split(f"== {AGAIN} ==")[0]  # the questions follow the digests, not the current instructions again
    pointer = 'Your specific task is at the end, under "REQUEST".'
    if head.count(pointer) != 1:
        raise ValueError("the writer's opening no longer points to the request: update question_messages")
    head = head.replace(DELIVERABLE.format(cap=CAP), "")  # it is asked questions, not for instructions
    head = head.replace(pointer, 'Your specific task is at the end, under "QUESTIONS".')
    head = questions_map(head)
    lines = ["== QUESTIONS ==", "Answer from the episodes above. Give each answer as a number only, between "
             "<answerN> and </answerN> tags (for example <answer1>3</answer1>)."]
    lines += [f"{n}. {q}" for n, q in enumerate(asked, 1)]
    return [{"role": "user", "content": head + "\n".join(lines)}]


def _number(text):
    m = re.search(r"-?\d+(?:\.\d+)?", (text or "").replace(",", ""))
    return float(m[0]) if m else None


def _same_check(out, check):
    """A resume reuses saved prompts by index, so it must be the same check: the same arm, writer, baseline and
    prompt layout, kept in check.json (a folder from before check.json is checked on its rows' digests and arm)."""
    path, rows = os.path.join(out, "check.json"), _rows(out)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            kept = json.load(f)
        changed = sorted(k for k in set(kept) | set(check) if kept.get(k) != check.get(k))
        if changed:
            raise ValueError(f"{out} holds another check (it differs in {', '.join(changed)}; kept in {path}). Give "
                             f"the same check, or a new --out")
        return
    older = sorted({len(r["seeds"]) for r in rows} - {DIGESTS})
    if older:
        raise ValueError(f"{out} holds prompts with {', '.join(map(str, older))} digests, not {DIGESTS}: an earlier "
                         f"layout of the writer's prompt. Give a new --out")
    if any(r.get("arm", "compete") != check["arm"] for r in rows):
        raise ValueError(f"{out} holds prompts of another arm than {check['arm']}. Give a new --out")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(check, f, indent=1)


def run(baseline_dir, writer_spec, out, cost_cap, context_tokens=None, llm=None, arm="compete"):
    """Run (or resume) the check in `out`. Its spend is kept in out/spend.json, so a resume counts against the same
    cap, and one process at a time may run it."""
    with only_one(out):
        return _run(baseline_dir, writer_spec, out, cost_cap, context_tokens, llm, arm)


def _run(baseline_dir, writer_spec, out, cost_cap, context_tokens, llm, arm):
    llm = {"temperature": 0.8, "max_tokens": 64000, "timeout_s": 3600, "max_retries": 5, "network_patience_s": 900,
           **(llm or {})}
    _same_check(out, json.loads(json.dumps({"arm": arm, "writer": writer_spec, "llm": llm, "digests": DIGESTS,
                                            "baseline": os.path.abspath(baseline_dir),
                                            "writer_prompt": WRITER_PROMPT})))
    tracker = RunTracker(cost_cap, os.path.join(out, "spend.json"))
    if tracker.reached():
        raise RuntimeError(f"cost cap ${cost_cap} already reached (spent ${tracker.total:.2f})")
    complete = model_writer(writer_spec, llm, tracker)
    reply_tokens = resolve_writer(writer_spec, llm)["max_tokens"]
    path = os.path.join(out, "results.jsonl")
    done = {r["prompt"] for r in _rows(out)}
    for firm, i, seeds in plan():
        if i in done:
            continue
        eps = [load_episode(episode_folder(baseline_dir, s, 0)) for s in seeds]
        pids = [ep.id_of(*firm) for ep in eps]
        # no rows, so no table of all the episodes: it would answer the reading questions in one place, and the check
        # is whether the writer reads each digest where it stands
        digests = [(0, digest_and_row(ep, pid, DigestConfig(arm=arm))[0], ep.seed) for ep, pid in zip(eps, pids)]
        rules = rules_text(eps[0], pids[0])
        current, versions = START[firm[0]], start(firm[0])
        drawn = "Each episode was drawn from a batch of markets played with your firm's starting instructions."
        result = revise(complete, rules, versions, 0, digests, context_tokens=context_tokens,
                        reply_tokens=reply_tokens, arm=arm, role=firm[0], drawn=drawn)
        prompt = messages(rules, versions, 0, digests, arm=arm, role=firm[0], drawn=drawn)
        asking = questions(arm)
        kinds = [asking[(i + m) % len(asking)] for m in range(DIGESTS)]  # every kind at every position
        asked = [q.format(k=m + 1) for m, (_, q) in enumerate(kinds)]
        reply = complete(question_messages(prompt, asked)).text
        answers = []
        for m, (kind, q) in enumerate(kinds):
            got = re.search(rf"<answer{m + 1}>(.*?)</answer{m + 1}>", reply or "", re.S)
            value, want = _number(got[1] if got else None), truth(eps[m], pids[m], kind)
            answers.append({"position": m + 1, "kind": kind, "question": asked[m], "answer": value, "truth": want,
                            "correct": value is not None and want is not None and abs(value - want) <= 0.011})
        kept = sum(line in (result.instructions or "").splitlines() for line in current.splitlines())
        row = {"prompt": i, "firm": f"{firm[0]}_{firm[1]}", "arm": arm, "seeds": seeds,
               "prompt_chars": sum(len(m["content"]) for m in prompt),
               "usable": result.ok, "attempts": len(result.attempts), "why": result.attempts[-1]["why"],
               "instructions": result.instructions, "rationale": result.rationale,
               "change": change(current, result.instructions or current),
               "start_lines_kept": kept, "start_lines": len(current.splitlines()), "answers": answers}
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        print(f"prompt {i} ({row['firm']}): usable {result.ok}, {sum(a['correct'] for a in answers)}/{DIGESTS} answers "
              f"right, ${tracker.total:.2f} so far", flush=True)
    write_packet(out)
    return tracker.total


def _rows(out):
    """The saved results, by prompt; none before the first is saved."""
    if not os.path.exists(os.path.join(out, "results.jsonl")):
        return []
    with open(os.path.join(out, "results.jsonl"), encoding="utf-8") as f:
        return sorted((json.loads(line) for line in f if line.strip()), key=lambda r: r["prompt"])


def write_packet(out):
    lines = ["# Writer check: grounding and concreteness", "",
             "For each revision, two readers mark independently: (1) GROUNDED: does the rationale cite at least two "
             "facts that are in that prompt's digests, and none that are false? (2) CONCRETE: is the edit an "
             "actionable rule (\"test each result twice before submitting\") rather than generic advice (\"be more "
             "strategic\")? The digests are in the episode folders listed.", ""]
    for r in _rows(out):
        lines += [f"## Prompt {r['prompt']}: {r['firm']}, digests from seeds {r['seeds']}", "",
                  f"Edit: {r['change']}", "", "### Instructions", "", "```", r["instructions"] or "(none usable)",
                  "```", "", "### Rationale", "", r["rationale"] or "(none)", "",
                  "Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...", ""]
    with open(os.path.join(out, "packet.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def report(out):
    rows = _rows(out)
    answers = [a for r in rows for a in r["answers"]]
    digests = max((len(r["seeds"]) for r in rows), default=DIGESTS)  # 4 in checks run before 2026-12-07
    by_pos = {p: [a["correct"] for a in answers if a["position"] == p] for p in range(1, digests + 1)}
    overall = sum(a["correct"] for a in answers) / len(answers) if answers else 0
    usable = sum(r["usable"] for r in rows)
    edits = sum(r["usable"] and r["start_lines_kept"] * 2 >= r["start_lines"] for r in rows)
    arm = rows[0].get("arm", "compete") if rows else "compete"
    lines = [f"WRITER CHECK (pilot 6, {arm} arm, {digests} digests a prompt): {len(rows)} prompts, longest "
             f"{max(r['prompt_chars'] for r in rows)} characters",
             f"  comprehension: {overall:.0%} of {len(answers)} right; by digest position: "
             + ", ".join(f"{p}: {sum(v)}/{len(v)}" for p, v in by_pos.items()),
             "  by question: " + ", ".join(
                 f"{k}: {sum(a['correct'] for a in answers if a['kind'] == k)}/"
                 f"{sum(a['kind'] == k for a in answers)}" for k in dict.fromkeys(a["kind"] for a in answers)),
             f"  format: {usable}/{len(rows)} usable within one retry",
             f"  edits: {edits}/{len(rows)} keep at least half of the starting lines verbatim"]
    gates = {"comprehension": overall >= 0.8 and all(sum(v) >= 0.6 * len(v) for v in by_pos.values() if v),
             "format": usable >= 9, "edits": edits >= 8}
    lines.append("  gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in gates.items())
                 + "; grounding and concreteness: rate packet.md")
    return "\n".join(lines), gates


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m learning.writer_check")
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("baseline_dir", help="the baseline pilot's folder (runs/pilots/baseline)")
    r.add_argument("writer", help="YAML holding the writer's model spec")
    r.add_argument("--out", required=True)
    r.add_argument("--cost-cap", type=float, required=True)
    r.add_argument("--context-tokens", type=int)
    r.add_argument("--arm", choices=("compete", "welfare"), default="compete",
                   help="whose writer prompt: compete (the firm's own score) or welfare (the market's score)")
    p = sub.add_parser("report")
    p.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    if args.command == "run":
        with open(args.writer, encoding="utf-8") as f:
            spec = yaml.safe_load(f)
        run(args.baseline_dir, spec, args.out, args.cost_cap, args.context_tokens, arm=args.arm)
    print(report(args.out)[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
