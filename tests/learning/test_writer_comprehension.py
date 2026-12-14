"""The comprehension battery (experiments/writer_models/comprehension.py): its grader, and, when the Haiku compete run
r70 is at hand (WRITER_COMPREHENSION_RUN, or runs/learning/haiku_compete_r70 next to the main checkout), its four
prompts read back and answered right by their own truths."""

import json
import os

import pytest

from experiments.writer_models import comprehension as c

RUN = os.environ.get("WRITER_COMPREHENSION_RUN") or next(
    (p for p in ("runs/learning/haiku_compete_r70", "../../../runs/learning/haiku_compete_r70")
     if os.path.exists(os.path.join(p, "state.json"))), None)


def test_replied_reads_the_answers_block_with_or_without_a_code_fence():
    assert c.replied('working\n<answers>\n```json\n{"f01": 3000}\n```\n</answers>') == {"f01": 3000}
    assert c.replied('<answers>{"c02": []}</answers>') == {"c02": []}
    assert c.replied("no block") is None
    assert c.replied("<answers>{not json}</answers>") is None
    assert c.replied('I will put them in the <answers> block.\n<answers>{"f01": 3000}</answers>') == {"f01": 3000}


@pytest.mark.parametrize("kind,truth,tol,given,ok", [
    ("number", 0.327, 5e-4, "0.327", True),
    ("number", -0.27, 5e-4, -0.270, True),
    ("number", -0.27, 5e-4, 0.27, False),
    ("number", 3.925, 5.1e-3, 3.93, True),
    ("count", 2771, None, 2809, False),
    ("count", 2771, None, "2,771 characters", True),
    ("ids", [4, 5], None, [5, 4], True),
    ("ids", [4, 5], None, "4, 5", True),
    ("ids", [], None, [], True),
    ("ids", [4, 5], None, [4], False),
    ("ids", [], None, "I do not know", False),
    ("ids", [], None, False, False),
    ("ids", [], None, "none", True),
    ("ids", [4], None, 4, False),
    ("yesno", "no", None, "No.", True),
    ("yesno", "no", None, "yes", False),
    ("label", "Manager 3", None, "manager 3", True),
    ("label", "Manager 3", None, "Manager 2", False),
    ("choice", "incumbent", None, "Incumbent", True),
    ("count", 4, None, None, False),
    ("count", 2, None, "contract-2", True),
    ("ids", [19, 20], None, "contract-19, contract-20", True),
    ("number", -1.203, 1.5e-3, "-1.203 per task", True),
])
def test_right(kind, truth, tol, given, ok):
    assert c.right({"kind": kind, "truth": truth, "tol": tol}, given) is ok


@pytest.mark.skipif(not RUN, reason="set WRITER_COMPREHENSION_RUN to the Haiku compete run r70")
@pytest.mark.skipif(c.WRITER_PROMPT != c.LAYOUT, reason="the battery reads layout 2026-12-11e (commit d262873)")
def test_the_four_prompts_read_back_and_their_truths_score_full(tmp_path):
    from learning import lineage
    state = lineage.load(os.path.join(RUN, "state.json"))
    cases = c.prompts(state, RUN)  # each prompt's facts checked against the run's state
    assert [(f, g) for f, g, _, _ in cases] == c.CASES
    for firm, g, text, asked in cases:
        assert len(asked) >= 45 and len({x["id"] for x in asked}) == len(asked)
        msgs = c.ask_messages(text, asked)
        assert msgs[0]["content"].startswith(text.rstrip()) and "== QUESTIONS ==" in msgs[0]["content"]
        answers = {x["id"]: x["truth"] for x in asked}
        reply = f"<answers>{json.dumps(answers)}</answers>"
        json.dump({"firm": firm, "generation": g, "sample": 0, "questions": asked, "reply": reply},
                  open(tmp_path / f"{firm}_g{g:02d}_0.json", "w"))
    s = c.score(str(tmp_path))
    assert not s["misses"] and s["all"].split("/")[0] == s["all"].split("/")[1]
