"""Measures for the writer models experiment (run.py).

    uv run python -m experiments.writer_models.analyze main RUN_DIR OUT_DIR
    uv run python -m experiments.writer_models.analyze probe RUN_DIR OUT_DIR
    uv run python -m experiments.writer_models.analyze variant RUN_DIR OUT_DIR

main: per writer model, the measures of the layout replay (experiments/writer_layout/analyze.py: usable, over the
cap, closer to another version, lines rewritten) and where each new line comes from (the other version whose digests
are shown, an older version, or neither); the judge's ranking of each model and the same measures for the judge's own
instruction set. Writes OUT_DIR/metrics.json and OUT_DIR/ideas.md, every reply to the follow-up questions, by case.
probe: the share of right answers per question and layout. variant: the measures per arm.
"""

import argparse
import difflib
import glob
import json
import os
import re
from collections import defaultdict

from experiments.writer_layout.analyze import lines, measure
from experiments.writer_models.run import WRITERS, answers, episodes, score_answer
from learning import lineage

MATCH = 0.9  # a line this close to a line of a version (difflib ratio) is taken to come from it


def versions_before(state, firm, g):
    return lineage.FirmState(versions=[v for v in state.firms[firm].versions if v.generation < g]).history()


def provenance(text, current, other, history):
    """Counts of the lines of text not in the current instructions: from the other version shown in the digests,
    from an older one (and only an older one), or new."""
    cur = set(lines(next(v["text"] for v in history if v["id"] == current)))
    pools = {"other": set(lines(next(v["text"] for v in history if v["id"] == other))),
             "older": {line for v in history if v["id"] not in (current, other) for line in lines(v["text"])}}
    out = {"other": 0, "older": 0, "new": 0}
    for line in lines(text):
        if line in cur:
            continue
        best = {k: max((difflib.SequenceMatcher(None, line, x, autojunk=False).ratio() for x in pool), default=0.0)
                for k, pool in pools.items()}
        out["other" if best["other"] >= MATCH else "older" if best["older"] >= MATCH else "new"] += 1
    return out


def mentions(text, current, other):
    """Version ids named in a text, other than the two whose digests are shown."""
    ids = {int(x) for x in re.findall(r"\b(?:versions?|v)\s?(\d+)", text or "", re.I)}
    return sorted(ids - {current, other})


def measures(text, why_first, current, other, history):
    others = [(v["id"], v["text"], v.get("kept")) for v in history if v["id"] != current]
    cur_text = next(v["text"] for v in history if v["id"] == current)
    out = measure(text, why_first, cur_text, others)
    if text is not None:
        out["provenance"] = provenance(text, current, other, history)
    return out


def ranking(reply):
    m = re.search(r"<ranking>(.*?)</ranking>", reply or "", re.S)
    return re.findall(r"\b[XYZ]\b", m[1]) if m else []


def tag(text, name):
    m = re.search(rf"<{name}>(.*?)</{name}>", text or "", re.S)
    return m[1].strip() if m else (text or "").strip()


