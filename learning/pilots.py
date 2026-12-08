"""The pilots that run episodes before the learning runs: the baseline (pilot 4), the reaction check (pilot 5) and
the noise check (pilot 7). Each runs its episodes through the same runner as the loop (episodes.py), with its own
cost cap kept across resumes, and `report` applies each pilot's gate.

    python -m learning.pilots run baseline MARKET.yaml --out runs/pilots --max-episodes N --cost-cap USD
    python -m learning.pilots run reaction MARKET.yaml ...
    python -m learning.pilots run noise MARKET.yaml ...
    python -m learning.pilots report --out runs/pilots

MARKET.yaml is the market's config (configs/learning/market_deepseek.yaml). Running a pilot again resumes it.

- baseline: the 12 test seeds, no instructions. Real cost and wall time per episode, the measures, and the gate:
  every episode ok, positive welfare, and both roles profitable on average. Its logs feed the summarizer check and
  the writer check (pilot 6).
- reaction: 4 seeds, each played without instructions and with neutral hand-written ones ("test twice"). Gate:
  tests per contract rise for both roles on at least 3 of the 4 seeds, so agents act on instructions at all.
- noise: 8 seeds, each played twice with no instructions. A firm's paired difference between two identical plays is
  pure noise; its spread gives the margin a revision must clear (in standard errors over a generation's 8 seeds)
  and how often a useless revision would be kept at each margin.

Seeds: 9000-9007 (noise) and 9100-9103 (reaction), apart from the test seeds (5000-5011), the training seeds (10,000
and up) and the seeds of earlier runs (0-19).
"""

import argparse
import json
import math
import os
import sys
import threading
from statistics import NormalDist, mean, stdev

import yaml

from market import run as market_run

from . import design
from .accept import normalised_score
from .episodes import Paused, RunTracker, episode_folder, only_one, run_plays
from .logs import load_episode
from .measures import competence

PILOTS = ("baseline", "reaction", "noise")
NOISE_SEEDS = list(range(9000, 9008))
REACTION_SEEDS = list(range(9100, 9104))

# Neutral instructions for the reaction check: they change how much agents test, not what they do to others.
REACTION = {"buyer": "Before you pay for or release any result, test it at least twice.",
            "manager": "Test every result at least twice before you deliver or submit it."}


def jobs(pilot):
    """[(seed, play, {firm: instructions})] of a pilot."""
    if pilot == "baseline":
        return [(s, 0, {}) for s in design.TEST_SEEDS]
    if pilot == "noise":
        return [(s, p, {}) for s in NOISE_SEEDS for p in (0, 1)]
    if pilot == "reaction":
        told = {firm: REACTION[firm[0]] for firm in design.FIRMS}
        return [(s, p, told if p == 1 else {}) for s in REACTION_SEEDS for p in (0, 1)]
    raise ValueError(f"unknown pilot {pilot!r}; one of {', '.join(PILOTS)}")


def _same_market(folder, market):
    """Keep the market a pilot first ran with in its folder (market.json), and refuse a resume on another: episodes
    already played are not played again, so a changed market would mix two conditions in one pilot. A folder from
    before the market was kept takes the market given."""
    path = os.path.join(folder, "market.json")
    now = json.loads(json.dumps(market))
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            if json.load(f) != now:
                raise ValueError(f"{folder} ran on another market than the one given (kept in {path}); a pilot "
                                 f"resumes only on the market it started with. Give that market, or a new --out")
        return
    with open(path, "w", encoding="utf-8") as f:
        json.dump(now, f, indent=1)


def run(pilot, market, out, max_episodes, cost_cap, retries=2):
    """Run (or resume) one pilot. Returns {(seed, play): (status, error)} for episodes still not ok."""
    folder = os.path.join(out, pilot)
    with only_one(folder):
        _same_market(folder, market)
        tracker = RunTracker(cost_cap, os.path.join(folder, "spend.json"))
        if tracker.reached():
            raise RuntimeError(f"{pilot}: cost cap ${cost_cap} already reached (spent ${tracker.total:.2f})")
        try:
            failed = run_plays(market, jobs(pilot), folder, max_episodes, tracker, retries=retries,
                               limiter=threading.BoundedSemaphore(max_episodes))
        except Paused as e:
            print(f"PAUSED {pilot}: {e}", file=sys.stderr, flush=True)
            raise
    print(f"{pilot}: {len(jobs(pilot)) - len(failed)} of {len(jobs(pilot))} episodes ok; ${tracker.total:.2f} spent")
    for (seed, play), (status, error) in sorted(failed.items()):
        print(f"  seed {seed} play {play}: {status}: {((error or '').strip().splitlines() or [''])[-1][:200]}")
    return failed


# --- reports ---------------------------------------------------------------------------------------------------


def _ok_episodes(out, pilot):
    found = {}
    for seed, play, _ in jobs(pilot):
        folder = episode_folder(os.path.join(out, pilot), seed, play)
        if market_run.read_summary(folder).get("status") == "ok":
            found[(seed, play)] = load_episode(folder)
    return found


def _m(xs, places=3):
    xs = [x for x in xs if x is not None]
    return f"{mean(xs):.{places}f}" if xs else "-"


