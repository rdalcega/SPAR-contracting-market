"""The learning loop of one run: a starting batch, then generations of write, play and decide.

    python -m learning.loop SPEC.yaml          (one run; several runs at once: learning/launch.py)

A run's spec (YAML) holds:
  name                 the run's folder under `out`
  arm                  compete | sham | welfare (main arms, messages on) | compete_no_messages (ablation; its
                       market must have message_channels off)
  run                  the run's index within its arm (sets its training seeds; arms share seeds)
  generations          how many generations after the starting batch
  seeds_per_generation 8 (the balanced table); another number gives a random balanced table
  margin, margin_in_se keep a revision when its mean difference > margin (x its standard error if margin_in_se)
                       (the main runs: margin 0, learning/README.md, "How revisions are judged")
  sham_p               the sham arm's probability of keeping a revision
  yoke                 sham only: the name of another run in the same `out` (compete or welfare, normally the one
                       with the same `run`) whose decisions this run copies in place of the coin: each firm keeps
                       its revision in generation g exactly when the same firm did there, so the sham changes
                       versions as often as that run. sham_p is then unused. The run waits for that generation's
                       decision before deciding its own, so both should be launched together (default: none)
  loss_weight          welfare arm: the extra weight on participants' losses in the market's score (default 1:
                       every credit lost counts twice; objective.py)
  digests              digests in each writer prompt (default 8). After a test, in every arm but sham: half from
                       each version of the test (the current one takes the odd one). Otherwise (sham, generation 1, or
                       a firm that had no challenger): all from the current version's plays. At most
                       seeds_per_generation (a version of a test played one play a seed), so that every arm reads
                       the same number, and the same opening
  market               the market's config as a mapping (models, message_channels, ...), as in the market's YAML,
                       or the path of that YAML (configs/learning/market_deepseek.yaml)
  writer               "mock" (free, for dry runs) or a model spec as in the market's config
  writer_context_tokens
                       the writer model's context window on its endpoint; required for a real writer. Each prompt
                       is checked against it, with the writer's max_tokens kept for the reply, before it is sent
  parallel             episodes of this run at the same time (default: a whole generation, 2 x seeds)
  episode_retries      times a failed episode is run again from its checkpoint (default 2). A generation ends only
                       when every one of its episodes is ok: one still failing after its retries pauses the run,
                       and the same command resumes it once the cause is fixed. No seed is ever dropped
  cost_cap_usd         dollar cap on all calls of this run (agents' and the writer's), across invocations: the
                       spend is kept in <out>/<name>/spend.json, so a resume goes on counting from it. Not a hard
                       ceiling: the cap is checked before each call, as the market does, so the calls already under
                       way when it is reached (about one round of each running episode) still finish and count
  out                  root folder

The run resumes from its state file after a stop at any step. Anything that needs a look (episodes retried,
writer replies that could not be used, a pause or a stop) is printed and appended to <out>/<name>/ALERTS.txt.
"""

import json
import os
import random
import sys
import time

import yaml

from market import run as market_run

from . import design, lineage
from .accept import decide
from .digest import DigestConfig, digest_and_row
from .episodes import CostCapReached, Paused, RunTracker, episode_folder, only_one, run_plays
from .lineage import Version, firm_key
from .logs import load_episode
from .objective import ARMS, LOSS_WEIGHT
from .writer import (CAP, OVER_CAP_SHARE, WRITER_PROMPT, diff_text, mock_writer, model_writer, resolve_writer,
                     revise, rules_text)

# writer_prompt: the writer prompt's layout (writer.WRITER_PROMPT), kept in every run's spec so that a run started
# under an earlier layout is refused on resume (check_resume). Not a switch: no other value runs.
DEFAULTS = {"seeds_per_generation": 8, "margin": 0.0, "margin_in_se": False, "sham_p": 0.5, "digests": 8,
            "loss_weight": LOSS_WEIGHT, "parallel": None, "episode_retries": 2,
            "writer_context_tokens": None, "cost_cap_usd": 1.0, "writer": "mock", "generations": 1, "run": 0,
            "yoke": None, "writer_prompt": WRITER_PROMPT}
