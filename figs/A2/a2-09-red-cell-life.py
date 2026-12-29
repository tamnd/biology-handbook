"""A2, Chapter 9, fig:a2-09-red-cell-life (section 2). The life of a red cell as a loop with four stations."""

import numpy as np

from _a2_09 import PLASMA, WALL, disc, edge_on, head, line, oval, say, w
from bhb.figlib import figure, tint

PANELS = 4           # one station for each step of mech:a2-09-life-of-a-red-cell
W, H = w(1), 3.12
CELL = tint("water", 0.80)


def number(c, x, y, k):
    c.circle((x, y), 0.105, fill="white", color="ink", width=0.9)
    say(c, x, y, str(k))


@figure("a2-09-red-cell-life", size=(W, H), aspect="equal",
        alt="A loop with four numbered stations. 1, at the left: a cut piece of bone with red marrow, where a round cell pushes out its nucleus. 2, along the top: red discs "
            "travel through a vessel for about 120 days. 3, at the right: the spleen, where a large pale cell with a nucleus holds a red disc. 4, along the bottom: an arrow "
            "with the label iron leads from the spleen back to the marrow. A second arrow leads down from the large cell to a yellow drop, bilirubin, which leaves the body.")
def life(c):
    c.view(0, W, 0.33, H + 0.33)
    # the vessel along the top
    c.polygon([(1.30, 2.62), (4.02, 2.62), (4.02, 3.06), (1.30, 3.06)], fill=PLASMA, color=None)
    for y in (2.62, 3.06):
        c.segment((1.30, y), (4.02, y), color="membrane", width=1.8)
    for k, x in enumerate((1.58, 2.08, 2.58, 3.08, 3.52)):
        (disc if k % 2 == 0 else edge_on)(c, x, 2.84 + 0.05 * (-1) ** k, 0.16, angle=12 * k)
    c.arrow((3.72, 2.84), (3.98, 2.84), color="ink", width=1.2)
    number(c, 1.42, 3.28, 2)
    say(c, 1.58, 3.28, "in the blood, about 120 days", pos="right")
    # the marrow
    c.rounded_rect(0.10, 1.28, 1.16, 2.62, 0.16, fill=tint("membrane", 0.86), color="membrane", width=1.2)
    c.rounded_rect(0.22, 1.40, 1.04, 2.50, 0.12, fill=tint("energy", 0.86), color="membrane", width=0.7)
    c.circle((0.52, 2.20), 0.15, fill=CELL, color="dna", width=0.8)
    c.circle((0.52, 2.20), 0.09, fill=tint("dna", 0.45), color="dna", width=0.7)
    c.arrow((0.52, 2.02), (0.52, 1.90), color="ink", width=1.0)
    c.circle((0.52, 1.70), 0.15, fill=tint("energy", 0.55), color="energy", width=0.8)
    c.circle((0.74, 1.62), 0.085, fill=tint("dna", 0.45), color="dna", width=0.7)
    line(c, (0.62, 1.86), (0.86, 2.06), (0.93, 2.36), (1.24, 2.80), arrow="->", width=1.2)
    number(c, 0.20, 2.86, 1)
    say(c, 0.35, 2.86, "marrow", pos="right")
    # the spleen
    c.spline([(4.10, 2.30), (4.55, 2.52), (5.05, 2.34), (5.20, 1.86), (5.00, 1.40), (4.62, 1.26), (4.34, 1.44), (4.42, 1.80), (4.16, 1.98)], closed=True, fill=tint("signal", 0.86), color="signal", width=1.1)
    c.polygon(oval(4.74, 1.86, 0.30, 0.27), fill="white", color="ink", width=0.9)
    c.polygon(oval(4.89, 1.96, 0.09, 0.075), fill=tint("dna", 0.45), color="dna", width=0.7)
    disc(c, 4.66, 1.80, 0.125)
    line(c, (4.04, 2.84), (4.40, 2.72), (4.60, 2.26), arrow="->", width=1.2)
    number(c, 4.62, 2.88, 3)
    say(c, 4.77, 2.88, "spleen", pos="right")
    # what goes back and what leaves
    line(c, (4.42, 1.62), (3.60, 1.02), (2.60, 0.86), (1.50, 1.02), (0.96, 1.36), arrow="->", width=2.0, color="rna")
    for x, y in ((3.40, 0.965), (2.75, 0.865), (2.10, 0.885)):
        c.circle((x, y), 0.055, fill="rna", color="ink", width=0.6)
    number(c, 1.92, 1.20, 4)
    say(c, 2.07, 1.20, "iron goes back", pos="right")
    line(c, (4.80, 1.56), (4.86, 1.10), (4.82, 0.80), arrow="->", width=1.2)
    c.spline([(4.82, 0.74), (4.92, 0.56), (4.88, 0.44), (4.76, 0.44), (4.72, 0.56)], closed=True, fill=tint("rna", 0.55), color="rna", width=0.8)
    say(c, 4.62, 0.54, "bilirubin leaves", pos="left")
    say(c, 0.10, 0.90, "a young cell pushes", pos="right")
    say(c, 0.10, 0.73, "out its nucleus", pos="right")
    c.path([(0.66, 1.01), (0.72, 1.52)], color="ink", width=0.6)
    say(c, 3.42, 1.86, "an eating cell", pos="center")
    say(c, 3.42, 1.69, "digests the old one", pos="center")
    c.path([(4.06, 1.86), (4.46, 1.88)], color="ink", width=0.6)
