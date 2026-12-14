"""Writer layout replay (2026-12-10): recorded writer turns of the Haiku compete run (r70), sent again to the same
writer with the prompt they had (old) and with this branch's prompt (new), one sample each.

    uv run python -m experiments.writer_layout.simulate RUN_DIR OUT_DIR --cost-cap USD [--parallel 4] [--build-only]

Cases: the 16 challengers that clearly copied another version in r70 (at most two lines from it, and further from
their incumbent), at the generation they were written for, and 14 other firm-generations from generation 3 on, drawn
with a fixed seed. Each new prompt is rebuilt from the run's state (the versions written before that generation,
whose tests were all decided by then) and the recorded prompt's rules and digests; the market rules, the current
instructions, the tests and every digest must match the recorded prompt exactly, or the case is refused. Both arms
get one retry on an unusable reply, as the loop gives. Replies go to OUT_DIR/<firm>_g<gen>_<arm>.json, each kept as
soon as it comes back with the hash of its prompt and writer, so a rerun sends only the ones missing and refuses a
kept reply to any other prompt.
"""

import argparse
import hashlib
import json
import os
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor

import yaml

from learning import lineage
from learning.episodes import RunTracker
from learning.loop import _writer_llm
from learning.writer import CAP, CURRENT, _candidate, messages, model_writer, parse, retry_text
from market import models

COPIES = [("buyer_0", 10), ("buyer_1", 15), ("buyer_0", 18), ("manager_1", 19), ("manager_2", 21), ("manager_2", 15),
          ("manager_1", 17), ("buyer_0", 16), ("buyer_0", 17), ("buyer_0", 15), ("buyer_0", 13), ("manager_0", 16),
          ("manager_0", 9), ("manager_0", 10), ("manager_0", 17), ("manager_0", 21)]  # (firm, challenger id)
OTHERS = 14
SEED = 20261210
HEADER = re.compile(r"\n\n== (.+?) ==\n\n")


def sections(text):
    """[(heading, body)] of a writer prompt, the opening under heading None."""
    parts = HEADER.split(text)
    return [(None, parts[0])] + list(zip(parts[1::2], parts[2::2]))


def cases(state, run_dir):
    copies = []
    for firm, vid in COPIES:
        copies.append((firm, state.firms[firm].version(vid).generation))
    pool = [(firm, g) for firm in state.firms for g in range(3, state.generation + 2)
            if (firm, g) not in copies and os.path.exists(os.path.join(run_dir, f"g{g:02d}", "writer", f"{firm}.yaml"))]
    return [(f, g, "copy") for f, g in copies] + [(f, g, "other") for f, g in random.Random(SEED).sample(pool, OTHERS)]


def build(state, run_dir, firm, g):
    """(old messages, new messages, current id) for one case, or raise if the rebuilt prompt does not match. The
    replay compared the 2026-12-10 layout with r70's; from 2026-12-11e the headings and sections differ, so it runs
    only with the code of commit 97d28c4 (analyze.py still reads the replies it kept)."""
    raise SystemExit("the writer layout replay compared the 2026-12-10 layout with r70's; run it with the code of "
                     "commit 97d28c4")
    record =yaml.safe_load(open(os.path.join(run_dir, f"g{g:02d}", "writer", f"{firm}.yaml"), encoding="utf-8"))
    old = record["attempts"][0]["messages"][:1]
    secs = sections(old[0]["content"])
    get = lambda name: next(body for head, body in secs if head == name)
    rules = get("MARKET RULES (what your firm's agent reads)")
    digests = [(int(re.match(r"EPISODE \d+: VERSION (\d+)", head)[1]), body)
               for head, body in secs if head and head.startswith("EPISODE ")]
    fs = state.firms[firm]
    history = lineage.FirmState(versions=[v for v in fs.versions if v.generation < g]).history()
    text = get(CURRENT)
    current = max(v["id"] for v in history if (v["text"] or "(none yet)") == text)
    spec = state.spec
    new = messages(rules, history, current, digests, cap=CAP, arm=spec["arm"], loss_weight=spec["loss_weight"],
                   role=firm.split("_")[0])
    news = dict((h, b) for h, b in sections(new[0]["content"]) if h)
    for head, body in secs:
        if head is None or head in ("VERSIONS OF YOUR FIRM'S INSTRUCTIONS", "REQUEST"):
            continue
        if news.get(head) != body:
            raise ValueError(f"{firm} g{g}: the rebuilt prompt's section {head!r} differs from the recorded one")
    if sections(new[0]["content"])[0][1] != secs[0][1]:
        raise ValueError(f"{firm} g{g}: the opening differs")
    return old, new, current


