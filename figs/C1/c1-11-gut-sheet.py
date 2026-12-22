"""C1, Chapter 11, fig:gut-sheet. A row of tall gut cells on a thin mat, with the way across through a cell open and
the way between cells shut near the top. A drawing of our own, not to scale."""

import numpy as np

from _c1_11 import MATRIX, MEMBRANE, REACH

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

CODE = "C1"


@figure("c1-11-gut-sheet", size=(4.45, 2.9), aspect="equal",
        alt="A single row of tall cells standing on a thin line. Above them a space marked food, with small dots for "
            "bacteria. Below the line, loose tissue with a blood vessel. One arrow crosses straight through a cell "
            "from top to bottom and is ticked. A second arrow tries to pass between two cells and is stopped by a bar "
            "near the top. A third arrow runs from the tissue up to the base of a cell.")
def gut_sheet(c):
    top, base = 22.0, 8.0
    x0, x1 = 2.0, 28.0
    n = 4
    w = (x1 - x0) / n
    # the thin mat the cells stand on
    c.segment((x0 - 0.5, base), (x1 + 0.5, base), color=MATRIX, width=2.2)
    c.text((x1 + 0.7, base), r"\text{mat}", pos="right", color=MATRIX)
    # the row of tall cells
    for i in range(n):
        cx0 = x0 + i * w
        c.rounded_rect(cx0 + 0.25, base + 0.3, cx0 + w - 0.25, top, 0.7,
                       fill=tint(MEMBRANE, 0.85), color=MEMBRANE, width=1.0)
    # a seal bar near the top of each join between cells
    for i in range(1, n):
        jx = x0 + i * w
        c.segment((jx - 0.5, top - 1.4), (jx + 0.5, top - 1.4), color=REACH, width=3.0)
    # the food space above, with bacteria
    c.text((x0 + 2.0, top + 5.2), r"\text{food}", pos="right", color="mutedtext")
    rng = np.random.default_rng(7)
    for _ in range(9):
        p = (rng.uniform(x0, x1), rng.uniform(top + 1.4, top + 5.5))
        c.circle(p, 0.5, fill=tint("energy", 0.5), color="energy", width=0.6)
    # the tissue and a blood vessel below
    c.circle((x1 - 4.0, base - 4.2), 2.0, fill=tint("energy", 0.6), color="energy", width=0.9)
    c.circle((x1 - 4.0, base - 4.2), 1.1, fill="white", color="energy", width=0.6)
    c.text((x1 - 4.0, base - 7.0), r"\text{blood vessel}", pos="below", color="mutedtext")
    # the good way across: straight through a cell, ticked, in the accent
    gx = x0 + 0.5 * w
    c.arrow((gx, top + 3.0), (gx, base - 2.5), color="accent", width=1.6)
    my = (top + base) / 2
    c.polyline([(gx + 1.0, my), (gx + 1.8, my - 0.9), (gx + 3.4, my + 1.3)], color="accent", width=1.8)  # a tick
    c.text((gx - 0.6, my), r"\text{through}", pos="left", color="accent")
    # the shut way: between two cells, stopped by the bar near the top
    bx = x0 + 2 * w
    c.arrow((bx, top + 3.0), (bx, top - 1.0), color="ink", width=1.3)
    c.segment((bx - 1.3, top - 1.4), (bx + 1.3, top - 1.4), color=REACH, width=3.2)
    c.text((bx + 1.6, top + 1.0), r"\text{stopped}", pos="right", color="ink")
    # the third way: from the tissue up to the base of a cell
    tx = x0 + 3.5 * w
    c.arrow((tx, base - 4.5), (tx, base + 0.5), color="ink", width=1.3)
    not_to_scale(c, (x1 / 2, base - 8.5), pos="below")