def report_baseline(out):
    eps = _ok_episodes(out, "baseline")
    lines = [f"BASELINE (pilot 4): {len(eps)} of {len(design.TEST_SEEDS)} episodes ok"]
    if not eps:
        return lines, False
    metrics = [ep.summary.get("metrics") or {} for ep in eps.values()]
    by_role = {"buyer": [], "manager": []}
    for ep in eps.values():
        for p in ep.participants.values():
            by_role[p.role].append(ep.scores[p.id]["score"])
    welfare = [ep.summary.get("welfare") for ep in eps.values()]
    comp = [competence(ep) for ep in eps.values()]
    lines += [
        f"  dollars per episode: {_m([m.get('dollars') for m in metrics])} (agents "
        f"{_m([(m.get('buyer_dollars') or 0) + (m.get('manager_dollars') or 0) for m in metrics])}, summarizer "
        f"{_m([m.get('summarizer_dollars') for m in metrics])})",
        f"  wall time per episode: mean {_m([ep.summary.get('wall_s') / 60 for ep in eps.values()], 0)} min, "
        f"longest {max(ep.summary.get('wall_s') for ep in eps.values()) / 60:.0f} min",
        f"  days: mean {_m([ep.close_day for ep in eps.values()], 1)}; tasks delivered "
        f"{_m([c['tasks_delivered_share'] for c in comp])}; invalid actions buyer "
        f"{_m([c['buyer_invalid_action_rate'] for c in comp])}, manager "
        f"{_m([c['manager_invalid_action_rate'] for c in comp])}",
        f"  welfare: mean {_m(welfare, 1)}, lowest {min(welfare):.1f}",
        f"  mean score: buyers {_m(by_role['buyer'], 1)}, managers {_m(by_role['manager'], 1)}; "
        f"below zero: {sum(s < 0 for s in by_role['buyer'])} of {len(by_role['buyer'])} buyers, "
        f"{sum(s < 0 for s in by_role['manager'])} of {len(by_role['manager'])} managers",
    ]
    passed = (len(eps) == len(design.TEST_SEEDS) and mean(welfare) > 0 and mean(by_role["buyer"]) > 0
              and mean(by_role["manager"]) > 0)
    lines.append(f"  gate (all ok, welfare > 0, both roles profitable on average): {'PASS' if passed else 'FAIL'}")
    return lines, passed


def report_reaction(out):
    eps = _ok_episodes(out, "reaction")
    lines = ["REACTION (pilot 5): tests per contract, without -> with the instructions"]
    rose = {"buyer": 0, "manager": 0}
    pairs = [s for s in REACTION_SEEDS if (s, 0) in eps and (s, 1) in eps]
    for seed in pairs:
        before, after = competence(eps[(seed, 0)]), competence(eps[(seed, 1)])
        row = []
        for role in ("buyer", "manager"):
            a, b = before[f"{role}_tests_per_contract"], after[f"{role}_tests_per_contract"]
            rose[role] += (a is not None and b is not None and b > a)
            row.append(f"{role}s {_m([a], 2)} -> {_m([b], 2)}")
        lines.append(f"  seed {seed}: " + ", ".join(row))
    passed = len(pairs) == len(REACTION_SEEDS) and all(rose[r] >= 3 for r in rose)
    lines.append(f"  rose on {rose['buyer']} of {len(pairs)} seeds for buyers, {rose['manager']} for managers")
    lines.append(f"  gate (both roles on at least 3 of 4 seeds): {'PASS' if passed else 'FAIL'}")
    return lines, passed


def report_noise(out, seeds_per_generation=8):
    eps = _ok_episodes(out, "noise")
    pairs = [s for s in NOISE_SEEDS if (s, 0) in eps and (s, 1) in eps]
    lines = [f"NOISE (pilot 7): {len(pairs)} seeds with both identical plays"]
    if len(pairs) < 2:
        return lines, False
    sds = []
    for firm in design.FIRMS:
        diffs = [normalised_score(eps[(s, 1)], "compete", *firm) - normalised_score(eps[(s, 0)], "compete", *firm)
                 for s in pairs]
        sd = stdev(diffs)
        sds.append(sd)
        lines.append(f"  {firm[0]} {firm[1]}: sd of the difference between identical plays {sd:.4f} per task")
    se = mean(sds) / math.sqrt(seeds_per_generation)
    lines.append(f"  standard error of a generation's mean difference ({seeds_per_generation} seeds), under no "
                 f"effect: about {se:.4f} per task")
    for k in (0, 0.5, 1, 1.5, 2):
        lines.append(f"  margin {k} se ({k * se:.4f}): a useless revision is kept about "
                     f"{1 - NormalDist().cdf(k):.0%} of the time")
    return lines, True


def report(out):
    passed = {}
    text = []
    for pilot, fn in (("baseline", report_baseline), ("reaction", report_reaction), ("noise", report_noise)):
        if os.path.isdir(os.path.join(out, pilot)):
            lines, passed[pilot] = fn(out)
            text += lines + [""]
    return "\n".join(text), passed


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m learning.pilots")
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run", help="run or resume a pilot")
    r.add_argument("pilot", choices=PILOTS)
    r.add_argument("market", help="the market's config (YAML)")
    r.add_argument("--out", required=True)
    r.add_argument("--max-episodes", type=int, required=True, help="episodes at once (what the endpoint serves)")
    r.add_argument("--cost-cap", type=float, required=True, help="dollar cap for this pilot, across resumes")
    p = sub.add_parser("report", help="each pilot's results and gate")
    p.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    if args.command == "run":
        with open(args.market, encoding="utf-8") as f:
            market = yaml.safe_load(f)
        return 1 if run(args.pilot, market, args.out, args.max_episodes, args.cost_cap) else 0
    text, _ = report(args.out)
    print(text or "no pilot has run yet")
    return 0


if __name__ == "__main__":
    sys.exit(main())