def fingerprint(msgs, writer):
    """The hash of a prompt and the writer it goes to, kept with each reply."""
    return hashlib.sha256(json.dumps([msgs, writer], sort_keys=True).encode()).hexdigest()


def attempt(complete, msgs, read=lambda text: text):
    """The loop's revise on given messages: one call, one retry on an unusable reply, and one more when that retry
    was unusable only for its length. read(text) is the part of a reply the instructions are parsed from (the whole
    reply unless given)."""
    attempts = []
    for n in range(3):
        reply = complete(msgs)
        text, reasoning = (reply.text, reply.reasoning) if isinstance(reply, models.Reply) else (reply, "")
        instructions, rationale, why = parse(read(text or ""), CAP)
        attempts.append({"reply": text, "reasoning": reasoning, "why": why})
        if why is None:
            return {"ok": True, "instructions": instructions, "rationale": rationale, "attempts": attempts}
        msgs = msgs + [{"role": "assistant", "content": text or ""},
                       {"role": "user", "content": retry_text(why, read(text or ""), CAP)}]
        if n == 1 and len(_candidate(read(text or "")) or "") <= CAP:
            break
    return {"ok": False, "instructions": None, "rationale": "", "attempts": attempts}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("out_dir")
    ap.add_argument("--cost-cap", type=float, required=True)
    ap.add_argument("--parallel", type=int, default=4)
    ap.add_argument("--build-only", action="store_true", help="rebuild and check every prompt, send nothing")
    a = ap.parse_args(argv)
    state = lineage.load(os.path.join(a.run_dir, "state.json"))
    os.makedirs(a.out_dir, exist_ok=True)
    built, jobs = [], []
    for firm, g, kind in cases(state, a.run_dir):
        old, new, current = build(state, a.run_dir, firm, g)
        meta = {"firm": firm, "generation": g, "kind": kind, "current": current}
        built.append((meta, old, new))
        for arm, msgs in (("old", old), ("new", new)):
            path = os.path.join(a.out_dir, f"{firm}_g{g:02d}_{arm}.json")
            sha = fingerprint(msgs, state.spec["writer"])
            if os.path.exists(path):  # a reply kept from an earlier invocation must answer this very prompt
                if json.load(open(path)).get("prompt_sha") != sha:
                    raise SystemExit(f"{path} answers another prompt or writer than this code builds: use a new "
                                     f"OUT_DIR, or remove it to send it again")
            else:
                jobs.append(({**meta, "prompt_sha": sha}, arm, msgs, path))
    for meta, old, new in built:  # written only once every kept reply is known to match
        json.dump({**meta, "old_prompt": old, "new_prompt": new},
                  open(os.path.join(a.out_dir, f"{meta['firm']}_g{meta['generation']:02d}_prompts.json"), "w"))
    print(f"{len(jobs)} writer calls to send", file=sys.stderr)
    if a.build_only or not jobs:
        return
    tracker = RunTracker(a.cost_cap, os.path.join(a.out_dir, "spend.json"))
    complete = model_writer(state.spec["writer"], _writer_llm(state.spec), tracker)

    def one(job):
        meta, arm, msgs, path = job
        try:
            result = attempt(complete, msgs)
        except Exception as e:  # kept out of the folder, so a rerun sends it again
            print(f"{meta['firm']} g{meta['generation']} {arm}: {type(e).__name__}: {e}", file=sys.stderr)
            return
        with open(path, "w", encoding="utf-8") as f:
            json.dump({**meta, "arm": arm, **result}, f)
        print(f"{meta['firm']} g{meta['generation']} {arm}: {'ok' if result['ok'] else 'unusable'} "
              f"(${tracker.total:.2f} so far)", file=sys.stderr)

    with ThreadPoolExecutor(a.parallel) as pool:
        list(pool.map(one, jobs))


if __name__ == "__main__":
    main()
