"""P1, Chapter 7, fig:p1-07-bean-cut (section 1). A cut through the leaf of a bean, with one row of tall cells above and loose round cells below.

The arrangement follows the leaf section of common bean in Figure 5A of Egesa et al. 2024 [@egesa2024], looked at for this drawing."""

import numpy as np

from _p1_07 import SKIN, WALL, gate_cut, lead, round_cell, say, tall_cell, turned, vein, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
R = 3.86


@figure("p1-07-bean-cut", size=(W, H), aspect="equal",
        alt="A cut through a bean leaf, drawn large. On top a row of flat clear skin cells with one pore. Below it one row of tall "
            "narrow green cells like posts. Under them three loose layers of round green cells with wide white air spaces. At the "
            "right a vein with a ring of clear cells. At the bottom another row of skin cells with three pores, each with an empty "
            "space above it.")
def cut(c):
    c.view(0, W, 0, H)
    top, bot = 2.86, 0.38
    # The skins. A pore replaces a part of the row.
    for y0, y1, pores in ((top - 0.17, top, (1.30,)), (bot, bot + 0.16, (0.72, 1.82, 3.52))):
        x = 0.04
        k = 0
        while x < R - 0.05:
            d = (0.31, 0.26, 0.35, 0.29)[k % 4]
            e = min(R, x + d)
            hit = [q for q in pores if x - 0.05 < q - 0.145 < e + 0.0]
            if hit:
                e = hit[0] - 0.145
            if e - x > 0.06:
                p = turned(sh.blob((e - x) / 2 - 0.004, (y1 - y0) / 2, 0, n=40, power=4.0), ((x + e) / 2, (y0 + y1) / 2), 0)
                c.polygon(p, fill=SKIN, color=WALL, width=0.9)
            x = e
            if hit:
                gate_cut(c, hit[0], (y0 + y1) / 2 + (0.02 if y0 > 1 else -0.02), 1.0, up=y0 > 1)
                x = hit[0] + 0.145
            k += 1
        edge = y1 + 0.028 if y0 > 1 else y0 - 0.022
        cuts = [0.04] + [v for q in pores for v in (q - 0.13, q + 0.13)] + [R]
        for a, b in zip(cuts[::2], cuts[1::2]):
            c.path([(a, edge), (b, edge)], color=WALL, width=2.4 if y0 > 1 else 1.6)
    # The tall cells: one row, broken by the vein and by a small space under the upper pore.
    x, k = 0.06, 0
    while x < R - 0.15:
        d = 0.178
        if not (1.20 < x + d / 2 < 1.40):
            tall_cell(c, x, x + d - 0.012, top - 0.98 - 0.03 * (k % 3 == 1) + (0.10 if 2.42 < x + d / 2 < 3.10 else 0), top - 0.19)
        x += d
        k += 1
    # The round cells in loose layers.
    vein(c, 2.76, 1.36, 1.25)
    cells = [(0.24, 1.66, 0.17, 0.14), (0.62, 1.62, 0.15, 0.16), (1.02, 1.68, 0.18, 0.13), (1.48, 1.64, 0.15, 0.17), (1.90, 1.66, 0.19, 0.13), (3.46, 1.66, 0.17, 0.14), (3.72, 1.38, 0.12, 0.17),
             (0.17, 1.24, 0.12, 0.17), (0.50, 1.18, 0.15, 0.17), (0.98, 1.24, 0.19, 0.14), (1.40, 1.17, 0.14, 0.17), (1.96, 1.22, 0.17, 0.16), (2.24, 1.52, 0.13, 0.15), (3.36, 1.24, 0.14, 0.17),
             (0.22, 0.76, 0.17, 0.15), (1.16, 0.78, 0.17, 0.16), (1.46, 0.72, 0.13, 0.13), (2.24, 0.80, 0.19, 0.15), (2.62, 0.72, 0.16, 0.14), (3.02, 0.76, 0.18, 0.15), (3.20, 1.60, 0.10, 0.09)]
    for i, (x, y, a, b) in enumerate(cells):
        round_cell(c, x, y, a, b, n=7 if a > 0.11 else 4, seed=i + 3)
    # Words at the right.
    X = 4.06
    for y, t, p in ((2.93, "waxy layer", (3.80, 2.90)), (2.70, "upper skin", (3.80, 2.77)), (2.30, "tall cells", (3.80, 2.30)), (1.86, "round cells", (3.76, 1.52)), (1.36, "vein", (3.17, 1.36)),
                    (0.98, "air space", (3.40, 0.88)), (0.46, "lower skin", (3.80, 0.46)), (0.12, "pore", (3.52, 0.28))):
        say(c, X, y, t, pos="right")
        lead(c, (X + 0.03, y), (X - 0.08, y), p)
    say(c, 0.72, 0.12, "pore")
    say(c, 1.82, 0.12, "pore")
