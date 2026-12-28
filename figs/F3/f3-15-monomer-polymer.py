"""F3, Chapter 15, fig:f3-15-monomer-polymer. One unit, a chain of five units, and a long chain that folds."""

import numpy as np
from _f3_15 import along, chain
from _f3_kit import CODE, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-15-monomer-polymer", size=(4.75, 1.8),
        alt="Three drawings left to right joined by arrows. On the left, one small shape labelled a monomer, one"
            " unit, with two small marks on its sides where it can join. In the middle, five of the shapes joined"
            " in a line through those marks, labelled a polymer, a chain of units. On the right, a long wavy line"
            " of many of the shapes, folded back on itself, labelled a macromolecule, a chain large enough to hold"
            " its own shape. A caption reads one unit, a chain of units, and a chain so long it is a molecule of"
            " its own kind.")
def monomer_polymer(c):
    inch(c)
    def unit(x, y, ends=True):
        if ends:
            c.segment((x - 0.2, y), (x + 0.2, y), width=1.6, color="accent")
        c.circle((x, y), 0.12, fill=tint("protein", 0.6), color="ink", width=1.0)

    unit(0.42, 0)
    c.arrow((0.85, 0), (1.12, 0), color="muted", width=1.2)
    c.segment((1.25, 0), (2.85, 0), width=1.6, color="accent")
    for i in range(5):
        unit(1.45 + 0.3 * i, 0, False)
    c.arrow((3.0, 0), (3.27, 0), color="muted", width=1.2)
    t = np.linspace(0.05, 0.93, 400)
    x = 3.42 + 1.12 * t + 0.13 * np.sin(2 * np.pi * 4.5 * t)
    y = 0.36 * np.sin(2 * np.pi * 2.6 * t + 0.4) * (0.75 + 0.25 * np.cos(2 * np.pi * 1.3 * t))
    chain(c, along(np.stack([x, y], axis=1), 0.115), r=0.05)
    lines(c, (0.42, -0.48), "a monomer:|one unit", pos="below", gap=0)
    lines(c, (2.05, -0.48), "a polymer:|a chain of units", pos="below", gap=0)
    lines(c, (3.98, -0.48), "a macromolecule: a chain|so long that it holds|its own shape", pos="below", gap=0)
