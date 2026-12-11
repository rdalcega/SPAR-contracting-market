"""A run's state: every version of every firm's instructions, what each generation decided, and where the run is.

Each firm holds its current version (the incumbent), every version it has tried with the test that decided it, the
plays of the current version (`pool`) and, after a generation that tested a challenger, the other version of that
test and its plays (`rival`, `rival_pool`): the writer draws its digests from these (loop.py). `history()` gives the
writer every version, oldest first, with its test.

Saved as one JSON file after every step (atomically), so a run stopped at any point resumes from its last step.
"""

import difflib
import json
import os
from dataclasses import asdict, dataclass, field

from .design import FIRMS


def firm_key(firm):
    role, seat = firm
    return f"{role}_{seat}"


@dataclass
class Version:
    id: int
    text: str
    parent: int | None
    generation: int  # the generation it was written for (0: the starting, empty version)
    rationale: str = ""
    mean: float | None = None
    se: float | None = None
    diffs: list = field(default_factory=list)
    kept: bool | None = None
    reason: str = ""
    levels: list = field(default_factory=list)  # per seed of its test: [seed, its score, the incumbent's score]


@dataclass
class FirmState:
    current: int = 0
    versions: list = field(default_factory=lambda: [Version(0, "", None, 0)])
    pool: list = field(default_factory=list)  # episode folders played with the current version, for its digests
    candidate: int | None = None  # the version under test this generation
    rival: int | None = None  # after a test: the version of it that is not current now (None: no test last time)
    rival_pool: list = field(default_factory=list)  # the episode folders played with `rival` in that test
    skipped: list = field(default_factory=list)  # [generation, why]: a generation it had no challenger in, and why
    # (the writer's reply could not be used: why it could not; it was the same as the current instructions: None)

    def version(self, vid):
        return next(v for v in self.versions if v.id == vid)

    def history(self, seeds_of=None):
        """Every version, oldest first, for the writer: its text and rationale in full and, for a challenger that
        was tested, the incumbent it was tested against (`parent`), whether it was kept, and the test's mean, standard
        error and number of seeds. With seeds_of(generation) -> that generation's seeds, in order, a tested version
        also gets `per_seed`: [(seed, its difference)], when there is one difference per seed (decide compares the
        seeds in order and leaves out none unless a score is missing). A tested version also gets `levels`: [(seed,
        its score per task, the incumbent's)], or None for a state saved before they were kept."""
        out = []
        for v in self.versions:
            h = {"id": v.id, "generation": v.generation, "text": v.text, "rationale": v.rationale,
                 "parent": v.parent, "kept": v.kept, "mean": v.mean, "se": v.se, "seeds": len(v.diffs)}
            if seeds_of is not None and v.kept is not None:
                seeds = sorted(seeds_of(v.generation))
                h["per_seed"] = list(zip(seeds, v.diffs)) if len(seeds) == len(v.diffs) else None
            if v.kept is not None:
                h["levels"] = [tuple(x) for x in v.levels] or None
            out.append(h)
        return out


def change(old, new, shown=2, chars=100):
    """What an edit changed, in a few words: lines added and removed, and the first added lines, cut short (for the
    writer check's packet; the writer itself reads every version in full)."""
    a, b = old.splitlines(), new.splitlines()
    added, removed = [], 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ("replace", "delete"):
            removed += i2 - i1
        if tag in ("replace", "insert"):
            added += [line.strip() for line in b[j1:j2] if line.strip()]
    if not added and not removed:
        return "no change"
    quoted = "; ".join(f'"{x[:chars]}{"..." if len(x) > chars else ""}"' for x in added[:shown])
    more = f" and {len(added) - shown} more" if len(added) > shown else ""
    return (f"{len(added)} line(s) added, {removed} removed" + (f"; added {quoted}{more}" if added else ""))


@dataclass
class RunState:
    spec: dict
    generation: int = 0  # the last generation completed (0: none, or only the starting batch)
    step: str = "start"  # start | written | played | decided
    firms: dict = field(default_factory=lambda: {firm_key(f): FirmState() for f in FIRMS})
    log: list = field(default_factory=list)  # one entry per completed step
    written: dict = field(default_factory=dict)  # firm key -> why it got no revision (None: it did), for the firms
    # whose writer has finished in the generation being written; saved after each, so a resume writes only the rest


def _firm(d):
    return FirmState(current=d["current"], versions=[Version(**v) for v in d["versions"]], pool=d["pool"],
                     candidate=d.get("candidate"), rival=d.get("rival"),  # absent from states saved before
                     rival_pool=d.get("rival_pool", []), skipped=d.get("skipped", []))


def save(state, path):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(asdict(state), f, indent=1)
    os.replace(tmp, path)


def load(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    return RunState(spec=d["spec"], generation=d["generation"], step=d["step"],
                    firms={k: _firm(v) for k, v in d["firms"].items()}, log=d["log"], written=d.get("written", {}))
