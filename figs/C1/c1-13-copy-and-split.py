"""C1, Chapter 13, fig:copy-and-split. The rule of division: copy the set first, then split it. The right path on top,
a wrong path below with no copy, which leaves each new cell short. A drawing of our own, schematic, not to scale. The
four chromosomes are told apart by length and by a shade of the DNA blue, never by colour alone."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_13 import CELL, chromatid, pair


CODE = "C1"

# Four chromosomes of a stand-in set: (half length, shade of the DNA blue). Length and shade tell them apart.
SET = ((0.58, 0.0), (0.44, 0.28), (0.33, 0.5), (0.24, 0.72))
OFF = (-0.54, -0.18, 0.18, 0.54)   # the across positions inside a cell


def cell(c, cen, r):
    c.circle(cen, r, color="ink", width=1.3, fill=tint(CYTO, 0.82))


@figure("c1-13-copy-and-split", size=(4.54, 2.35),
        alt="Two paths of cell division. The top path is right: one cell holds four chromosomes of different lengths "
            "and shades as single rods; an arrow marked copy leads to the same cell with each chromosome now a joined "
            "X of two chromatids; an arrow marked split leads to two cells, each with the full set of four single "
            "rods. The bottom path is wrong: a cell with four single rods splits with no copy first, giving two cells "
            "that each hold only two rods, marked with a red cross.")
def copy_and_split(c):
    inches(c, 4.54, 2.35)
    longs = (0.44, 0.35, 0.27, 0.19)
    colors = ("dna", "rna", "protein", "plastid")

    def cell(x, y, r, show, double=False):
        c.circle((x, y), r, color="ink", width=1.3, fill=CELL)
        for k in show:
            u = x + (k - 1.5) * r * 0.42
            if double:
                pair(c, (u, y), longs[k], 0, colors[k], 0.045, open=0.018)
            else:
                chromatid(c, [(u, y - longs[k] / 2), (u, y), (u, y + longs[k] / 2)], 0.055, colors[k])
    up, low, r = 1.68, 0.46, 0.41
    cell(0.45, up, r, range(4))
    c.arrow((0.92, up), (1.47, up), color="ink", width=1.2)
    c.text((1.19, up), "copy", pos="above", gap=4)
    cell(1.95, up, r, range(4), double=True)
    c.arrow((2.42, up), (2.97, up), color="ink", width=1.2)
    c.text((2.69, up), "split", pos="above", gap=4)
    for x in (3.36, 4.05):
        cell(x, up, 0.33, range(4))
    cell(0.45, low, r, range(4))
    c.arrow((0.92, low), (2.97, low), color="muted", width=1.2)
    c.text((0.92, low), "split, no copy", pos="above right", gap=4)
    for s in (-1, 1):
        c.segment((2.62 - 0.13, low + 0.0 - 0.13 * s), (2.62 + 0.13, low + 0.13 * s), color="accent", width=2.4)
    for x, show in ((3.36, (0, 1)), (4.05, (2, 3))):
        cell(x, low, 0.33, show)
