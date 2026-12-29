"""P1, Chapter 7, fig:p1-07-two-gases (section 4). Two gases go through one pore in opposite directions, each from the crowded to the empty side.

The numbers of the worked example: 400 parts in a million outside and 300 assumed inside; 1.3 kilopascals between wet and dry air [@ouyang2017]."""

import numpy as np

from _p1_07 import LEAF, SKIN, WALL, head, oval, round_cell, say, turned, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.0


@figure("p1-07-two-gases", size=(W, H), aspect="equal",
        alt="A pore cut across, with a wet green cell and an air space above it and the outer air below. Dashed arrows of carbon "
            "dioxide go up through the pore, from 400 parts in a million outside to 300 inside. More and thinner arrows of water "
            "vapour go down through it, from wet air inside to dry air outside.")
def gases(c):
    c.view(0, W, 0.30, 0.30 + H)
    c.polygon([(0.04, 1.40), (W - 0.04, 1.40), (W - 0.04, 0.26 + H), (0.04, 0.26 + H)], fill=tint("water", 0.90), color=None)
    # Green cells at the top, with a wet film.
    for x, y, a, b in ((0.62, 2.98, 0.52, 0.30), (1.72, 3.04, 0.50, 0.26), (2.94, 3.05, 0.60, 0.25), (4.14, 3.00, 0.50, 0.28), (5.0, 2.70, 0.27, 0.46), (0.26, 2.34, 0.20, 0.32)):
        c.polygon(oval(x, y, a + 0.035, b + 0.035), fill=tint("water", 0.45), color=None)
        round_cell(c, x, y, a, b, n=9 if a > 0.3 else 6, seed=int(x * 10), rough=0, size=0.062)
    # The skin with the pore.
    for x0, x1 in ((0.04, 0.85), (0.87, 1.68), (3.60, 4.42), (4.44, W - 0.04)):
        p = turned(sh.blob((x1 - x0) / 2, 0.19, 0, n=44, power=5.0), ((x0 + x1) / 2, 1.22), 0)
        c.polygon(p, fill=SKIN, color=WALL, width=1.2)
        c.segment((x0, 0.985), (x1, 0.985), color=WALL, width=3)
    for m in (-1, 1):
        q = 2.64 + m * 0.68
        c.polygon(oval(q, 1.22, 0.275, 0.25), fill=LEAF, color="ink", width=1.4)
        c.path([(2.64 + m * 0.58, 1.00), (2.64 + m * 0.44, 0.88)], color="ink", width=1.8)
    # Carbon dioxide goes up, water goes down.
    for x in (2.56, 2.72):
        c.arrow((x, 0.52), (x, 2.42), color="ink", width=1.3, dash="dashed")
    for u, v in ((0.20, 0.52), (0.31, 0.98)):
        for m in (-1, 1):
            p = sh.spline([(2.64 + m * v, 2.42), (2.64 + m * (u + 0.13 * (v > 0.6)), 1.74), (2.64 + m * u, 1.22), (2.64 + m * (u + 0.02), 0.80)], 14)
            c.path(p, color="water", width=1.0)
            c.arrow(p[-1], p[-1] + (m * (0.02 if u < 0.25 else 0.07), -0.26), color="water", width=1.0)
    say(c, 1.02, 1.92, "wet air inside")
    say(c, 4.18, 1.92, "300 of a million")
    say(c, 1.02, 0.46, "dry air outside")
    say(c, 4.18, 0.46, "400 of a million")
    head(c, 1.02, 0.72, "water vapour")
    head(c, 4.18, 0.72, "carbon dioxide")
    head(c, 1.02, 2.16, "water vapour")
    head(c, 4.18, 2.16, "carbon dioxide")
