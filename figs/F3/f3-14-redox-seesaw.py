"""F3, Chapter 14, fig:f3-14-redox-seesaw. A seesaw: one partner is oxidised and rises, and the other is reduced and
falls."""

import numpy as np
from _f3_kit import CODE, ball, inch, lines, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-14-redox-seesaw", size=(4.75, 2.7),
        alt="A seesaw balanced on a pivot. On the left seat a molecule is lettered A and rises, with an arrow up"
            " labelled oxidised, loses electrons, level rises. On the right seat a molecule is lettered B and"
            " falls, with an arrow down labelled reduced, gains electrons, level falls. A curved arrow of two"
            " electrons runs from A across the pivot to B. Below the pivot a note reads A is the reducing agent,"
            " it is oxidised; B is the oxidising agent, it is reduced. A caption reads one partner goes up only if"
            " the other goes down, so oxidation and reduction always come as a pair.")
def redox_seesaw(c):
    inch(c)
    def plank(x):
        return -0.28 * (x - 2.35)

    c.segment((1.15, plank(1.15)), (3.55, plank(3.55)), width=3.0, color="muted")
    c.path([(2.35, -0.03), (2.05, -0.55), (2.65, -0.55)], fill=tint("ink", 0.8), color="ink", width=1.0, closed=True)
    c.segment((1.6, -0.55), (3.1, -0.55), color="muted", width=1.0)
    a, b = np.array([1.5, plank(1.5) + 0.25]), np.array([3.3, plank(3.3) + 0.25])
    ball(c, a, 0.2, "A", fill="accent", k=0.75)
    ball(c, b, 0.2, "B", fill="dna", k=0.75)
    push(c, a + (0.17, 0.17), b + (-0.05, 0.25), bend=0.3)
    c.text((2.55, 1.08), "two electrons", pos="center", color="accent")
    c.arrow((1.02, 0.25), (1.02, 0.95), color="accent", width=1.5)
    lines(c, (0.94, 0.6), "oxidised:|loses electrons,|level rises", pos="left", align="right", gap=0, color="accent")
    c.arrow((3.72, 0.25), (3.72, -0.45), color="dna", width=1.5)
    lines(c, (3.8, -0.1), "reduced:|gains electrons,|level falls", pos="right", align="left", gap=0, color="dna")
    lines(c, (2.35, -0.7), "A is the reducing agent: it is oxidised|B is the oxidising agent: it is reduced", pos="below", gap=0)
    c.text((2.35, -1.22), "one partner goes up only if the other goes down", pos="center", color="muted")