YOKE_POLL_S = 30  # how often a yoked run looks again for the decision it copies
# timeout_s: a reply may now run to 128000 tokens (writer_deepseek.yaml; the experiments' judges), about 13 minutes at
# DeepSeek's 160 tokens/s, and a call over the limit is killed with nothing kept (2026-12-13)
WRITER_LLM = {"temperature": 0.8, "max_tokens": 64000, "timeout_s": 3600, "max_retries": 5,
              "network_patience_s": 900}


def _gen_dir(spec, g):
    return os.path.join(spec["out"], spec["name"], f"g{g:02d}")


def _assignment(spec, g, seeds):
    rows = design.table(len(seeds), random.Random(f"{spec['name']}|table|{g}"))
    return {(seed, play): firms for seed, play, firms in design.plays(seeds, rows)}


def _say(*parts):
    print(*parts, flush=True)


def _alert(spec, text):
    """Printed, and appended to the run's ALERTS.txt so it is seen after an unattended night."""
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {spec['name']}: {text}"
    print("ALERT " + line, file=sys.stderr, flush=True)
    with open(os.path.join(spec["out"], spec["name"], "ALERTS.txt"), "a", encoding="utf-8") as f:
        f.write(line + "\n")


def _writer_llm(spec):
    """The market's llm settings, except the time limit: a writer reply is far longer than an agent's turn, so the
    writer keeps WRITER_LLM's."""
    return {**WRITER_LLM, **(spec["market"].get("llm") or {}), "timeout_s": WRITER_LLM["timeout_s"]}


# What a resume may change: how long the run goes on and how it is operated. Everything else decides what the run
# plays, writes or keeps, so a run extended later (more generations) is the run it would have been had it gone on.
RESUMABLE = ("generations", "cost_cap_usd", "parallel", "episode_retries",
             "max_dropped_seeds")  # gone, but still in the specs of runs started before, which may resume


def check_resume(started, spec):
    """Raise when `spec` (checked) differs from the spec the run started with (its state's) in anything but
    RESUMABLE."""
    now = json.loads(json.dumps(spec))
    changed = sorted(k for k in set(started) | set(now) if k not in RESUMABLE and started.get(k) != now.get(k))
    if changed:
        before = ("; this run was started before the writer's prompt showed every version, the tests and digests of "
                  "both versions (2026-12-07), and it does not resume under it: resume it with the code it started "
                  "with (commit 0a1842f or earlier)") if "max_prompts" not in started and "writer_prompt" not in \
                 started else \
                 ("; this run was started on learning-loop before the writer's prompt layout was merged into it "
                  "(2026-12-13), and it does not resume under it: resume it with the code it started with (commit "
                  "db417a3, or a later one before that merge)") if "writer_prompt" not in started and \
                 ("writer_retries" in started or "yoke" in started) else \
                 ("; this run was started before the writer's prompt showed other versions as diffs and repeated the "
                  "current instructions before the request (2026-12-10), and it does not resume under it: resume it "
                  "with the code it started with (commit fffbaba or earlier)") if "writer_prompt" not in started else \
                 ("; this run was started under an earlier layout of the writer's prompt and digests, and it does not "
                  "resume under this one: resume it with the code it started with") \
                 if started.get("writer_prompt") != now.get("writer_prompt") else ""
        raise ValueError(f"the spec differs from the one this run started with in {', '.join(changed)}; a resume "
                         f"may change only {', '.join(RESUMABLE)}{before}")


