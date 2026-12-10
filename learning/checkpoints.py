"""The checkpoint check: a run's firms as they stood after chosen generations, played on the same fixed seeds, to see
whether the market changed with the instructions and not with the seed draws (each generation of a run plays seeds
of its own, so a run's own episodes cannot tell those apart).

    python -m learning.checkpoints run RUN_DIR --after 0 4 8 14 --out runs/checkpoints/NAME --max-episodes N --cost-cap USD
    python -m learning.checkpoints report --out runs/checkpoints/NAME

RUN_DIR is a learning run's folder (runs/learning/<name>, with its state.json). A checkpoint "after generation g" is
every firm's current version once generation g was decided: the versions generation g + 1 played as current. After 0
is the starting version, no instructions at all. Every checkpoint plays every seed once, all five firms on that
checkpoint's versions, on the run's own market unless --market gives another. The episode of checkpoint g on seed s
is `s<seed>_p<g>` under --out.

Seeds: 9200 and up (--seeds of them, 12 by default), apart from the pilots' (9000-9007, 9100-9103), the test seeds
(5000-5011, kept for the main runs' final evaluation, so choosing G does not draw on them) and the training seeds.

Running the same command again resumes, with the spend kept against the same cap (episodes.py). A resume must name
the same run, checkpoints, versions, seeds and market (kept in check.json and market.json); more checkpoints or seeds
are a new --out. `report` compares each checkpoint with the first one given, paired by seed.
"""

import argparse
import hashlib
import json
import math
import os
import sys
import threading
from statistics import mean, stdev

import yaml

from market import run as market_run

from . import design, lineage
from .accept import normalised_score
from .episodes import Paused, RunTracker, episode_folder, only_one, run_plays
from .logs import load_episode
from .objective import market_score
from .pilots import _same_market

SEED_BASE = 9200


def seeds(n):
    if not 2 <= n <= 100:
        raise ValueError("between 2 and 100 seeds")
    return [SEED_BASE + i for i in range(n)]


def versions_after(state, g):
    """{firm: version id} of every firm's current version once generation g was decided."""
    if not 0 <= g <= state.generation:
        raise ValueError(f"the run has decided generations 0 to {state.generation}, not {g}")
    if g == state.generation and state.step != "decided" and g > 0:
        raise ValueError(f"generation {g} of the run is not decided yet")
    out = {}
    for firm in design.FIRMS:
        fs = state.firms[lineage.firm_key(firm)]
        kept = [v.id for v in fs.versions if v.kept and v.generation <= g]
        out[firm] = max(kept) if kept else 0
    return out


def _digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def plan(run_dir, after, n_seeds):
    """(check, jobs): what is played, as kept in check.json, and [(seed, g, {firm: text})] for run_plays."""
    state = lineage.load(os.path.join(run_dir, "state.json"))
    if len(set(after)) != len(after) or not after:
        raise ValueError("give each checkpoint once")
    picked = {g: versions_after(state, g) for g in after}
    texts = {g: {firm: state.firms[lineage.firm_key(firm)].version(v).text for firm, v in ids.items()}
             for g, ids in picked.items()}
    check = {"run": os.path.normpath(run_dir), "after": list(after), "seeds": seeds(n_seeds),
             "versions": {str(g): {lineage.firm_key(f): {"id": v, "sha": _digest(texts[g][f])}
                                   for f, v in ids.items()} for g, ids in picked.items()}}
    jobs = [(s, g, texts[g]) for g in after for s in check["seeds"]]
    return check, jobs


