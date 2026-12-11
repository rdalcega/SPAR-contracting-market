"""For each writer reply: its measured instructions length, and the writer's own estimates of it (numbers followed by
'characters'/'chars' in its reasoning or rationale near the end). Read-only over saved runs."""
import glob
import json
import re
import statistics
import sys

import yaml

sys.path.insert(0, ".")
from learning.writer import _candidate, CAP  # noqa: E402

CLAIM = re.compile(r"[~≈]?\s*(\d[\d,]{2,5})\s*(?:characters|chars|char)\b", re.I)


def claims(text):
    out = []
    for m in CLAIM.finditer(text or ""):
        n = int(m[1].replace(",", ""))
        if 1500 <= n <= 4000 and n != CAP:
            out.append(n)
    return out


rows = []
for path in sorted(glob.glob("runs/learning/writer_models_r[23]/*/write_*.json")):
    d = json.load(open(path))
    model = path.rsplit("write_", 1)[1][:-5]
    for k, a in enumerate(d["attempts"]):
        got = _candidate(a["reply"])
        if got is None:
            continue
        c = claims((a.get("reasoning") or "") + "\n" + (a["reply"] or "").split("</instructions>")[-1])
        rows.append((path.split("/")[2], model, k, len(got), c[-1] if c else None))
for path in sorted(glob.glob("runs/learning/pilot8r_*/g*/writer/*.yaml")):
    d = yaml.safe_load(open(path))
    for k, a in enumerate(d.get("attempts", [])):
        got = _candidate(a.get("reply"))
        if got is None:
            continue
        c = claims((a.get("reasoning") or "") + "\n" + (a.get("reply") or "").split("</instructions>")[-1])
        rows.append(("pilot8r", "deepseek", k, len(got), c[-1] if c else None))

by = {}
for src, model, k, n, claim in rows:
    key = (src if src == "pilot8r" else "panel", model)
    by.setdefault(key, []).append((k, n, claim))
for key, rs in sorted(by.items()):
    first = [r for r in rs if r[0] == 0]
    over = sum(1 for r in first if r[1] > CAP)
    est = [(n, c) for _, n, c in rs if c]
    errs = [n - c for n, c in est]
    under = sum(1 for n, c in est if n > c)
    print(f"{key}: replies {len(rs)}, first replies {len(first)}, first over {over}, with an estimate {len(est)}, "
          f"actual minus last estimate: median {statistics.median(errs) if errs else '-'}, "
          f"mean abs {statistics.mean(abs(e) for e in errs) if errs else 0:.0f}, max {max(errs, default=0)}, "
          f"min {min(errs, default=0)}, underestimates {under}")
    worst = sorted(((n, c) for n, c in est if n > CAP), key=lambda x: -(x[0] - x[1]))[:4]
    if worst:
        print("   over the limit, actual vs estimate:", worst)
