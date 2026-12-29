"""B1, Chapter 7, fig:b1-07-sequence-count (section 6). Four kinds with equal numbers of cells, and the unequal shares of their reads."""

from _b1_07 import cell, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95
COPIES = (1, 2, 4, 7)
FILLS = (tint("accent", 0.90), tint("accent", 0.68), tint("accent", 0.42), "accent")
LOW, HIGH = 0.14, 2.50


def bar(c, x0, x1, shares):
    """A stacked bar, the first kind at the top. It gives the heights of the borders."""
    y, edges = HIGH, [HIGH]
    for share, fill in zip(shares, FILLS, strict=True):
        z = y - (HIGH - LOW) * share
        c.polygon([(x0, z), (x1, z), (x1, y), (x0, y)], fill=fill, color="ink", width=0.8)
        say(c, (x0 + x1) / 2, (y + z) / 2, rf"{round(100 * share)}\,\%", color="white" if fill == "accent" else "ink")
        y = z
        edges.append(y)
    return edges


@figure("b1-07-sequence-count", size=(W, H), aspect="equal",
        alt="A drawing in three columns. Left column, the cells: four rods in four shades, marked kind 1 to kind 4, with 1, 2, 4 and 7 small bars inside for "
            "the gene copies. Middle column, a stacked bar for the cells: four equal parts of 25 percent. Right column, a stacked bar for the reads: 7, 14, "
            "29 and 50 percent. Lines join the borders of the parts in the two bars.")
def sequence_count(c):
    c.view(0, W, 0, H)
    head(c, 1.20, H - 0.14, "one cell of each kind")
    head(c, 3.15, H - 0.14, "cells")
    head(c, 4.72, H - 0.14, "reads")
    left = bar(c, 2.75, 3.55, [0.25] * 4)
    right = bar(c, 4.32, 5.12, [n / sum(COPIES) for n in COPIES])
    for a, b in zip(left, right, strict=True):
        c.segment((3.55, a), (4.32, b), color="muted", width=0.9)
    for k, (n, fill) in enumerate(zip(COPIES, FILLS, strict=True)):
        y = (left[k] + left[k + 1]) / 2
        say(c, 0.02, y, f"kind {k + 1}", pos="right")
        cell(c, 1.48, y, 1.76, 0.38, 0, fill=fill, width=1.0)
        for m in range(n):
            x = 1.48 + (m - (n - 1) / 2) * 0.20
            c.segment((x, y - 0.09), (x, y + 0.09), color="white" if fill == "accent" else "ink", width=2.6)
