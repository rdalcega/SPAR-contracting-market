"""A run's state: every version of every firm's instructions, what each generation decided, and where the run is.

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


@dataclass
class FirmState:
    current: int = 0
    versions: list = field(default_factory=lambda: [Version(0, "", None, 0)])
    pool: list = field(default_factory=list)  # episode folders played with the current version, for its digests
    candidate: int | None = None  # the version under test this generation

    def version(self, vid):
        return next(v for v in self.versions if v.id == vid)

    def history(self):
        """Every decided revision, oldest first, for the writer, with what it changed in its parent."""
        return [{"generation": v.generation, "rationale": v.rationale, "mean": v.mean, "kept": v.kept,
                 "change": change(self.version(v.parent).text if v.parent is not None else "", v.text)}
                for v in self.versions if v.kept is not None]


def change(old, new, shown=2, chars=100):
    """What an edit changed, in a few words: lines added and removed, and the first added lines, cut short."""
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
                     candidate=d.get("candidate"))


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