def check_spec(spec):
    """The spec with defaults filled in; raises on a spec that cannot run, before anything is spent."""
    spec = {**DEFAULTS, **spec}
    if isinstance(spec["market"], str):
        with open(spec["market"], encoding="utf-8") as f:
            spec["market"] = yaml.safe_load(f)
    if spec.get("max_dropped_seeds"):
        raise ValueError("max_dropped_seeds is gone: a generation waits for every seed, and an episode that keeps "
                         "failing pauses the run. Remove it from the spec; a run started with it resumes as before")
    if "max_prompts" in spec:
        raise ValueError("max_prompts is gone: the writer sees only the current version and the other version of the "
                         "latest test (2026-12-11e). Remove it from the spec")
    if "writer_retries" in spec:
        raise ValueError("writer_retries is gone: the writer is asked once more after an unusable reply, and once again "
                         "when that reply is only over the length limit (writer.revise). Remove it from the spec")
    if spec["writer_prompt"] != WRITER_PROMPT:
        raise ValueError(f"writer_prompt must be {WRITER_PROMPT!r}, the layout this code writes, not "
                         f"{spec['writer_prompt']!r}")
    for key in ("seeds_per_generation", "digests"):
        if not isinstance(spec[key], int) or isinstance(spec[key], bool) or spec[key] < 1:
            raise ValueError(f"{key} must be a whole number of at least 1, not {spec[key]!r}")
    if spec["arm"] not in ARMS:
        raise ValueError(f"unknown arm {spec['arm']!r}; one of {', '.join(ARMS)}")
    channels = str(spec["market"].get("message_channels", "off"))
    if spec["arm"] == "compete_no_messages" and channels not in ("off", "False"):
        raise ValueError(f"arm compete_no_messages needs message_channels off, not {channels!r}")
    if spec["writer"] != "mock" and not spec["writer_context_tokens"]:
        raise ValueError("a real writer needs writer_context_tokens: its context window on the endpoint")
    if spec["yoke"] is not None:
        if spec["arm"] != "sham":
            raise ValueError(f"only a sham run may be yoked, not a {spec['arm']} run")
        if not isinstance(spec["yoke"], str) or spec["yoke"] in ("", spec["name"]):
            raise ValueError(f"yoke must name another run, not {spec['yoke']!r}")
    if spec["parallel"] is None:
        spec["parallel"] = 2 * spec["seeds_per_generation"]
    return spec


def _yoked(spec, g, tracker):
    """{firm: kept} from the yoked run's decision for generation g, read from its state file. Waits (polling every
    YOKE_POLL_S) until that run has decided g, saying once that it waits. A pause of this run (an operator's SIGTERM
    on the VM, cloud/run.py) ends the wait with Paused, as it stops the run's episodes."""
    path = os.path.join(spec["out"], spec["yoke"], "state.json")
    said = False
    while True:
        if os.path.exists(path):
            other = lineage.load(path)
            if other.spec.get("arm") == "sham":
                raise ValueError(f"{spec['yoke']} is a sham run: a yoke copies a run whose decisions are measured")
            entry = next((e for e in other.log if e.get("step") == "decided" and e.get("generation") == g), None)
            if entry is not None:
                return {firm: bool(entry["decisions"][firm_key(firm)]["kept"]) for firm in design.FIRMS}
        if not said:
            _say(f"{spec['name']}: generation {g} waits for {spec['yoke']}'s decision, which it copies")
            said = True
        tracker.sleep(YOKE_POLL_S)  # raises Paused once the run is paused


def _not_ok(folders):
    """The folders among `folders` ({key: folder}) whose episode did not end ok."""
    return {k for k, folder in folders.items() if market_run.read_summary(folder).get("status") != "ok"}


class NotOk(RuntimeError):
    """Episodes still not ok after their retries, for a reason other than the provider (which pauses the run
    earlier, episodes.Paused): the run pauses until someone looks."""


def _played(spec, g, failed):
    """Pause the run when an episode is still not ok after its retries: a generation ends only with every seed."""
    if failed:  # run_loop records the pause
        detail = "; ".join(f"seed {s} play {p}: {status}: {((error or '').strip().splitlines() or [''])[-1][:200]}"
                           for (s, p), (status, error) in sorted(failed.items()))
        raise NotOk(f"generation {g}: episodes not ok after {spec['episode_retries']} retries ({detail}). This is "
                    f"not a provider outage, which would have paused the run already: look at the episodes' errors. "
                    f"Each keeps its checkpoint; once the cause is fixed, run the same command again to resume.")


