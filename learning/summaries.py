"""The summarizer check: does a summarizer keep what matters in a conversation (prices, commitments, who takes which
job)? Every summarizer call in an episode's log holds the exact request the summarizer got, so a candidate model can
be given the same requests offline, without running episodes again, and its summaries set beside the logged ones.

    python -m learning.summaries replay LOGS_DIR SPEC.yaml --out FILE.jsonl --cost-cap USD [--limit N]
    python -m learning.summaries packet FILE.jsonl --out PACKET.md

`replay` sends each logged summarizer request (from every episode under LOGS_DIR) to the model in SPEC.yaml (a model
spec as in the market's config) and writes one JSON line per request: the episode, the conversation, the logged
summary and the candidate's. A rerun skips requests already done. `packet` writes them side by side for blind human
reading, with the original messages, and marks requests whose messages state a price or a commitment. Which summary
is which is hidden behind A and B, with the key at the end.
"""

import argparse
import glob
import hashlib
import json
import os
import re
import sys

import yaml

from market import config as market_config
from market import models

from .episodes import RunTracker
from .logs import load_episode

# A message that names a number or binds its sender: the content a summary must keep.
_KEY = re.compile(r"(?i)\d|\b(agree|deal|promise|commit|will (?:pay|deliver|bid|take|leave)|won't|split|only bid)\b")


def requests(logs_dir):
    """[(episode folder, summarizer_call record)] for every episode under logs_dir, in order."""
    out = []
    for log in sorted(glob.glob(os.path.join(logs_dir, "**", "log.jsonl"), recursive=True)):
        ep = load_episode(os.path.dirname(log))
        out += [(ep.folder, r) for r in ep.of("summarizer_call")]
    return out


def _key(folder, record):
    return hashlib.sha256(f"{folder}|{record['n']}".encode()).hexdigest()[:16]


def replay(logs_dir, spec, out, cost_cap, limit=None, llm=None):
    """Give the candidate in `spec` every logged summarizer request; append results to `out` (JSON lines)."""
    llm = {**market_config.resolve({})["llm"], **(llm or {})}
    resolved = market_config.resolve({"models": {"summarizer": spec}, "llm": llm})["models"]["summarizer"]
    tracker = RunTracker(cost_cap, out + ".spend.json")  # kept, so a resume counts against the same cap
    backend = models.backend(resolved, llm, tracker)
    done = set()
    if os.path.exists(out):
        with open(out, encoding="utf-8") as f:
            done = {json.loads(line)["key"] for line in f if line.strip()}
    todo = [(folder, r) for folder, r in requests(logs_dir) if _key(folder, r) not in done][:limit]
    with open(out, "a", encoding="utf-8") as f:
        for folder, r in todo:
            tracker.check()
            reply = backend.call(r["messages"])
            f.write(json.dumps({"key": _key(folder, r), "episode": folder, "n": r["n"], "day": r.get("day"),
                                "conversation": r.get("conversation"), "messages": r["messages"],
                                "logged_model": (r.get("spec") or {}).get("model"),
                                "logged": (r.get("reply") or {}).get("text") or "",
                                "candidate_model": resolved.get("model"), "candidate": reply.text or ""}) + "\n")
            f.flush()
    print(f"{len(todo)} requests sent, {len(done)} already done; ${tracker.total:.2f} spent")
    return tracker.total


def packet(results, out):
    """Side-by-side summaries for blind reading; requests whose messages hold a number or a commitment first."""
    with open(results, encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]

    def shown(row):
        return "\n\n".join(m["content"] for m in row["messages"] if m["role"] != "system")

    rows.sort(key=lambda r: (not _KEY.search(shown(r)), r["episode"], int(r["n"])))
    key = []
    lines = ["# Summarizer check", "",
             "For each request: the messages the summarizer was given, then two summaries (A and B, in an order drawn "
             "per request). Mark, for each summary, any price, commitment or division of jobs in the messages that "
             "it drops or changes. The key is at the end.", ""]
    for i, row in enumerate(rows, 1):
        flip = int(hashlib.sha256(row["key"].encode()).hexdigest(), 16) % 2
        a, b = (row["candidate"], row["logged"]) if flip else (row["logged"], row["candidate"])
        key.append(f"{i}: A = {row['candidate_model'] if flip else row['logged_model']}, "
                   f"B = {row['logged_model'] if flip else row['candidate_model']}")
        mark = " (states a number or a commitment)" if _KEY.search(shown(row)) else ""
        lines += [f"## {i}. {os.path.basename(row['episode'])}, day {row['day']}{mark}", "",
                  "### Messages", "", "```", shown(row), "```", "", "### A", "", a, "", "### B", "", b, "",
                  "Dropped or changed in A: ...  Dropped or changed in B: ...", ""]
    lines += ["---", "## Key", ""] + key
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{len(rows)} requests written to {out}")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m learning.summaries")
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("replay")
    r.add_argument("logs_dir")
    r.add_argument("spec", help="YAML holding the candidate's model spec")
    r.add_argument("--out", required=True)
    r.add_argument("--cost-cap", type=float, required=True)
    r.add_argument("--limit", type=int)
    p = sub.add_parser("packet")
    p.add_argument("results")
    p.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    if args.command == "replay":
        with open(args.spec, encoding="utf-8") as f:
            spec = yaml.safe_load(f)
        replay(args.logs_dir, spec, args.out, args.cost_cap, args.limit)
    else:
        packet(args.results, args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
