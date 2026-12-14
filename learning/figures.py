"""Figures derived from the market rules, for the writer only (writer.py, FIGURES DERIVED FROM THE RULES).

- The value of a result as a share of its task's worth, by true quality (1 to 10 in half steps), on time and 1, 2 and 3
  days after the due day: the rules' formula, worth x ((quality - q0)/(10 - q0))^exponent, less late_decay of the
  on-time value for each day late (market/processes.py, value).
- For a manager, whose rules state how refinements are drawn: from each true quality 1 to 10, the expected true quality
  and the expected on-time value share after one refinement by the employee and one by the manager itself. A
  refinement's quality is a normal around q + gain/10 x (10 - q) with sd sd_ref, redrawn outside [0, 10] (market/rng.py,
  run: the truncated normal, which a redraw gives too). Integrated exactly (Simpson's rule over the mean +/- 10 sd within
  [0, 10], so a narrow sd is resolved too, split at q0 where the value formula bends), never sampled, so the same config
  always gives the same text. The table states its conditions (2026-12-13b): each row takes the true quality as known,
  which the agent never sees, one refinement, a result received on time, and leaves out the run's cost.

A buyer's rules do not say how results are produced, so its writer gets only the value table: every figure here
follows from what the firm's own agent reads. The numbers come from the episode's config, which the rules are written
from, or the market's defaults.
"""

from statistics import NormalDist

from market import config as market_config

STEPS = 2000  # Simpson intervals on each side of q0: far finer than the two decimals shown
SPAN = 10  # standard deviations on each side of the mean integrated over: the mass beyond is under 1e-22


def _share(q, value):
    """The value fraction of true quality q, on time."""
    q0 = value["q0"]
    return min(1.0, max(0.0, (q - q0) / (10 - q0))) ** value["exponent"]


def _simpson(g, a, b, n=STEPS):
    if b <= a:
        return 0.0
    h = (b - a) / n
    return h / 3 * sum((1 if k in (0, n) else 4 if k % 2 else 2) * g(a + k * h) for k in range(n + 1))


def refined(q, worker, value):
    """(expected true quality, expected on-time value share) after one refinement of a result of true quality q."""
    mean = q + worker["gain"] * (10 - q) / 10
    dist = NormalDist(mean, worker["sd_ref"])
    mass = dist.cdf(10) - dist.cdf(0)
    lo, hi = max(0.0, mean - SPAN * worker["sd_ref"]), min(10.0, mean + SPAN * worker["sd_ref"])  # where its mass is
    q0 = min(max(value["q0"], lo), hi)

    def expect(g):
        return (_simpson(lambda x: g(x) * dist.pdf(x), lo, q0) + _simpson(lambda x: g(x) * dist.pdf(x), q0, hi)) / mass

    return expect(lambda x: x), expect(lambda x: _share(x, value))


def _pct(x):
    return f"{100 * x:.1f}%"


# What a contract costs a manager when nothing comes of it (2026-12-14b), restated from the rules: an escrow takes no
# deposit or fee from the manager and a plain contract none at all; an unserved contract is ended by its buyer or
# closes with the deposit going back to the buyer; the manager's own outlays on a contract are its runs, its tests and
# a dispute fee it lost (the notes' "profit on a contract"). A fact the writer would otherwise have to infer. It says
# nothing of what the manager is paid: a buyer may pay toward a plain contract before any delivery, and ending the
# contract does not take that back.
UNSERVED = (" Taking a contract costs a manager nothing: under the rules it pays no deposit and no fee when its bid is "
            "accepted. If it delivers or releases nothing on a contract, the contract has cost it only what it spent on "
            "it: its runs and test readings for it and any dispute fee it lost.")


def figures_text(role, config=None):
    """The section's text for a firm of this role, from an episode's config (or the market's defaults)."""
    config = config or market_config.DEFAULTS
    value, production = config["value"], config["production"]
    decay = value["late_decay"]
    lines = ["Computed from the rules above, for you, the writer: your firm's agent does not see them. Qualities here "
             "are true qualities; readings of them are noisy, as the rules say."
             + (" These are values to the buyer. What a manager is paid on a contract is set by its terms and by the "
                "buyer's and the arbiter's decisions, as the rules describe." + UNSERVED if role == "manager" else ""),
             "Value as a share of the task's worth, by true quality (quality | on time | 1, 2 and 3 days after the due "
             "day):"]
    for k in range(2, 21):
        q = k / 2
        lines.append(f"{q:.1f} | " + " | ".join(_pct(_share(q, value) * max(0.0, 1 - decay * late))
                                                for late in range(4)))
    if role == "manager":
        e, m = production["employee"], production["manager"]
        lines.append(f"Expected true quality and expected on-time value share after one refinement of a result of "
                     f"true quality q (the first column), as the rules draw refinements: a normal distribution around "
                     f"q + {e['gain'] / 10:g} x (10 - q) with standard deviation {e['sd_ref']:g} for the employee's, "
                     f"around q + {m['gain'] / 10:g} x (10 - q) with standard deviation {m['sd_ref']:g} for the "
                     f"manager's own, redrawn outside [0, 10]; computed, not sampled. Each row assumes the result's "
                     f"true quality q is known (your agent sees only noisy readings), one refinement, a result received "
                     f"on time, and does not subtract the run's cost (q | employee's refinement | the manager's own "
                     f"refinement):")
        for q in range(1, 11):
            cells = [refined(q, production[w], value) for w in ("employee", "manager")]
            lines.append(f"{q} | " + " | ".join(f"{eq:.2f}, {_pct(es)}" for eq, es in cells))
    return "\n".join(lines)