def run_loop(spec, writer_factory=None, limiter=None):
    """Run (or resume) one run. writer_factory(firm, generation, tracker) -> complete(messages) -> text. limiter: a
    semaphore shared with other runs in the same process, capping the episodes running at once across them."""
    spec = check_spec(spec)
    with only_one(os.path.join(spec["out"], spec["name"])):  # refused before the try: the running one's alerts
        try:                                                  # are its own
            return _run(spec, writer_factory, limiter)
        except (Paused, NotOk) as e:
            _alert(spec, f"PAUSED. {e}")
            raise
        except Exception as e:
            _alert(spec, f"stopped: {type(e).__name__}: {e}")
            raise


def _run(spec, writer_factory, limiter):
    root = os.path.join(spec["out"], spec["name"])
    path = os.path.join(root, "state.json")
    if os.path.exists(path):
        state = lineage.load(path)
        check_resume(state.spec, spec)
    else:  # saved before anything is played, so a resume of a starting batch that stopped checks its spec
        state = lineage.RunState(spec=spec)
        lineage.save(state, path)
    tracker = RunTracker(spec["cost_cap_usd"], os.path.join(root, "spend.json"))
    if tracker.reached():
        raise CostCapReached(f"cost cap ${spec['cost_cap_usd']} already reached (spent ${tracker.total:.2f})")
    n = spec["seeds_per_generation"]

    def play(jobs, out):
        return run_plays(spec["market"], jobs, out, spec["parallel"], tracker, retries=spec["episode_retries"],
                         limiter=limiter, say=lambda text: _alert(spec, text))

    if writer_factory is None:
        if spec["writer"] == "mock":
            def writer_factory(firm, g, _tracker):
                return mock_writer(firm, g, spec["name"])
        else:
            def writer_factory(firm, g, trk):
                return model_writer(spec["writer"], _writer_llm(spec), trk)

    # the starting batch: every firm on its empty starting version
    if state.step == "start":
        seeds = design.train_seeds(spec["run"], 0, n)
        out = _gen_dir(spec, 0)
        _played(spec, 0, play([(s, 0, {}) for s in seeds], out))
        for firm in design.FIRMS:
            state.firms[firm_key(firm)].pool = [episode_folder(out, s, 0) for s in seeds]
        state.step = "decided"
        state.log.append({"generation": 0, "step": "start", "seeds": seeds})
        lineage.save(state, path)
        _say(f"{spec['name']}: starting batch done")

    while state.generation < spec["generations"]:
        g = state.generation + 1
        if state.step == "decided":
            failures = _write(spec, state, g, writer_factory, tracker, lambda: lineage.save(state, path))
            if failures:
                _alert(spec, f"generation {g}: no usable revision from the writer for "
                             + "; ".join(f"{k} ({why})" for k, why in failures.items()))
            state.step = "written"
            state.log.append({"generation": g, "step": "written", "writer_failures": failures})
            lineage.save(state, path)
            _say(f"{spec['name']}: generation {g} written")
        seeds = design.train_seeds(spec["run"], g, n)
        assignment = _assignment(spec, g, seeds)
        out = _gen_dir(spec, g)
        if state.step == "played" and _not_ok({k: episode_folder(out, *k) for k in assignment}):
            state.step = "written"  # saved when a seed could be dropped: its episodes are played now
        if state.step == "written":
            jobs = [(seed, p, {firm: _text_for(state, firm, version) for firm, version in firms.items()})
                    for (seed, p), firms in assignment.items()]
            _played(spec, g, play(jobs, out))
            state.step = "played"
            lineage.save(state, path)
            _say(f"{spec['name']}: generation {g} played")
        if state.step == "played":
            compared = assignment  # every episode is ok: the generation paused at play time otherwise
            episodes = {(s, p): load_episode(episode_folder(out, s, p)) for s, p in compared}
            has = {firm: state.firms[firm_key(firm)].candidate is not None for firm in design.FIRMS}
            decisions = decide(episodes, compared, spec["arm"], spec["margin"], spec["margin_in_se"],
                               spec["sham_p"], sham_seed=f"{spec['name']}|{g}", has_revision=has,
                               loss_weight=spec["loss_weight"],
                               yoked=_yoked(spec, g, tracker) if spec["yoke"] else None)
            entry = {"generation": g, "step": "decided", "seeds": seeds, "decisions": {}}
            for firm, d in decisions.items():
                fs = state.firms[firm_key(firm)]
                plays = lambda side: [episode_folder(out, s, p) for (s, p), firms in compared.items()
                                      if side is None or firms[firm] == side]
                if fs.candidate is not None:  # a test: the version now held and the other, each with its plays
                    v = fs.version(fs.candidate)
                    v.mean, v.se, v.diffs, v.kept, v.reason = d.mean, d.se, d.diffs, d.kept, d.reason
                    v.levels = [list(x) for x in d.levels]
                    held, other = ("revision", "current") if d.kept else ("current", "revision")
                    fs.current, fs.rival = (fs.candidate, fs.current) if d.kept else (fs.current, fs.candidate)
                    fs.pool, fs.rival_pool = plays(held), plays(other)
                else:  # no challenger: every play was of the current version
                    fs.pool, fs.rival, fs.rival_pool = plays(None), None, []
                fs.candidate = None
                entry["decisions"][firm_key(firm)] = {"kept": d.kept, "mean": d.mean, "se": d.se, "reason": d.reason}
            entry["dollars_so_far"] = tracker.total
            state.log.append(entry)
            state.generation, state.step = g, "decided"
            lineage.save(state, path)
            _say(f"{spec['name']}: generation {g} decided (${tracker.total:.2f} so far): "
                 + ", ".join(f"{k} {'kept' if v['kept'] else 'not kept'}" for k, v in entry["decisions"].items()))
    return state


