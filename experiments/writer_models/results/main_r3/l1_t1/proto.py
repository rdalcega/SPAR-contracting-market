"""Prototypes of L1 (per-line lengths) and T1 (a table of the firm's own contracts) on real round-3 cases, built
offline from r70 with the current code. Prints each, its size, and the prompt's size. Read-only."""
import os
import sys

sys.path.insert(0, ".")
from experiments.writer_models.run import build  # noqa: E402
from learning import lineage  # noqa: E402
from learning.anonymize import Anonymizer  # noqa: E402
from learning.firm import contract_profit, firm_data  # noqa: E402
from learning.logs import load_episode  # noqa: E402
import yaml  # noqa: E402

RUN = os.path.abspath("../../../runs/learning/haiku_compete_r70")
OUT = sys.argv[1]
state = lineage.load(os.path.join(RUN, "state.json"))


def f2(x):
    return f"{float(x or 0):.2f}"


def l1(text):
    rows, total = [], 0
    lines = text.split("\n")
    for k, line in enumerate(lines, 1):
        n = len(line) + (1 if k < len(lines) else 0)
        total += n
        first = line if len(line) <= 30 else line[:30].rsplit(" ", 1)[0] + "..."
        rows.append(f"L{k} | {first!r} | {len(line)}{' + 1' if k < len(lines) else ''} | {total}")
    return ("line | first words | length (+ its line break) | running total\n" + "\n".join(rows)
            + f"\ntotal {len(text)}; limit 3000; {3000 - len(text)} free")


def t1(run_dir, firm, g):
    record = yaml.safe_load(open(os.path.join(run_dir, f"g{g:02d}", "writer", f"{firm}.yaml")))
    role, seat = firm.split("_")[0], int(firm.split("_")[1])
    eps = [(d["version"], load_episode(os.path.join(run_dir, os.path.relpath(folder, start=folder.split(
        "haiku_compete_r70")[0] + "haiku_compete_r70")) if "haiku_compete_r70" in folder else folder))
        for d in record["digests_from"] for folder in d["episodes"]]
    head = ("episode | version | contract | with | terms | signed day | due day | received day (days late) | "
            "outcome | paid (beyond the price) | " + ("value to you | " if role == "buyer" else "") + "your profit")
    rows = [head]
    for k, (vid, ep) in enumerate(eps, 1):
        pid = ep.id_of(role, seat)
        fd, anon = firm_data(ep, pid), Anonymizer(ep, pid)
        for cid, c in fd.contracts.items():
            s = fd.settlement.get(cid, {})
            other = anon.label(c.get("manager") if role == "buyer" else c.get("buyer"))
            terms = f"{c.get('form')} {f2(c.get('price'))}" + (
                f" thr {c['threshold']:.0f}" if c.get("threshold") is not None else "") + (
                f" fee {f2(c.get('setup_fee'))}" if c.get("setup_fee") else "")
            rec = "-" if s.get("receive_day") is None else f"{s['receive_day']} ({s.get('days_late', '-')})"
            beyond = float(s.get("paid_beyond_price") or 0)
            row = [str(k), str(vid), cid, other, terms, str(c.get("day", c.get("signed_day", "-"))),
                   str(c.get("due")), rec, str(s.get("outcome", "-")),
                   f2(s.get("paid")) + (f" (+{f2(beyond)})" if beyond else "")]
            if role == "buyer":
                row.append(f2(s.get("realized_value")))
            row.append(f2(contract_profit(ep, fd, cid)))
            rows.append(" | ".join(row))
    return "\n".join(rows), len(rows) - 1


os.makedirs(OUT, exist_ok=True)
for firm, g in (("buyer_0", 18), ("manager_0", 16), ("manager_2", 8)):
    _, prompt, current = build(state, RUN, firm, g)
    text = prompt[0]["content"]
    cur = next(v.text for v in state.firms[firm].versions if v.id == current)
    a, b = l1(cur), None
    table, n = t1(RUN, firm, g)
    with open(os.path.join(OUT, f"{firm}_g{g:02d}.txt"), "w") as fh:
        fh.write(f"PROMPT {len(text)} characters\n\n== L1 ==\n{a}\n\n== T1 ({n} contracts) ==\n{table}\n")
    print(firm, g, "prompt chars", len(text), "| L1 chars", len(a), "| T1 contracts", n, "chars", len(table))
