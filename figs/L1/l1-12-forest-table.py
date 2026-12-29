"""L1, Chapter 12, fig:l1-12-forest-table. The made-up table of chances from two starts. The lines are computed here."""

import numpy as np

from _l1_12 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

T = np.array([[0.3, 0.5, 0.2], [0.2, 0.3, 0.5], [0.1, 0.1, 0.8]])
KINDS = (("birch", "series1", "solid", "circle"), ("oak", "series2", "dashed", "square"), ("beech", "series3", "dotted", "tri"))


def mark(c, x, y, shape, colour):
    a, b = 0.13, 1.9
    if shape == "circle":
        c.point((x, y), color=colour, r=2.0)
    elif shape == "square":
        c.polygon([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], fill=colour, color=None)
    else:
        c.polygon([(x - 1.2 * a, y - b), (x + 1.2 * a, y - b), (x, y + 1.3 * b)], fill=colour, color=None)


@figure("l1-12-forest-table", size=(w(1), 2.75), panels=2, cols=2, aspect="auto",
        alt="Two graphs side by side, each with the number of places out of 100 against the generation from 0 to 8, with one line each for birch, oak and beech. Panel a, start with all"
            " birch: birch falls from 100 to 30, 21 and then to about 15, oak rises to 50 and falls to about 20, beech rises from 0 to 65. Panel b, start with all beech: beech falls from"
            " 100 to 80, 71 and then to about 65, birch rises from 0 to 10 and to about 15, oak rises from 0 to 10 and to about 20. From the fifth generation on the two graphs look almost"
            " the same.")
def forest_table(a, b):
    for c, start, name in ((a, (100, 0, 0), "start with all birch"), (b, (0, 0, 100), "start with all beech")):
        c.view(-0.9, 10.4, -20, 118)
        c.caption = name
        frame(c, (0, 8), (0, 100), xname="generation", yname="places of 100", xticks=(0, 2, 4, 6, 8), yticks=(0, 50, 100), over=(0.03, 0.04))
        p = np.array(start, float)
        way = [p]
        for _ in range(8):
            p = p @ T
            way.append(p)
        way = np.array(way)
        for k, (kind, colour, dash, shape) in enumerate(KINDS):
            c.path([(x, way[x, k]) for x in range(9)], color=colour, width=1.3, dash=dash)
            for x in range(9):
                mark(c, x, way[x, k], shape, colour)
            c.text((8.35, way[8, k] + (-3.0, 3.5, 0)[k]), "\\strut " + kind, pos="right", color=colour)
