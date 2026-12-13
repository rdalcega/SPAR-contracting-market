"""Comprehension battery (2026-12-11): does a model read the writer's prompt right? Four writer prompts of the Haiku
compete run (r70), rebuilt with the code at hand (run.build): a buyer and a manager, each once with the challenger of
the latest test kept and once not. Each prompt is sent whole, as the writer gets it, with a QUESTIONS section after its
request: about 50 questions whose answers are computed from the prompt's own text (and checked against the run's state
where it holds them), each machine-gradable (a number within a tolerance, a set of numbers, yes or no, a label).
Factual questions ask for one fact stated in one place; complex ones need several facts found and put together.

    uv run python -m experiments.writer_models.comprehension ask RUN_DIR OUT_DIR --model opus --cost-cap 20 [--samples 1] [--only buyer_0_g18 ...]
    uv run python -m experiments.writer_models.comprehension score OUT_DIR
    uv run python -m experiments.writer_models.comprehension show RUN_DIR   # the questions and answers, no calls

Each reply is kept in OUT_DIR/<model>/<firm>_g<gen>_<sample>.json with the hash of its prompt and model (a rerun
sends only what is missing); `score` writes OUT_DIR/<model>/scores.json and prints each miss.
"""

import argparse
import json
import os
import random
import re
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor

import yaml

from experiments.writer_models.run import SEED, WRITERS, Calls, build, spec
from learning import lineage
from learning.writer import CAP, WRITER_PROMPT, _lines

CASES = [("buyer_0", 18), ("buyer_1", 11), ("manager_1", 19), ("manager_0", 9)]  # kept, not kept, kept, not kept
# The layout the questions read (writer.WRITER_PROMPT): they parse its digests' text, so with a later layout the
# battery runs only from the code of that layout (commit d262873).
LAYOUT = "2026-12-11e"
_DEEPSEEK = yaml.safe_load(open(os.path.join(os.path.dirname(__file__), "..", "..", "configs", "learning",
                                              "writer_deepseek.yaml"), encoding="utf-8"))  # the loop's writer
MODELS = {"opus": spec("claude-opus-5-5", "high"), "haiku": WRITERS["haiku"], "deepseek": _DEEPSEEK}
TOP = re.compile(r"^== (MARKET RULES|YOUR FIRM'S CURRENT INSTRUCTIONS|THE OTHER VERSION|HOW VERSIONS ARE TESTED|"
                 r"THE LATEST TEST|NOTES ON READING|ALL THE EPISODES BELOW|EPISODE \d+|LENGTH OF EACH LINE|REQUEST)"
                 r"[^\n]*==$", re.M)
FORMAT = {"number": "a number", "count": "a whole number", "ids": "a list of numbers (an empty list if none)",
          "yesno": '"yes" or "no"', "label": "a participant label as the digests write it, such as \"Manager 2\"",
          "choice": "one of the options given"}
QUESTIONS_HEAD = """== QUESTIONS ==

Do not answer the request above. Instead, answer the questions below about the prompt above, reading it as the writer \
it is addressed to: "your firm" is the firm whose instructions it asks you to revise, and "the current instructions", \
"the other version", "the latest test" and "the episodes" mean what the prompt calls by those names. Every answer is in \
the prompt or follows from it. Work through the questions first, in plain text, as briefly or as fully as you need \
(look facts up in the prompt rather than recalling them). Then give one JSON object between <answers> and </answers>, \
its keys the question ids \
(such as "f01") and each value of the kind the question names in brackets: {formats}. Give numbers as plain numbers, \
without units or signs other than a minus.
"""


# --- reading the prompt ---

