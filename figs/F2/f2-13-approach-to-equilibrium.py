"""F2, Chapter 13, fig:approach-to-equilibrium. The same final mixture is reached from either side."""

import math

from _f2_13 import CODE, w
from _f2_kit import frame, lines
from bhb.figlib import figure, tint

REACTANT, PRODUCT, LONG = 0.65, 1.2, 3.75          # the two steady levels and the end of the time axis


def run(c, start, end, color, dash):
    c.path([(LONG * i / 100, end + (start - end) * math.exp(-4.5 * i / 100)) for i in range(101)], color=color,
           width=1.5, dash=dash)


@figure("f2-13-approach-to-equilibrium", size=(w(0.85), 2.8),
        alt="A graph with time along the bottom and concentration up the side. Two runs are shown. In the first run"
            " the reactant starts high and falls to a steady level, while the product starts at zero and rises to a"
            " steady level; the two level off together. In the second run, started from pure product, the product"
            " falls and the reactant rises, and both settle at the very same two steady levels as the first run. A"
            " shaded band on the right marks the shared final mixture.")
def approach_to_equilibrium(c):
    total = REACTANT + PRODUCT
    c.polygon([(2.75, 0), (LONG, 0), (LONG, 1.95), (2.75, 1.95)], fill=tint("plastid", 0.8), color=None)
    frame(c, 3.95, 2.15, "time", "concentration")
    run(c, total, REACTANT, "ink", "solid")
    run(c, 0, PRODUCT, "accent", "solid")
    run(c, 0, REACTANT, "ink", "dashed")
    run(c, total, PRODUCT, "accent", "dashed")
    lines(c, (3.25, 1.92), r"the same\\final mixture", pos="below", gap=0)
    c.text((3.25, PRODUCT - 0.03), "product", pos="below", color="accent")
    c.text((3.25, REACTANT - 0.03), "reactant", pos="below")
    for y, words, dash in ((2.08, "run 1, from the reactants", "solid"), (1.88, "run 2, from the product", "dashed")):
        c.path([(0.62, y), (0.92, y)], width=1.3, dash=dash)
        c.text((0.97, y), words, pos="right")
