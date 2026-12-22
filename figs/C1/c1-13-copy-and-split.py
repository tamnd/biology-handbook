"""C1, Chapter 13, fig:copy-and-split. The rule of division: copy the set first, then split it. The right path on top,
a wrong path below with no copy, which leaves each new cell short. A drawing of our own, schematic, not to scale. The
four chromosomes are told apart by length and by a shade of the DNA blue, never by colour alone."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_13 import CHROMO, CYTO

CODE = "C1"

# Four chromosomes of a stand-in set: (half length, shade of the DNA blue). Length and shade tell them apart.
SET = ((0.58, 0.0), (0.44, 0.28), (0.33, 0.5), (0.24, 0.72))
OFF = (-0.54, -0.18, 0.18, 0.54)   # the across positions inside a cell


def cell(c, cen, r):
    c.circle(cen, r, color="ink", width=1.3, fill=tint(CYTO, 0.82))


def put(c, cen, which, as_x):
    """Draw the chromosomes of `which` (indices into SET) in the cell at cen: as single rods, or as joined X pairs."""
    x0, y0 = cen
    n = len(which)
    span = OFF[:n] if n <= 4 else np.linspace(-0.54, 0.54, n)
    for i, idx in enumerate(which):
        h, k = SET[idx]
        col = tint(CHROMO, k)
        x = x0 + span[i]
        if as_x:
            c.segment((x - 0.1, y0 + h), (x + 0.1, y0 - h), color=col, width=2.6)
            c.segment((x - 0.1, y0 - h), (x + 0.1, y0 + h), color=col, width=2.6)
        else:
            c.segment((x, y0 - h), (x, y0 + h), color=col, width=2.6)


@figure("c1-13-copy-and-split", size=(4.5, 2.9),
        alt="Two paths of cell division. The top path is right: one cell holds four chromosomes of different lengths "
            "and shades as single rods; an arrow marked copy leads to the same cell with each chromosome now a joined "
            "X of two chromatids; an arrow marked split leads to two cells, each with the full set of four single "
            "rods. The bottom path is wrong: a cell with four single rods splits with no copy first, giving two cells "
            "that each hold only two rods, marked with a red cross.")
def copy_and_split(c):
    all4 = (0, 1, 2, 3)

    # the right path, on top
    cell(c, (1.5, 6.1), 0.95)
    put(c, (1.5, 6.1), all4, as_x=False)
    c.arrow((2.6, 6.1), (3.7, 6.1), color="ink", width=1.0)
    c.text((3.15, 6.25), "copy", pos="above", color="ink", math=False, size="footnotesize")
    cell(c, (4.9, 6.1), 0.95)
    put(c, (4.9, 6.1), all4, as_x=True)
    c.arrow((6.0, 6.1), (7.1, 6.1), color="ink", width=1.0)
    c.text((6.55, 6.25), "split", pos="above", color="ink", math=False, size="footnotesize")
    for cx in (8.6, 11.1):
        cell(c, (cx, 6.1), 0.8)
        put(c, (cx, 6.1), all4, as_x=False)

    # the wrong path, below: split with no copy
    cell(c, (1.5, 1.9), 0.95)
    put(c, (1.5, 1.9), all4, as_x=False)
    c.arrow((2.6, 1.9), (7.1, 1.9), color="muted", width=1.0)
    c.text((4.85, 2.05), "split, no copy", pos="above", color="muted", math=False, size="footnotesize")
    for cx, pair in ((8.6, (0, 1)), (11.1, (2, 3))):
        cell(c, (cx, 1.9), 0.8)
        put(c, (cx, 1.9), pair, as_x=False)
    # the red cross over the short result
    c.segment((7.6, 0.7), (12.1, 3.1), color="accent", width=1.6)
    c.segment((7.6, 3.1), (12.1, 0.7), color="accent", width=1.6)