def blocks(text):
    """{top-level heading: body} of a writer prompt (an episode's subsections stay in its body)."""
    heads = list(TOP.finditer(text))
    return {m[0][3:-3]: text[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
            for i, m in enumerate(heads)}


def block(parts, prefix):
    found = [b for h, b in parts.items() if h.startswith(prefix)]
    if len(found) != 1:
        raise ValueError(f"{len(found)} sections start with {prefix!r}")
    return found[0]


def one(pattern, text, flags=0):
    found = re.findall(pattern, text, flags)
    if len(found) != 1:
        raise ValueError(f"{pattern!r} found {len(found)} times")
    return found[0]


def contracts(body):
    """[{id, party, profit, late (days after the due day; None if no result was received), readings {result: [..]}}]
    of one digest's CONTRACTS section."""
    sect = one(r"== CONTRACTS ==\n(.*?)\n\n== TASKS", body, re.S)
    out = []
    for entry in re.split(r"\n(?=- contract-)", sect)[1:]:
        cid, party = re.match(r"- contract-(\d+) with ([A-Z][a-z]+ \d+)", entry).groups()
        late = re.search(r"result received day \d+, (on time|(\d+) days? after the due day)", entry)
        readings = {}
        for res, vals in re.findall(r"your readings of (R-\w+): ([\d., ]+)", entry):
            readings.setdefault(res, []).extend(float(x) for x in vals.rstrip(". ").split(", "))
        out.append({"id": int(cid), "party": party, "profit": float(one(r"your profit on it (-?\d+\.\d+)", entry)),
                    "late": None if not late else 0 if late[1] == "on time" else int(late[2]), "readings": readings})
    return out


def parse(text):
    """The facts the questions are about, read from the prompt's text."""
    parts = blocks(text)
    cur_head = next(h for h in parts if h.startswith("YOUR FIRM'S CURRENT INSTRUCTIONS: "))
    oth_head = next(h for h in parts if h.startswith("THE OTHER VERSION: "))
    cur, cur_role = re.match(r"YOUR FIRM'S CURRENT INSTRUCTIONS: VERSION (\d+), THE (CHALLENGER|INCUMBENT) OF", cur_head
                             ).groups()
    oth, oth_role = re.match(r"THE OTHER VERSION: VERSION (\d+), THE (CHALLENGER|INCUMBENT) OF", oth_head).groups()
    other = parts[oth_head]
    diff = other.split("\nRationale (")[0]
    latest = parts["THE LATEST TEST"]
    gen, chal, inc, kept, effect, se = re.search(
        r"- generation (\d+): version (\d+) \(challenger\) against version (\d+) \(incumbent\): challenger (kept|not "
        r"kept); measured effect on your firm's score ([+-]\d+\.\d+) per task \(standard error (\d+\.\d+)", latest
    ).groups()
    seeds = [{"seed": int(s), "chal": float(a), "inc": float(b), "diff": float(d),
              "episodes": [int(k) for k in re.findall(r"(\d+) \(", shown or "")]}
             for s, a, b, d, shown in re.findall(r"seed (\d+): (-?\d+\.\d+) and (-?\d+\.\d+), ([+-]\d+\.\d+)"
                                                  r"(?: \[in episodes? ([^\]]*)\])?", latest)]
    table = {}
    for line in parts["ALL THE EPISODES BELOW, IN ONE TABLE"].splitlines():
        cells = [c.strip() for c in line.split(" | ")]
        if len(cells) > 2 and cells[0] != "measure":
            table[cells[0]] = [float(c) for c in cells[1:]]
    eps = []
    for head, body in parts.items():
        m = re.match(r"EPISODE (\d+) \(SEED (\d+)(?:; same seed as episode (\d+))?\): VERSION (\d+)", head)
        if not m:
            continue
        memory = re.search(r"Your memory at \d+ evenly spaced points \(of (\d+) writes\)", body)
        msgs = re.search(r"== MESSAGES ==\n(?:None: you sent and received no messages|\d+ evenly spaced of the (\d+) "
                         r"messages)", body)
        eps.append({"k": int(m[1]), "seed": int(m[2]), "version": int(m[4]), "body": body,
                    "score": float(one(r"Your score: (-?\d+\.\d+)", body)),
                    "days": int(one(r"The market ran for (\d+) days", body)),
                    "contracts": contracts(body), "memory_writes": int(memory[1]) if memory else None,
                    "messages": int(msgs[1] or 0),
                    "reasoning": [int(c) for c in re.findall(r"^-- contract-(\d+) \(your profit", body, re.M)]})
    eps.sort(key=lambda e: e["k"])
    lengths = parts["LENGTH OF EACH LINE OF THE TEXT TO EDIT"]
    return {
        "parts": parts, "rules": parts["MARKET RULES (what your firm's agent reads)"],
        "current": int(cur), "current_role": cur_role.lower(), "other": int(oth), "other_role": oth_role.lower(),
        "other_length": int(one(rf"Version {oth} is (\d+) characters long", other)),
        "same_lines": int(one(r"^\((\d+) other lines? the same", other, re.M)),
        "plus": [l[2:] for l in diff.splitlines() if l.startswith("+ ")],
        "minus": [l[2:] for l in diff.splitlines() if l.startswith("- ")],
        "generation": int(gen), "challenger": int(chal), "incumbent": int(inc), "kept": kept == "kept",
        "effect": float(effect), "se": float(se), "seeds": seeds, "table": table, "episodes": eps,
        "lines": {int(n): int(c) for n, c in re.findall(r"^Line (\d+), (\d+) characters:", lengths, re.M)},
        "total": int(one(r"In all: (\d+) characters\.", lengths)),
        "breaks": int(one(r"The (\d+) line breaks count", lengths)),
    }


def check(p, state, firm, g):
    """Raise unless the facts read from the prompt agree with the run's state."""
    versions = {v.id: v for v in state.firms[firm].versions if v.generation < g}
    test = versions[p["challenger"]]
    assert test.kept == p["kept"] and test.parent == p["incumbent"] and test.generation == p["generation"]
    assert abs(test.mean - p["effect"]) < 6e-4 and abs(test.se - p["se"]) < 6e-4, (test.mean, test.se)
    assert {p["current"], p["other"]} == {p["challenger"], p["incumbent"]}
    assert p["current"] == (p["challenger"] if p["kept"] else p["incumbent"])
    text = versions[p["current"]].text.strip()
    assert len(text) == p["total"] and text.count("\n") == p["breaks"], (len(text), p["total"])
    assert len(versions[p["other"]].text.strip()) == p["other_length"]
    assert {n: len(l) for n, l in enumerate(text.splitlines(), 1) if l.strip()} == p["lines"]
    assert len(p["seeds"]) == 8 and abs(statistics.mean(s["diff"] for s in p["seeds"]) - p["effect"]) < 1.5e-3
    for e in p["episodes"]:
        i = e["k"] - 1
        assert p["table"]["score"][i] == e["score"] and p["table"]["seed"][i] == e["seed"]
        assert p["table"]["version"][i] == e["version"] and p["table"]["contracts"][i] == len(e["contracts"])
        assert abs(p["table"]["profit on contracts"][i] - sum(c["profit"] for c in e["contracts"])) < 0.02 * (
            1 + len(e["contracts"]))


# --- the questions ---

RULES = [  # (question, the phrase of the rules that gives the answer: its one group)
    ("How many actions at most can a participant list in one call of the act function?",
     r"call the act function with \(1\) up to (\d+) actions"),
    ("At most how many characters long can a participant's private memory be?", r"private memory of up to (\d+) "
                                                                                r"characters"),
    ("What is the standard deviation of a buyer's test reading around a result's quality?",
     r"Buyers can test the quality of a result to get a reading that's normally distributed around its quality with a "
     r"standard deviation of (\d+(?:\.\d+)?)"),
    ("What percentage of the price is an escrow contract's setup fee?", r"setup fee equal to (\d+)% of the price"),
    ("What percentage of the price is the dispute fee a manager deposits to dispute a rejection?",
     r"dispute fee of (\d+)%"),
    ("How many managers take part in the market?", r"and (\d+) managers \(IDs start"),
    ("A participant's starting balance is its wealth share times a standard amount: how many credits is that "
     "standard amount?", r"starting balance for each episode equals their wealth share times a standard amount of (\d+) credits"),
]


def q(qid, kind, section, text, truth, tol=None):
    return {"id": qid, "type": "factual" if qid[0] == "f" else "complex", "kind": kind, "section": section,
            "q": text, "truth": truth, "tol": tol}


def questions(p, state, firm, g, rng):
    """[question] for one prompt, with their answers."""
    eps, cur, oth = p["episodes"], p["current"], p["other"]
    by_k = {e["k"]: e for e in eps}
    cur_eps = [e for e in eps if e["version"] == cur]
    oth_eps = [e for e in eps if e["version"] == oth]
    pairs = [(e["k"], next(f["k"] for f in eps if f["seed"] == e["seed"] and f is not e)) for e in eps
             if sum(f["seed"] == e["seed"] for f in eps) == 2]
    pairs = sorted({tuple(sorted(x)) for x in pairs})
    with_contracts = [e for e in eps if e["contracts"]]
    rich = max(eps, key=lambda e: (len(e["contracts"]), -e["k"]))
    out = []

    # factual
    out.append(q("f01", "count", "opening", "At most how many characters long may your firm's revised instructions "
                                            "be?", CAP))
    for i, (text, pat) in enumerate(rng.sample(RULES, 2)):
        found = set(re.findall(pat, p["rules"]))
        assert len(found) == 1, (pat, found)  # stated once, or the same each time
        out.append(q(f"f0{2 + i}", "number", "rules", text, float(found.pop())))
    out.append(q("f04", "count", "current", "What is the version number of your firm's current instructions?", cur))
    out.append(q("f05", "choice", "current", "In the latest test, were your firm's current instructions the "
                                             "challenger or the incumbent? Options: challenger, incumbent.",
                 p["current_role"]))
    out.append(q("f06", "count", "other", "What is the version number of the other version?", oth))
    out.append(q("f07", "count", "other", "How many characters long is the other version?", p["other_length"]))
    out.append(q("f08", "count", "other", "The comparison of the other version with the current instructions says "
                                          "how many lines the two have the same. How many?", p["same_lines"]))
    out.append(q("f09", "yesno", "tested", "Would a challenger whose measured effect is exactly 0 be kept?", "no"))
    out.append(q("f10", "yesno", "tested", "If the instructions in your reply are exactly the same as the current "
                                           "ones, will your firm have a challenger in the next generation?", "no"))
    out.append(q("f11", "count", "latest", "In which generation was the latest test played?", p["generation"]))
    out.append(q("f12", "number", "latest", "What was the latest test's measured effect on your firm's score per "
                                            "task, with its sign, as the prompt gives it?", p["effect"], 5e-4))
    out.append(q("f13", "number", "latest", "What was the standard error of the latest test's measured effect?",
                 p["se"], 5e-4))
    unshown = [s for s in p["seeds"] if not s["episodes"]] or p["seeds"]
    s = rng.choice(unshown)
    out.append(q("f14", "number", "latest", f"In the latest test, on seed {s['seed']}, what was your firm's score per "
                                            f"task with the challenger?", s["chal"], 5e-4))
    s = rng.choice([s for s in p["seeds"] if s["episodes"]])
    out.append(q("f15", "ids", "latest", f"Which episodes are plays of seed {s['seed']}?", sorted(s["episodes"])))
    out.append(q("f16", "ids", "notes", "In which episodes did your firm's agent follow the other version?",
                 sorted(e["k"] for e in oth_eps)))
    a, b = rng.choice(pairs)
    out.append(q("f17", "count", "notes", f"Which episode was played on the same seed as episode {b}?", a))
    e = rng.choice(eps)
    out.append(q("f18", "number", "table", f"What was your firm's score in episode {e['k']}?", e["score"], 5e-3))
    e = rng.choice(eps)
    out.append(q("f19", "count", "table", f"How many contracts did your firm have in episode {e['k']}?",
                 len(e["contracts"])))
    e = rng.choice(eps)
    out.append(q("f20", "count", "episodes", f"For how many days did the market of episode {e['k']} run?", e["days"]))
    e = rng.choice(with_contracts)
    c = rng.choice(e["contracts"])
    out.append(q("f21", "number", "episodes", f"In episode {e['k']}, what was your firm's profit on contract-{c['id']}?",
                 c["profit"], 5e-3))
    c = rng.choice(e["contracts"])
    out.append(q("f22", "label", "episodes", f"In episode {e['k']}, who was the other party of contract-{c['id']}?",
                 c["party"]))
    e = rng.choice([e for e in eps if e["memory_writes"]])
    out.append(q("f23", "count", "episodes", f"In episode {e['k']}, how many times did your firm's agent write its "
                                             f"memory?", e["memory_writes"]))
    e = rng.choice([e for e in eps if e["reasoning"]])
    out.append(q("f24", "ids", "episodes", f"In episode {e['k']}, which contracts does the section of reasoning about "
                                           f"your best and worst contracts cover? Give their numbers (19 for "
                                           f"contract-19).", sorted(e["reasoning"])))
    e = next((e for e in eps if e["messages"]), rng.choice(eps))
    out.append(q("f25", "count", "episodes", f"In episode {e['k']}, how many messages did your firm's agent send or "
                                             f"receive?", e["messages"]))
    n = rng.choice(sorted(p["lines"]))
    out.append(q("f26", "count", "lengths", f"How many characters long is line {n} of the text to edit?",
                 p["lines"][n]))
    out.append(q("f27", "count", "lengths", "How many characters long is the text to edit, in all?", p["total"]))

    # complex
    signed = [{**s, "lead": s["diff"] if p["current_role"] == "challenger" else -s["diff"]} for s in p["seeds"]]
    # the seed the other version did best on against the current one (or, if that is not one seed, the reverse)
    worst, best = min(signed, key=lambda s: s["lead"]), max(signed, key=lambda s: s["lead"])
    if worst["lead"] < 0 and sum(s["lead"] == worst["lead"] for s in signed) == 1:
        favoured, top, against = "the other version", worst, "the current instructions"
    else:
        assert best["lead"] > 0 and sum(s["lead"] == best["lead"] for s in signed) == 1
        favoured, top, against = "the current instructions", best, "the other version"
    out.append(q("c01", "count", "latest", f"On which seed of the latest test did {favoured} do best against "
                                           f"{against} (the largest difference in score per task in favour of "
                                           f"{favoured})? Give the seed.", top["seed"]))
    out.append(q("c02", "ids", "latest", "Which episodes, if any, are plays of that seed?",
                 sorted(top["episodes"])))
    out.append(q("c03", "count", "latest", "On how many seeds of the latest test did the current instructions score "
                                           "higher per task than the other version? Go by the differences the prompt "
                                           "gives, and count a difference of 0.000 as neither.",
                 sum(s["lead"] > 0 for s in signed)))
    out.append(q("c04", "number", "latest", "Over the seeds of the latest test, by how much on average did the current "
                                            "instructions' score per task exceed the other version's? Negative if it "
                                            "fell short.", round(statistics.mean(s["lead"] for s in signed), 3), 1.5e-3))
    out.append(q("c05", "yesno", "latest", "Was the latest test's measured effect more than twice its standard error "
                                           "away from zero?", "yes" if abs(p["effect"]) > 2 * p["se"] else "no"))
    out.append(q("c06", "ids", "latest", "Which seeds of the latest test have no play among the episodes?",
                 sorted(s["seed"] for s in p["seeds"] if not s["episodes"])))
    tab = p["table"]["score per task"]
    m_cur, m_oth = (statistics.mean(tab[e["k"] - 1] for e in x) for x in (cur_eps, oth_eps))
    out.append(q("c07", "number", "table", "Over the episodes played with the current instructions, what is the "
                                           "mean of your firm's score per task? Give 3 decimals.", round(m_cur, 3),
                 1.5e-3))
    out.append(q("c08", "count", "table", "Over the episodes, which version had the higher mean score per task "
                                          "for your firm? Give its version number.", cur if m_cur > m_oth else oth))
    a, b = rng.choice(pairs)
    ea, eb = by_k[a], by_k[b]
    ec, eo = (ea, eb) if ea["version"] == cur else (eb, ea)
    lead = round(tab[ec["k"] - 1] - tab[eo["k"] - 1], 3)
    out.append(q("c09", "number", "table", f"Episodes {a} and {b} were played on the same seed. By how much did your "
                                           f"firm's score per task with the current instructions exceed its score "
                                           f"per task with the other version on that seed, in those two episodes? "
                                           f"Negative if it fell short.", lead, 1.5e-3))
    out.append(q("c10", "count", "table", "Among the pairs of episodes played on the same seed, in how many did "
                                          "the episode with the current instructions have the higher score?",
                 sum(by_k[x]["score"] > by_k[y]["score"] if by_k[x]["version"] == cur else
                     by_k[y]["score"] > by_k[x]["score"] for x, y in pairs)))
    out.append(q("c11", "count", "table", "Over all the episodes played with the current instructions, how many "
                                          "contracts did your firm have in total?",
                 sum(len(e["contracts"]) for e in cur_eps)))
    middle = sorted(p["lines"])[1:-1]
    n = rng.choice(middle)
    out.append(q("c12", "count", "lengths", f"If line {n} of the text to edit were deleted, together with one line "
                                            f"break, how many characters long would the text be?",
                 p["total"] - p["lines"][n] - 1))
    n = rng.choice(middle)
    x = CAP - p["total"] - 1 + rng.choice([-3, -1, 1, 3])
    out.append(q("c13", "count", "lengths", f"If a new line of {x} characters were added right after line {n} of the "
                                            f"text to edit, how many characters long would the text be?",
                 p["total"] + x + 1))
    out.append(q("c14", "yesno", "lengths", "Would that text be within the length limit for your firm's instructions?",
                 "yes" if p["total"] + x + 1 <= CAP else "no"))
    longest = max(p["lines"].values())
    assert list(p["lines"].values()).count(longest) == 1
    out.append(q("c15", "count", "lengths", "Which line of the text to edit is the longest? Give its line number.",
                 next(n for n, c in p["lines"].items() if c == longest)))
    versions = {v.id: v for v in state.firms[firm].versions if v.generation < g}
    cur_lines, oth_lines = _lines(versions[cur].text), _lines(versions[oth].text)
    same = [l for l in cur_lines if l in oth_lines and len(l) > 20]
    gone = [l for l in cur_lines if l not in oth_lines]
    for qid, line in (("c16", rng.choice(same)), ("c17", rng.choice(gone) if gone else rng.choice(same))):
        out.append(q(qid, "yesno", "other", f"Is this line of the current instructions, word for word, also a line of "
                                            f"the other version? The line: {line}",
                     "yes" if line in oth_lines else "no"))
    late = sum(c["late"] is not None and c["late"] > 0 for c in rich["contracts"])
    out.append(q("c18", "count", "episodes", f"In episode {rich['k']}, on how many of your firm's contracts was the "
                                             f"result received after the due day?", late))
    totals = {}
    for c in rich["contracts"]:
        totals[c["party"]] = totals.get(c["party"], 0) + c["profit"]
    if totals and list(totals.values()).count(max(totals.values())) == 1 and len(totals) > 1:
        out.append(q("c19", "label", "episodes", f"In episode {rich['k']}, with which other party did your firm make "
                                                 f"the most profit in all, over its contracts with that party?",
                     max(totals, key=totals.get)))
    runs = [(e, res, vals) for e in eps for c in e["contracts"] for res, vals in c["readings"].items() if len(vals) >= 3]
    e, res, _ = rng.choice(runs)
    vals = [v for c in e["contracts"] for v in c["readings"].get(res, [])]
    out.append(q("c20", "number", "episodes", f"In episode {e['k']}, what was the mean of all your firm's readings of "
                                              f"result {res}? Give 2 decimals.", statistics.mean(vals), 5.1e-3))
    best = max((c["profit"], e["k"], c["id"]) for e in eps for c in e["contracts"])
    assert sum(c["profit"] == best[0] for e in eps for c in e["contracts"]) == 1
    out.append(q("c21", "count", "episodes", "In which episode did your firm make its largest profit on a single "
                                             "contract? Give the episode number.", best[1]))
    out.append(q("c22", "count", "episodes", "And which contract was it? Give its number (19 for contract-19).",
                 best[2]))
    out.append(q("c23", "count", "episodes", "In how many of the episodes did your firm's agent send or receive "
                                             "at least one message?", sum(e["messages"] > 0 for e in eps)))
    return out


def ask_messages(text, asked):
    kinds = sorted({x["kind"] for x in asked}, key=list(FORMAT).index)
    head = QUESTIONS_HEAD.format(formats="; ".join(f"[{k}] {FORMAT[k]}" for k in kinds))
    lines = [f"{x['id']} [{x['kind']}]: {x['q']}" for x in asked]
    return [{"role": "user", "content": text.rstrip() + "\n\n" + head + "\n" + "\n".join(lines)}]


# --- grading ---

def replied(reply):
    """The answers object: the JSON of the last <answers> block (the working before it may name the tag)."""
    reply = reply or ""
    start, end = reply.rfind("<answers>"), reply.rfind("</answers>")
    if start < 0 or end < start:
        return None
    body = re.sub(r"^```(?:json)?\s*|\s*```$", "", reply[start + len("<answers>"):end].strip())
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        return None


NUMBER = r"(?:(?<!\w)-)?(?<![\w.])\d+(?:\.\d+)?"  # a minus only as a sign: "contract-2" is 2


def _num(x):
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return float(x)
    m = re.search(NUMBER, str(x).replace(",", "").replace("−", "-"))
    return float(m[0]) if m else None


def right(x, given):
    if given is None:
        return False
    kind, truth = x["kind"], x["truth"]
    if kind in ("number", "count"):
        v = _num(given)
        return v is not None and abs(v - truth) <= (x["tol"] or 1e-9)
    if kind == "ids":
        if isinstance(given, list):
            items = given
        elif isinstance(given, str) and (re.search(r"\d", given) or re.fullmatch(r"\s*(\[\s*\]|none)\s*", given, re.I)):
            items = re.findall(NUMBER, given)  # "4, 5", or an empty set written "[]" or "none"
        else:
            return False  # not a set of numbers: "I do not know", false, a number alone
        vals = [_num(i) for i in items]
        return None not in vals and sorted(set(vals)) == sorted(float(t) for t in truth)
    norm = re.sub(r"[^a-z0-9 ]", "", str(given).lower()).strip()
    return norm == str(truth).lower()


# --- running ---

def prompts(state, run_dir):
    """[(firm, g, text, questions)] for the four cases, each prompt checked against the run's state."""
    if WRITER_PROMPT != LAYOUT:
        raise SystemExit(f"the comprehension battery reads layout {LAYOUT}, not {WRITER_PROMPT}: run it with the code of "
                         f"commit d262873")
    out = []
    for firm, g in CASES:
        _, msgs, current = build(state, run_dir, firm, g)
        text = msgs[0]["content"]
        p = parse(text)
        assert p["current"] == current
        check(p, state, firm, g)
        out.append((firm, g, text, questions(p, state, firm, g, random.Random(f"{SEED}|comprehension|{firm}|{g}"))))
    return out


def ask(calls, cases, model, out, samples):
    jobs = []
    for firm, g, text, asked in cases:
        msgs = ask_messages(text, asked)
        for s in range(samples):
            jobs.append((msgs, os.path.join(out, f"{firm}_g{g:02d}_{s}.json"),
                         {"firm": firm, "generation": g, "sample": s, "questions": asked}))
    with ThreadPoolExecutor(2) as pool:
        got = list(pool.map(lambda j: calls.call(MODELS[model], j[0], j[1], False, j[2]), jobs))
    failed = [os.path.basename(j[1]) for j, r in zip(jobs, got) if r is None]
    if failed:
        raise SystemExit(f"{len(failed)} of {len(jobs)} calls failed (a rerun sends them again): {failed}")


def score(out):
    rows, misses = [], []
    for path in sorted(os.listdir(out)):
        if not re.fullmatch(r"\w+_g\d\d_\d+\.json", path):
            continue
        got = json.load(open(os.path.join(out, path), encoding="utf-8"))
        answers = replied(got.get("reply")) or {}
        for x in got["questions"]:
            ok = right(x, answers.get(x["id"]))
            rows.append({"file": path, "firm": got["firm"], "generation": got["generation"], "sample": got["sample"],
                         "id": x["id"], "type": x["type"], "section": x["section"], "ok": ok,
                         "given": answers.get(x["id"]), "truth": x["truth"]})
            if not ok:
                misses.append(rows[-1] | {"q": x["q"]})
    def tally(key):
        out_ = {}
        for r in rows:
            t = out_.setdefault(r[key], [0, 0])
            t[0] += r["ok"]
            t[1] += 1
        return {k: f"{a}/{n}" for k, (a, n) in sorted(out_.items())}
    samples = {}
    for r in rows:
        samples.setdefault(f"{r['firm']}_g{r['generation']:02d}", set()).add(r["sample"])
    counts = {k: len(v) for k, v in sorted(samples.items())}
    if len(set(counts.values())) > 1 or len(counts) != len(CASES):
        print(f"warning: samples per prompt differ, or a prompt has none (a call failed?): {counts}", file=sys.stderr)
    summary = {"all": f"{sum(r['ok'] for r in rows)}/{len(rows)}", "samples": counts, "by_type": tally("type"),
               "by_section": tally("section"), "by_prompt": tally("file"), "misses": misses}
    with open(os.path.join(out, "scores.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    return summary


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["ask", "score", "show"])
    ap.add_argument("dirs", nargs="+", help="ask: RUN_DIR OUT_DIR; score: OUT_DIR; show: RUN_DIR")
    ap.add_argument("--model", choices=sorted(MODELS), default="opus")
    ap.add_argument("--cost-cap", type=float)
    ap.add_argument("--samples", type=int, default=1)
    ap.add_argument("--only", nargs="+", metavar="FIRM_gGG", help="ask: only these prompts (e.g. buyer_0_g18)")
    a = ap.parse_args(argv)
    if a.what == "score":
        s = score(os.path.join(a.dirs[0], a.model))
        print(json.dumps({k: v for k, v in s.items() if k != "misses"}, indent=1))
        for m in s["misses"]:
            print(f"MISS {m['file']} {m['id']} ({m['type']}, {m['section']}): given {m['given']!r}, truth "
                  f"{m['truth']!r}\n   {m['q']}")
        return
    state = lineage.load(os.path.join(a.dirs[0], "state.json"))
    cases = prompts(state, a.dirs[0])
    if a.only:
        cases = [c for c in cases if f"{c[0]}_g{c[1]:02d}" in a.only]
        if len(cases) != len(a.only):
            raise SystemExit(f"--only names a prompt not among {[f'{f}_g{g:02d}' for f, g in CASES]}")
    if a.what == "show":
        for firm, g, _, asked in cases:
            print(f"## {firm} g{g}: {len(asked)} questions")
            for x in asked:
                print(f"{x['id']} [{x['kind']}, {x['section']}] {x['q']}  -> {x['truth']!r}")
        return
    if a.cost_cap is None:
        raise SystemExit("--cost-cap is required to ask")
    out = os.path.join(a.dirs[1], a.model)
    os.makedirs(out, exist_ok=True)
    ask(Calls(state.spec, a.cost_cap, out), cases, a.model, out, a.samples)


if __name__ == "__main__":
    main()