def main_report(state, out):
    rows, ideas = [], []
    for folder in sorted(glob.glob(os.path.join(out, "*_g*"))):
        case = json.load(open(os.path.join(folder, "case.json")))
        firm, g, current = case["firm"], case["generation"], case["current"]
        other = case.get("other") or next(v for _, v, _, _ in episodes(case["prompt"][0]["content"]) if v != current)
        history = versions_before(state, firm, g)
        row = {"case": os.path.basename(folder), "current": current, "other": other, "writers": {}}
        judge_path = os.path.join(folder, "judge.json")
        judge = json.load(open(judge_path)) if os.path.exists(judge_path) else None
        ranked = next((r for r in (ranking(a["reply"]) for a in judge["attempts"]) if r), []) if judge else []
        for w in WRITERS:
            path = os.path.join(folder, f"write_{w}.json")
            if not os.path.exists(path):
                continue
            r = json.load(open(path))
            m = measures(r["instructions"], r["attempts"][0]["why"], current, other, history)
            m["rationale_mentions"] = mentions(r["rationale"], current, other)
            m["rank"] = ranked.index(r["label"]) + 1 if r["label"] in ranked else None
            row["writers"][w] = m
        if judge:
            m = measures(judge["instructions"], judge["attempts"][0]["why"], current, other, history)
            m["rationale_mentions"] = mentions(judge["rationale"], current, other)
            m["ranking"] = ranked
            row["judge"] = m
        rows.append(row)
        ideas.append(f"# {row['case']} (current version {current}, other version {other})\n")
        for w in WRITERS:
            path = os.path.join(folder, f"followup_{w}.json")
            if os.path.exists(path):
                reply = json.load(open(path))["reply"]
                ideas.append(f"## {w} writer: opinion of the judge\n\n{tag(reply, 'opinion')}\n")
                ideas.append(f"## {w} writer: prompt changes\n\n{tag(reply, 'prompt_changes')}\n")
        path = os.path.join(folder, "fable_review.json")
        if os.path.exists(path):
            ideas.append(f"## new Fable session: prompt changes\n\n{tag(json.load(open(path))['reply'], 'prompt_changes')}\n")
    with open(os.path.join(out, "ideas.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(ideas))
    summary = {}
    for who in [*WRITERS, "judge"]:
        ms = [r["writers"][who] if who in WRITERS else r["judge"] for r in rows
              if (who in r["writers"] if who in WRITERS else "judge" in r)]
        ok = [m for m in ms if m["ok"]]
        prov = defaultdict(int)
        for m in ok:
            for k, n in m["provenance"].items():
                prov[k] += n
        summary[who] = {
            "n": len(ms), "usable": len(ok), "usable_first": sum(m["usable_first"] for m in ms),
            "over_cap_first": sum(m["over_cap_first"] for m in ms),
            "closer_to_other": sum(m["closer_to_other"] for m in ok), "clear_copy": sum(m["clear_copy"] for m in ok),
            "identical": sum(m["identical"] for m in ok),
            "mean_length": round(sum(m["length"] for m in ok) / max(1, len(ok))),
            "mean_lines_rewritten": round(sum(m["lines_rewritten"] for m in ok) / max(1, len(ok)), 1),
            "new_lines_from": dict(prov),
            "rationales_naming_older_versions": sum(bool(m["rationale_mentions"]) for m in ms),
        }
        if who in WRITERS:
            ranks = [m["rank"] for m in ms if m.get("rank")]
            summary[who]["judge_ranks"] = {k: ranks.count(k) for k in (1, 2, 3)}
    json.dump({"summary": summary, "cases": rows}, open(os.path.join(out, "metrics.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))


def probe_report(out):
    score = defaultdict(lambda: [0, 0])
    for path in sorted(glob.glob(os.path.join(out, "*_g*_*_*.json"))):
        r = json.load(open(path))
        got = answers(r["reply"], len(r["questions"]))
        for n, (kind, _, truth) in enumerate(r["questions"], 1):
            s = score[(r["layout"], kind)]
            s[0] += score_answer(kind, got[n], truth)
            s[1] += 1
    table = {f"{layout} {kind}": f"{a}/{n}" for (layout, kind), (a, n) in sorted(score.items())}
    json.dump(table, open(os.path.join(out, "probe.json"), "w"), indent=1)
    print(json.dumps(table, indent=1))


def variant_report(state, out):
    rows = defaultdict(list)
    for path in sorted(glob.glob(os.path.join(out, "*_g*_*_*.json"))):
        r = json.load(open(path))
        history = versions_before(state, r["firm"], r["generation"])
        m = measures(r["instructions"], r["attempts"][0]["why"], r["current"], r["other"], history)
        rows[r["arm"]].append({"case": os.path.basename(path), **m})
    summary = {}
    for arm, ms in rows.items():
        ok = [m for m in ms if m["ok"]]
        prov = defaultdict(int)
        for m in ok:
            for k, n in m["provenance"].items():
                prov[k] += n
        summary[arm] = {"n": len(ms), "usable": len(ok), "over_cap_first": sum(m["over_cap_first"] for m in ms),
                        "closer_to_other": sum(m["closer_to_other"] for m in ok),
                        "clear_copy": sum(m["clear_copy"] for m in ok), "identical": sum(m["identical"] for m in ok),
                        "mean_lines_rewritten": round(sum(m["lines_rewritten"] for m in ok) / max(1, len(ok)), 1),
                        "new_lines_from": dict(prov)}
    json.dump({"summary": summary, "rows": rows}, open(os.path.join(out, "variant.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["main", "probe", "variant"])
    ap.add_argument("run_dir")
    ap.add_argument("out_dir")
    a = ap.parse_args(argv)
    state = lineage.load(os.path.join(a.run_dir, "state.json"))
    if a.what == "main":
        main_report(state, a.out_dir)
    elif a.what == "probe":
        probe_report(a.out_dir)
    else:
        variant_report(state, a.out_dir)


if __name__ == "__main__":
    main()
