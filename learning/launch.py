"""Several runs at once in one process, with one cap on the episodes running at the same time across all of them.

    python -m learning.launch --max-episodes N SPEC.yaml [SPEC.yaml ...]

Each YAML file holds one run's spec (learning/loop.py) or a list of them. Every spec is checked before anything
runs. Each run goes in a thread of its own; every episode waits for a place under the shared cap, so the endpoint
never sees more than N episodes at once, whatever each run's own `parallel`. A run that pauses or stops (a provider
outage, an episode that keeps failing, its cost cap, a writer prompt over its context) does not stop the others; each stop is in that run's
ALERTS.txt. At the end each run's outcome is printed, and the exit status is 1 if any run stopped. Starting the same
command again resumes every run from where it stopped.

Runs of different arms may share seeds: each episode's instructions are keyed by its own folder (hook.py).
"""

import argparse
import os
import sys
import threading

import yaml

from .loop import check_spec, run_loop


def launch(specs, max_episodes, writer_factory=None):
    """Run every spec to its end or its stop. Returns {run name: "done" or "stopped: ..."}."""
    folders = [os.path.join(s["out"], s["name"]) for s in specs]
    if len(set(folders)) != len(folders):
        raise ValueError("two specs share a run folder (out and name)")
    if len({s["name"] for s in specs}) != len(specs):
        raise ValueError("two specs share a name")
    for s in specs:
        check_spec(s)  # a spec that cannot run stops the launch before anything is spent
    limiter = threading.BoundedSemaphore(max_episodes)
    outcomes = {}

    def one(spec):
        try:
            run_loop(spec, writer_factory, limiter)
            outcomes[spec["name"]] = "done"
        except Exception as e:  # recorded in the run's ALERTS.txt by run_loop; the other runs go on
            outcomes[spec["name"]] = f"stopped: {type(e).__name__}: {e}"

    threads = [threading.Thread(target=one, args=(s,), name=s["name"]) for s in specs]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return outcomes


def read_specs(paths):
    specs = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        specs += data if isinstance(data, list) else [data]
    return specs


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m learning.launch")
    parser.add_argument("--max-episodes", type=int, required=True,
                        help="episodes running at once across all runs (what the endpoint can serve)")
    parser.add_argument("specs", nargs="+", help="YAML files, each a run's spec or a list of specs")
    args = parser.parse_args(argv)
    if args.max_episodes < 1:
        parser.error("--max-episodes must be at least 1")
    outcomes = launch(read_specs(args.specs), args.max_episodes)
    for name, outcome in outcomes.items():
        print(f"{name}: {outcome}")
    return 1 if any(o != "done" for o in outcomes.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
