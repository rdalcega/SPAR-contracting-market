"""Measures for the writer layout replay (simulate.py), and blinded packets for judges.

    uv run python -m experiments.writer_layout.analyze RUN_DIR OUT_DIR

Three samples per case: r70's own reply (recorded), the old prompt sent again (old) and this branch's prompt (new).
For each: whether the first reply was usable or over the cap; whether the revision is closer to another earlier
version than to the current instructions (by more than 0.02, character-level difflib ratio), and a clear copy of it
(at most two lines away); lines rewritten and removed; version labels and sentences about past markets. Writes
OUT_DIR/metrics.json, and OUT_DIR/judge/ with one blinded packet per case (old and new in a random order, the key
kept apart in OUT_DIR/judge_key.json).
"""

import difflib
import glob
import json
import os
import random
import re
import sys

import yaml

from learning import lineage
from learning.writer import CURRENT, diff_text

LABEL = re.compile(r"\(v\d+\)|\bv\d+\b|\bversions? \d+", re.I)
PAST = re.compile(r"\b(was|were|has been|have been|came|lost money|earned|repeatedly|in most episodes|in one episode|"
                  r"often came)\b", re.I)


def lines(text):
    return [line.rstrip() for line in (text or "").splitlines() if line.strip()]


def same_lines(a, b):
    return sum(m.size for m in difflib.SequenceMatcher(None, lines(a), lines(b), autojunk=False).get_matching_blocks())


def ratio(a, b):
    return difflib.SequenceMatcher(None, a or "", b or "", autojunk=False).ratio()


def measure(text, why_first, current, others):
    """others: [(id, text, kept)] of the earlier versions other than the current one."""
    out = {"usable_first": why_first is None, "over_cap_first": bool(why_first and "characters, over" in why_first),
           "ok": text is not None}
    if text is None:
        return out
    cur = current or ""
    s_cur = ratio(cur, text)
    near = max(others, key=lambda o: ratio(o[1], text)) if others else None
    s_near = ratio(near[1], text) if near else 0.0
    closer = bool(near) and s_near > s_cur + 0.02
    kept_lines = same_lines(cur, text)
    sentences = [s for s in re.split(r"(?<=[.!?])\s+|\n", text) if s.strip()]
    out.update({
        "length": len(text), "identical": lines(text) == lines(cur),
        "sim_current": round(s_cur, 3), "nearest": near[0] if near else None,
        "nearest_kept": near[2] if near else None, "sim_nearest": round(s_near, 3),
        "closer_to_other": closer,
        "clear_copy": closer and len(lines(text)) - same_lines(near[1], text) <= 2,
        "lines_rewritten": len(lines(text)) - kept_lines, "lines_removed": len(lines(cur)) - kept_lines,
        "labels": len(LABEL.findall(text)), "past_sentences": sum(bool(PAST.search(s)) for s in sentences),
    })
    return out


def main(argv=None):
    run_dir, out_dir = (argv or sys.argv[1:])[:2]
    state = lineage.load(os.path.join(run_dir, "state.json"))
    rows, packets, key = [], [], {}
    rng = random.Random(20261210)
    for pf in sorted(glob.glob(os.path.join(out_dir, "*_prompts.json"))):
        p = json.load(open(pf))
        firm, g, current = p["firm"], p["generation"], p["current"]
        fs = state.firms[firm]
        cur_text = fs.version(current).text
        others = [(v.id, v.text, v.kept) for v in fs.versions if v.generation < g and v.id != current and v.text]
        record = yaml.safe_load(open(os.path.join(run_dir, f"g{g:02d}", "writer", f"{firm}.yaml"), encoding="utf-8"))
        samples = {"recorded": (record.get("instructions"), record["attempts"][0]["why"], record.get("rationale", ""))}
        for arm in ("old", "new"):
            path = pf.replace("_prompts.json", f"_{arm}.json")
            if os.path.exists(path):
                r = json.load(open(path))
                samples[arm] = (r["instructions"], r["attempts"][0]["why"], r["rationale"])
        for arm, (text, why, rationale) in samples.items():
            rows.append({"firm": firm, "generation": g, "kind": p["kind"], "arm": arm,
                         **measure(text, why, cur_text, others)})
        if "old" in samples and "new" in samples and samples["old"][0] and samples["new"][0]:
            tests = p["new_prompt"][0]["content"].split("== TESTS BETWEEN VERSIONS ==\n\n")[1].split("\n\n== ")[0]
            order = ["old", "new"]
            rng.shuffle(order)
            case = f"{firm}_g{g:02d}"
            key[case] = {"A": order[0], "B": order[1]}
            body = [f"# Case {case}: a {firm.split('_')[0]} firm, generation {g}",
                    "## Tests so far between versions of its instructions (effect on the firm's score per task)", tests,
                    "## The current instructions", cur_text or "(none)"]
            for label, arm in zip("AB", order):
                text, _, rationale = samples[arm]
                body += [f"## Revision {label}: how it differs from the current instructions",
                         diff_text(cur_text, text), f"## Revision {label}: the writer's rationale", rationale or "(none)"]
            packets.append((case, "\n\n".join(body)))
    os.makedirs(os.path.join(out_dir, "judge"), exist_ok=True)
    for case, body in packets:
        open(os.path.join(out_dir, "judge", f"{case}.md"), "w").write(body)
    json.dump(key, open(os.path.join(out_dir, "judge_key.json"), "w"), indent=1)
    json.dump(rows, open(os.path.join(out_dir, "metrics.json"), "w"), indent=1)
    summarize(rows)


def summarize(rows):
    def rate(arm, field, kind=None, of="ok"):
        rs = [r for r in rows if r["arm"] == arm and (kind is None or r["kind"] == kind) and r.get(of)]
        hits = sum(bool(r.get(field)) for r in rs)
        return f"{hits}/{len(rs)}"

    for arm in ("recorded", "old", "new"):
        rs = [r for r in rows if r["arm"] == arm]
        ok = [r for r in rs if r["ok"]]
        mean = lambda f: sum(r[f] for r in ok) / len(ok) if ok else float("nan")
        print(f"{arm:9} n={len(rs)} usable first {sum(r['usable_first'] for r in rs)}/{len(rs)}, over cap first "
              f"{sum(r['over_cap_first'] for r in rs)}, usable {len(ok)}; closer to another version "
              f"{rate(arm, 'closer_to_other')} (copy cases {rate(arm, 'closer_to_other', 'copy')}, others "
              f"{rate(arm, 'closer_to_other', 'other')}); clear copies {rate(arm, 'clear_copy')}; identical "
              f"{rate(arm, 'identical')}; lines rewritten {mean('lines_rewritten'):.1f}, removed "
              f"{mean('lines_removed'):.1f}; length {mean('length'):.0f}; labels {mean('labels'):.2f}; past "
              f"sentences {mean('past_sentences'):.2f}")


if __name__ == "__main__":
    main()
