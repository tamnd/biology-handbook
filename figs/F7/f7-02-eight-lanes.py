"""F7, Chapter 2, fig:f7-02-eight-lanes. The milestone: eight lanes, and a box to cross out each (made-up numbers)."""

import math

from _f7_02 import CODE, PALE, band, inch, lines, say  # noqa: F401
from bhb.figlib import figure

LADDER = (150, 100, 75, 50, 37)
HIGH = 1.5
LANES = [  # name, temperature, X, Pgk1
    ("load|only", "", 0, 0),
    ("pure|X", "", 200, 0),
    ("with|gene", "25", 100, 100),
    ("with|gene", "37", 297, 100),
    ("no|gene", "25", 0, 98),
    ("no|gene", "37", 1, 103),
    ("again|lane 4", "37", 290, 97),
    ("gene|back", "37", 270, 101),
]


def place(mass):
    """The height of a band: equal steps for equal factors of the mass."""
    return HIGH - 0.12 - (HIGH - 0.24) * math.log(170 / mass) / math.log(170 / 32)


@figure(
    "f7-02-eight-lanes",
    size=(5.29, 3.4),
    alt=(
        "A blot with a ladder and eight lanes, with bands for X and Pgk1. 1 loading solution: empty. 2 pure X: X only. "
        "3 with the gene, 25 degrees: weak X. 4 with the gene, 37 degrees: strong X. 5 and 6 without the gene, 25 and 37 degrees: "
        "no X. 7 the tube of lane 4 again: strong X. 8 gene put back, 37 degrees: strong X. Pgk1 is in lanes 3 to 8. "
        "A box for a cross stands under each lane."
    ))
def eight(c):
    inch(c)
    x0, x1 = 0.42, 4.72
    c.rounded_rect(x0, 0, x1, HIGH, 0.03, fill=PALE, color="ink", width=0.9)
    for m in LADDER:
        c.segment((x0 + 0.07, place(m)), (x0 + 0.29, place(m)), color="ink", width=1.8)
        c.text((x0 - 0.03, place(m)), f"${m}$", pos="left", gap=1)
    say(c, 0.0, HIGH + 0.14, "kDa", pos="right", gap=0)
    for k, (name, warm, a, b) in enumerate(LANES):
        x = x0 + 0.57 + 0.49 * k
        lines(c, (x, HIGH + 0.77), name)
        say(c, x, HIGH + 0.45, warm or "{-}")
        c.text((x, HIGH + 0.16), rf"\strut\textbf{{{k + 1}}}")
        band(c, x, place(102.0), min(a / 300, 1), 0.4, "series1", 0.15)
        band(c, x, place(44.7), 0.75 * b / 100, 0.4, "muted", 0.12)
        c.rounded_rect(x - 0.1, -0.34, x + 0.1, -0.14, 0.015, fill="white", color="ink", width=0.9)
    say(c, x1 + 0.05, place(102.0), "X", pos="right", gap=0, color="series1")
    say(c, x1 + 0.05, place(44.7), "Pgk1", pos="right", gap=0, color="mutedtext")
    say(c, x1 + 0.05, HIGH + 0.45, "°C", pos="right", gap=0)