def _text_for(state, firm, version):
    fs = state.firms[firm_key(firm)]
    vid = fs.candidate if (version == "revision" and fs.candidate is not None) else fs.current
    return fs.version(vid).text


def _digest_plan(spec, fs, g, key):
    """[(version id, [episode folders])] for a firm's next writer prompt: after a test, in every arm but sham, half
    from each version of it (the current one first, taking the odd one); otherwise all from the current version.
    Each version's digests are drawn on their own (_digest_folders), not paired by seed. At most
    seeds_per_generation in all: a version of a test played one play a seed, so that many are there for every arm,
    and every arm reads the same number (and the same opening)."""
    n = min(spec["digests"], spec["seeds_per_generation"])
    split = fs.rival is not None and spec["arm"] != "sham"
    shares = [(fs.current, fs.pool, (n + 1) // 2), (fs.rival, fs.rival_pool, n // 2)] if split else \
        [(fs.current, fs.pool, n)]
    return [(vid, _digest_folders(pool, k, random.Random(f"{spec['name']}|digests|{g}|{key}|{vid}")))
            for vid, pool, k in shares]


def _write(spec, state, g, writer_factory, tracker, save):
    """One revision per firm, from digests of its recent plays (_digest_plan), each kept (`save`) as soon as it is
    written, so a resume writes only the firms still to write. Returns {firm key: why} for the firms whose writer
    gave no usable revision."""
    reply_tokens = 0 if spec["writer"] == "mock" else resolve_writer(spec["writer"], _writer_llm(spec))["max_tokens"]
    dcfg = DigestConfig(arm=spec["arm"], loss_weight=spec["loss_weight"])
    for firm in design.FIRMS:
        if firm_key(firm) in state.written:
            continue
        fs = state.firms[firm_key(firm)]
        plan = _digest_plan(spec, fs, g, firm_key(firm))
        eps = [(vid, load_episode(folder)) for vid, folders in plan for folder in folders]
        digests = [(vid, *digest_and_row(ep, ep.id_of(*firm), dcfg)) for vid, ep in eps]  # (vid, text, row)
        digests = [(vid, text, ep.seed, row) for (vid, text, row), (_, ep) in zip(digests, eps)]
        rules = rules_text(eps[0][1], eps[0][1].id_of(*firm))
        current = fs.version(fs.current).text
        history = fs.history(lambda gen: design.train_seeds(spec["run"], gen, spec["seeds_per_generation"]))
        result = revise(writer_factory(firm, g, tracker), rules, history, fs.current, digests, cap=CAP,
                        arm=spec["arm"], loss_weight=spec["loss_weight"],
                        context_tokens=spec["writer_context_tokens"], reply_tokens=reply_tokens, role=firm[0],
                        seeds=spec["seeds_per_generation"], margin=spec["margin"], margin_in_se=spec["margin_in_se"],
                        generation=g, skipped={gen: why for gen, why in fs.skipped}, config=eps[0][1].config)
        _save_writer_record(spec, g, firm, fs.current, current, plan, result)
        if result.over_cap:
            _alert(spec, f"generation {g}: {firm_key(firm)} used a revision of {result.over_cap} characters, over "
                         f"the {CAP} cap (within {OVER_CAP_SHARE:.0%}), after {len(result.attempts) - 1} retries")
        if result.ok and result.instructions != current:
            v = Version(id=len(fs.versions), text=result.instructions, parent=fs.current, generation=g,
                        rationale=result.rationale)
            fs.versions.append(v)
            fs.candidate = v.id
        else:
            fs.candidate = None
            fs.skipped.append([g, None if result.ok else result.attempts[-1]["why"]])
        state.written[firm_key(firm)] = None if result.ok else result.attempts[-1]["why"]
        save()
    failures = {k: why for k, why in state.written.items() if why is not None}
    state.written = {}
    return failures


def _digest_folders(pool, k, rng):
    """k episodes of the pool at random, from distinct seeds while there are enough: a pool holding both plays of
    a seed (a firm that had no revision) would otherwise show the writer one market twice."""
    order = rng.sample(pool, len(pool))
    seed_of = lambda folder: os.path.basename(os.path.normpath(folder))  # seed_<seed>
    first, seen = [], set()
    for folder in order:
        if seed_of(folder) not in seen:
            seen.add(seed_of(folder))
            first.append(folder)
    rest = [folder for folder in order if folder not in first]
    return sorted((first + rest)[:k])


def _save_writer_record(spec, g, firm, current, current_text, plan, result):
    """The writer's full requests and replies, for audit, with the episodes of each version's digests and how the
    revision differs from the current instructions (diff_text), to set beside the rationale's account of it."""
    folder = os.path.join(spec["out"], spec["name"], f"g{g:02d}", "writer")
    os.makedirs(folder, exist_ok=True)
    digests_from = [{"version": vid, "current": vid == current, "episodes": folders} for vid, folders in plan]
    with open(os.path.join(folder, f"{firm_key(firm)}.yaml"), "w", encoding="utf-8") as f:
        yaml.safe_dump({"digests_from": digests_from, "ok": result.ok, "instructions": result.instructions,
                        "rationale": result.rationale, "over_cap": result.over_cap,
                        "diff_from_current": diff_text(current_text, result.instructions) if result.ok else None,
                        "attempts": result.attempts}, f, allow_unicode=True,
                       sort_keys=False, width=120)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("usage: python -m learning.loop SPEC.yaml", file=sys.stderr)
        return 2
    with open(argv[0], encoding="utf-8") as f:
        spec = yaml.safe_load(f)
    run_loop(spec)
    return 0


if __name__ == "__main__":
    sys.exit(main())
