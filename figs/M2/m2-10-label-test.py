"""M2, Chapter 10, fig:m2-10-label-test. A label at carbon 1 and a label at carbon 6: the logic, and one person of 1961."""

import numpy as np
from _m2_10 import RED, carbon, chain, inch, lines
from bhb.figlib import figure

ONE = (5.7, 17.1, 28.6, 38.2, 45.7)  # subject C.B., glucose with the label at carbon 1, percent of the dose, 1 to 5 hours
SIX = (3.7, 13.0, 23.3, 31.8, 38.9)  # the same person, the label at carbon 6 [@segal1961]
C6 = "series4"


@figure("m2-10-label-test", size=(5.29, 3.0),
        alt="Panel a: glucose with six discs. By way of glycolysis carbon 1 and carbon 6 both end in the methyl group of"
            " pyruvate. By way of the pentose phosphate path carbon 1 leaves at once as carbon dioxide. Panel b: a graph of"
            " the percentage of the label in the breath over five hours. The line for carbon 1 climbs to 46 percent and lies"
            " above the line for carbon 6, which climbs to 39 percent.")
def draw(c):
    inch(c)
    marks = {1: RED, 6: C6}
    c.text((0.0, 2.62), "(a)", pos="right", gap=0)
    chain(c, 0.78, 2.28, range(1, 7), marks=marks, dark=(1, 6), p=False, across=True, step=0.225)
    c.text((1.34, 2.44), "glucose", pos="above")
    # glycolysis
    c.arrow((0.95, 2.12), (0.52, 1.52), color="ink", width=1.3)
    c.text((0.66, 1.86), "glycolysis", pos="left", gap=2)
    for y, row in ((1.30, (1, 2, 3)), (1.02, (6, 5, 4))):
        chain(c, 0.28, y, row, marks=marks, dark=(1, 6), p=False, across=True, step=0.225)
    c.text((0.50, 0.80), "two pyruvate", pos="center")
    lines(c, (0.50, 0.40), "1 and 6 share|one fate")
    # the pentose phosphate path
    c.arrow((1.74, 2.12), (1.92, 1.52), color="ink", width=1.3)
    lines(c, (1.92, 1.92), "pentose|phosphate|path", pos="right", gap=1, align="left")
    chain(c, 1.42, 1.02, range(2, 7), marks=marks, dark=(1, 6), p=False, across=True, step=0.225)
    carbon(c, (1.42, 1.36), 1, dark=True, color=RED)
    c.label((1.52, 1.36), r"\mathrm{CO_2}", pos="right", gap=1)
    lines(c, (1.92, 0.40), "1 is out|at once")
    # (b)
    x0, y0, w, h = 3.42, 0.50, 1.72, 1.72
    c.text((2.96, 2.62), "(b)", pos="right", gap=0)
    lines(c, (3.26, 2.62), "label in the breath, percent", pos="right", gap=0, align="left")
    c.path([(x0, y0 + h + 0.08), (x0, y0), (x0 + w, y0)], color="ink", width=1.0)

    def at(t, v):
        return np.array([x0 + w * t / 5.25, y0 + h * v / 50])

    for t in range(6):
        c.path([at(t, 0), at(t, 0) - (0, 0.05)], color="ink", width=0.9)
        c.label(at(t, 0) - (0, 0.05), str(t), pos="below", gap=1)
    for v in range(0, 51, 10):
        c.path([at(0, v), at(0, v) - (0.05, 0)], color="ink", width=0.9)
        c.label(at(0, v) - (0.05, 0), str(v), pos="left", gap=1)
    for row, col in ((ONE, RED), (SIX, C6)):
        pts = [at(t + 1, v) for t, v in enumerate(row)]
        c.path([at(0, 0), *pts], color=col, width=1.5)
        for p in pts:
            c.circle(p, 0.035, fill=col, color=col, width=0.5)
    c.text(at(2.95, 30.5) + (-0.05, 0.05), "carbon 1", pos="left", gap=1, color=RED)
    c.text(at(3.35, 25.0) + (0.02, -0.04), "carbon 6", pos="right", gap=1, color=C6)
    c.text((x0 + w / 2, 0.14), "hours", pos="center")