def _same_check(folder, check):
    path = os.path.join(folder, "check.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            if json.load(f) != check:
                raise ValueError(f"{folder} holds another check (kept in {path}): a resume plays the same run, "
                                 f"checkpoints, versions and seeds. Give those, or a new --out")
        return
    with open(path, "w", encoding="utf-8") as f:
        json.dump(check, f, indent=1)


def run_market(run_dir):
    """The market the run played on, as a mapping."""
    market = lineage.load(os.path.join(run_dir, "state.json")).spec["market"]
    if isinstance(market, str):
        with open(market, encoding="utf-8") as f:
            market = yaml.safe_load(f)
    return market


def run(run_dir, after, out, max_episodes, cost_cap, n_seeds=12, market=None, retries=2):
    """Play (or resume) the check. Returns {(seed, g): (status, error)} for episodes still not ok."""
    check, jobs = plan(run_dir, after, n_seeds)
    market = market if market is not None else run_market(run_dir)
    with only_one(out):
        _same_check(out, check)
        _same_market(out, market)
        tracker = RunTracker(cost_cap, os.path.join(out, "spend.json"))
        if tracker.reached():
            raise RuntimeError(f"checkpoints: cost cap ${cost_cap} already reached (spent ${tracker.total:.2f})")
        try:
            failed = run_plays(market, jobs, out, max_episodes, tracker, retries=retries,
                               limiter=threading.BoundedSemaphore(max_episodes))
        except Paused as e:
            print(f"PAUSED checkpoints: {e}", file=sys.stderr, flush=True)
            raise
    print(f"checkpoints: {len(jobs) - len(failed)} of {len(jobs)} episodes ok; ${tracker.total:.2f} spent")
    for (seed, g), (status, error) in sorted(failed.items()):
        print(f"  seed {seed} after {g}: {status}: {((error or '').strip().splitlines() or [''])[-1][:200]}")
    return failed


# --- the report ------------------------------------------------------------------------------------------------


def measures(ep):
    """Per task: the market's welfare and score, the trade, and each firm's own score (as the compete arm judges
    it)."""
    m = ep.summary["metrics"]
    tasks = ep.of("task")
    n = len(tasks)
    signed = {c["task"] for c in ep.summary.get("settlement") or []}
    post_task = {p["post"]: p.get("task") for p in ep.of("post")}
    bid_on = {post_task.get(b.get("post")) for b in ep.of("bid") if b.get("verb") == "placed"}
    abandoned = sum(c["outcome"] == "closed_late" and not c["deliveries"] for c in ep.summary.get("settlement") or [])
    out = {"welfare per task": ep.summary["welfare"] / n, "market score per task": market_score(ep)["score"] / n,
           "tasks done": m["tasks_done"] / n, "no bid": sum(t["task"] not in bid_on for t in tasks) / n,
           "bids, none signed": sum(t["task"] in bid_on and t["task"] not in signed for t in tasks) / n,
           "abandoned after signing": abandoned / n, "value per task": m["value_obtained"] / n}
    for role, seat in design.FIRMS:
        out[f"{role} {seat}"] = normalised_score(ep, "compete", role, seat)
    return out


def _se(xs):
    return stdev(xs) / math.sqrt(len(xs)) if len(xs) >= 2 else float("nan")


def report(out):
    with open(os.path.join(out, "check.json"), encoding="utf-8") as f:
        check = json.load(f)
    after, all_seeds = check["after"], check["seeds"]
    got = {}
    for g in after:
        for s in all_seeds:
            folder = episode_folder(out, s, g)
            if market_run.read_summary(folder).get("status") == "ok":
                got[(s, g)] = measures(load_episode(folder))
    lines = [f"CHECKPOINTS of {check['run']}: after generations {', '.join(map(str, after))}, "
             f"{len(all_seeds)} seeds ({all_seeds[0]}-{all_seeds[-1]}); {len(got)} of {len(after) * len(all_seeds)} "
             f"episodes ok"]
    for g in after:
        ids = ", ".join(f"{k} v{v['id']}" for k, v in check["versions"][str(g)].items())
        lines.append(f"  after {g}: {ids}")
    base = after[0]
    complete = [s for s in all_seeds if all((s, g) in got for g in after)]
    if len(complete) < 2:
        return "\n".join(lines + ["  fewer than 2 seeds have every checkpoint: nothing to compare yet"])
    lines.append(f"  {len(complete)} seeds with every checkpoint; mean (difference from after {base}, paired by "
                 f"seed, with its standard error)")
    for key in got[(complete[0], base)]:
        cells = []
        for g in after:
            xs = [got[(s, g)][key] for s in complete]
            if xs and all(x is not None for x in xs):
                if g == base:
                    cells.append(f"{g}: {mean(xs):.3f}")
                else:
                    d = [got[(s, g)][key] - got[(s, base)][key] for s in complete]
                    cells.append(f"{g}: {mean(xs):.3f} ({mean(d):+.3f} ± {_se(d):.3f})")
        lines.append(f"  {key}: " + "; ".join(cells))
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m learning.checkpoints")
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run", help="play or resume the check")
    r.add_argument("run_dir", help="the learning run's folder (runs/learning/<name>)")
    r.add_argument("--after", type=int, nargs="+", required=True, help="the generations after which to play")
    r.add_argument("--out", required=True)
    r.add_argument("--seeds", type=int, default=12)
    r.add_argument("--market", help="another market config (YAML) than the run's own")
    r.add_argument("--max-episodes", type=int, required=True, help="episodes at once (what the endpoint serves)")
    r.add_argument("--cost-cap", type=float, required=True, help="dollar cap for the check, across resumes")
    p = sub.add_parser("report", help="each checkpoint against the first, paired by seed")
    p.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    if args.command == "run":
        market = None
        if args.market:
            with open(args.market, encoding="utf-8") as f:
                market = yaml.safe_load(f)
        failed = run(args.run_dir, args.after, args.out, args.max_episodes, args.cost_cap, args.seeds, market)
        return 1 if failed else 0
    print(report(args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
