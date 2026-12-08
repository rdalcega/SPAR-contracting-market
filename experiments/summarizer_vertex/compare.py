"""Does the summarizer write the same kind of summary through Vertex as it did through OpenRouter?

Re-sends a sample of pilot 8's real summarizer requests, unchanged, to Claude Sonnet 5.5 through Vertex AI (provider
vertex_claude, with the settings of configs/learning/market_deepseek.yaml), and compares each reply with the summary
OpenRouter returned for the same request: whether it was usable, its length, its tokens and its cost. It writes
pairs.md, every pair side by side for reading, and summary.json.

    python -m experiments.summarizer_vertex.compare --n 60 --cost-cap 5 --out runs/summarizer_vertex

Paid: about $0.013 a request at list price. Needs `gcloud auth login` and the model enabled in Model Garden.
"""

import argparse
import glob
import json
import os
import random
import statistics
from concurrent.futures import ThreadPoolExecutor

import yaml

from market import config, models

LOGS = "runs/learning/pilot8_*/g0*/*/seed_*/log.jsonl"
MARKET = "configs/learning/market_deepseek.yaml"


def sample(n, seed=0):
    """`n` summarizer calls of pilot 8 that OpenRouter answered, drawn evenly from its episodes."""
    calls = []
    for path in sorted(glob.glob(LOGS)):
        with open(path, encoding="utf-8") as f:
            calls += [r for r in map(json.loads, f) if r.get("type") == "summarizer_call" and r.get("reply")]
    return random.Random(seed).sample(calls, min(n, len(calls)))


def words(text):
    return len((text or "").split())


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=60)
    p.add_argument("--cost-cap", type=float, required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--parallel", type=int, default=8)
    a = p.parse_args(argv)
    spec = config.resolve(yaml.safe_load(open(MARKET, encoding="utf-8")))
    tracker = models.CostTracker(a.cost_cap)
    backend = models.backend(spec["models"]["summarizer"], spec["llm"], tracker)
    calls = sample(a.n)

    def ask(call):
        if tracker.reached():  # the cap stops the calls still to make; the rows so far are kept
            return None, f"not sent: cost cap ${a.cost_cap} reached"
        try:
            return backend.call(call["messages"]), None
        except models.CallFailed as e:
            return None, e.error

    with ThreadPoolExecutor(a.parallel) as pool:
        replies = list(pool.map(ask, calls))

    rows = []
    for call, (reply, error) in zip(calls, replies):
        old = call["reply"]
        rows.append({"openrouter": {"text": old["text"], "finish": old["finish_reason"], "in": old["input_tokens"],
                                    "out": old["output_tokens"], "reasoning_tokens": old["reasoning_tokens"],
                                    "cost": old["cost"], "served_by": old.get("served_by"),
                                    "thought": bool(old.get("reasoning"))},
                     "vertex": None if reply is None else {
                         "text": reply.text, "finish": reply.finish_reason, "in": reply.input_tokens,
                         "out": reply.output_tokens, "cost": reply.cost, "latency": reply.latency,
                         "thought": bool(reply.reasoning)},
                     "error": error, "covers": call["covers"]})
    ok = [r for r in rows if r["vertex"] and r["vertex"]["finish"] == "stop" and r["vertex"]["text"].strip()]
    ratio = [words(r["vertex"]["text"]) / max(1, words(r["openrouter"]["text"])) for r in ok]
    summary = {
        "requests": len(rows), "usable_vertex": len(ok),
        "usable_openrouter": sum(r["openrouter"]["finish"] == "stop" for r in rows),
        "failed": [r["error"] for r in rows if r["error"]],
        "finish_vertex": sorted({str(r["vertex"]["finish"]) for r in rows if r["vertex"]}),
        "words_median": {"openrouter": statistics.median(words(r["openrouter"]["text"]) for r in ok) if ok else None,
                         "vertex": statistics.median(words(r["vertex"]["text"]) for r in ok) if ok else None},
        "words_ratio_median": statistics.median(ratio) if ratio else None,
        "tokens_in_median": {"openrouter": statistics.median(r["openrouter"]["in"] for r in ok) if ok else None,
                             "vertex": statistics.median(r["vertex"]["in"] for r in ok) if ok else None},
        "tokens_out_median": {"openrouter": statistics.median(r["openrouter"]["out"] for r in ok) if ok else None,
                              "vertex": statistics.median(r["vertex"]["out"] for r in ok) if ok else None},
        "cost_mean": {"openrouter": statistics.mean(r["openrouter"]["cost"] for r in ok) if ok else None,
                      "vertex": statistics.mean(r["vertex"]["cost"] for r in ok) if ok else None},
        "thought_share": {"openrouter": statistics.mean(r["openrouter"]["thought"] for r in ok) if ok else None,
                          "vertex": statistics.mean(r["vertex"]["thought"] for r in ok) if ok else None},
        "latency_median_s": statistics.median(r["vertex"]["latency"] for r in ok) if ok else None,
        "spent": tracker.total,
    }
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    with open(os.path.join(a.out, "pairs.md"), "w", encoding="utf-8") as f:
        for k, r in enumerate(rows, 1):
            f.write(f"## {k} (covers {r['covers']} earlier messages)\n\n### OpenRouter\n\n{r['openrouter']['text']}\n\n"
                    f"### Vertex\n\n{(r['vertex'] or {}).get('text') or 'FAILED: ' + str(r['error'])}\n\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
