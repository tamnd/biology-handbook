"""Helpers shared by the figures of G1, Chapter 6, "Genes that act together"."""

import math

from _g1_01 import tag, w  # noqa: F401
from _g1_05 import petal_flower  # noqa: F401
from bhb.figlib import tint  # noqa: F401

CODE = "G1"

# pigment colours, as hex; dark fills take white text
PURPLE = "#7C3A8D"
WHITE = "white"
BLACK = "ink"
BROWN = "#7A4A24"
YELLOW = "#E3B23C"
GREEN = "#4E7D2C"
PALE = "#EAE6DF"
DARKFILLS = {PURPLE, BLACK, BROWN, GREEN}


def combine(a, b):
    """Join two sex cells such as C P and c p into a four-letter genotype, capital allele first at each place."""
    def pair(x, y):
        return "".join(sorted([x, y], key=lambda ch: (ch.lower(), ch.islower())))
    return pair(a[0], b[0]) + pair(a[1], b[1])


def square(c, x0, ytop, cell, top, side, contents, fills=None, colour="ink", labels=True):
    """A Punnett square with its top-left corner at (x0, ytop) and a fill colour for each cell. `fills` is a dict
    from (row, col) to a colour; a cell with no entry is left white. Rows grow downward, columns rightward."""
    fills = fills or {}
    ncol, nrow = len(top), len(side)
    for i in range(nrow):
        for j in range(ncol):
            f = fills.get((i, j))
            if f is not None and f != WHITE:
                cx0, cy1 = x0 + j * cell, ytop - i * cell
                c.polygon([(cx0, cy1), (cx0 + cell, cy1), (cx0 + cell, cy1 - cell), (cx0, cy1 - cell)],
                          fill=f, color="light", width=0.6)
    for j in range(ncol + 1):
        c.segment((x0 + j * cell, ytop), (x0 + j * cell, ytop - nrow * cell), color=colour, width=0.9)
    for i in range(nrow + 1):
        c.segment((x0, ytop - i * cell), (x0 + ncol * cell, ytop - i * cell), color=colour, width=0.9)
    for i in range(nrow):
        for j in range(ncol):
            f = fills.get((i, j))
            tcol = "white" if f in DARKFILLS else "ink"
            c.text((x0 + (j + 0.5) * cell, ytop - (i + 0.5) * cell), contents[i][j], pos="center",
                   size="footnotesize", color=tcol)
    if labels:
        for j in range(ncol):
            c.text((x0 + (j + 0.5) * cell, ytop + 0.22 * cell), top[j], pos="above", size="footnotesize",
                   color="mutedtext")
        for i in range(nrow):
            c.text((x0 - 0.22 * cell, ytop - (i + 0.5) * cell), side[i], pos="left", size="footnotesize",
                   color="mutedtext")


def blob(c, x, y, r=0.26, fill=WHITE, label=None, dy=0.0):
    """A small round molecule, optionally with a label below it."""
    c.circle((x, y), r, color="ink", width=1.1, fill=fill)
    if label:
        for k, line in enumerate(label):
            c.text((x, y - r - 0.16 - 0.3 * k + dy), line, pos="below", size="footnotesize")


def step(c, x0, x1, y, over=None, under=None):
    """An arrow for one step of a pathway, from x0 to x1 at height y, with a label above and a note below."""
    c.arrow((x0, y), (x1, y), color="muted", width=1.0)
    xm = (x0 + x1) / 2
    if over:
        for k, line in enumerate(reversed(over)):
            c.text((xm, y + 0.16 + 0.3 * k), line, pos="above", size="footnotesize")
    if under:
        for k, line in enumerate(under):
            c.text((xm, y - 0.16 - 0.3 * k), line, pos="below", size="footnotesize", color="mutedtext")
