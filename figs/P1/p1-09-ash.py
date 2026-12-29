"""P1, Chapter 9, fig:p1-09-ash (01-what-is-left-in-the-ash.md). The three heaps of 100 g of water spinach as squares with the right areas."""

import math

from _p1_09 import ARROW, GREEN, GREY, STEM, WATER, blade, line, ray, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.05
MINERALS = (312 + 113 + 77 + 71 + 39 + 1.67) / 1000
ORGANIC = 3.14 + 2.6 + 0.2
PARTS = [100 - ORGANIC - MINERALS, ORGANIC, MINERALS]
BIG = 2.12


@figure("p1-09-ash", size=(W, H), aspect="equal",
        alt="Three squares side by side whose areas show mass, all from 100 grams of fresh water spinach. Water is the largest, about 93 grams. Carbohydrate, protein and "
            "fat are about 6 grams, and the minerals of the table about 0.6 grams. Above the two small squares lies a shoot of water spinach with arrow-shaped leaves.")
def ash(c):
    c.view(0, W, 0, H)
    y = 0.80
    side = [BIG * math.sqrt(p / PARTS[0]) for p in PARTS]
    mid = [0.06 + BIG / 2, 3.12, 4.62]
    fills = [WATER, tint("wall", 0.45), GREY]
    edges = ["water", "wall", "ink"]
    for x, s, f, e in zip(mid, side, fills, edges, strict=True):
        c.polygon([(x - s / 2, y), (x + s / 2, y), (x + s / 2, y + s), (x - s / 2, y + s)], fill=f, color=e, width=1.0)
    words = [("water, 93 g", "from the soil", ""), ("sugars, protein, fat:", "6 g, mostly from", "air and water"), ("minerals, 0.6 g,", "from the soil", "")]
    for x, rows in zip(mid, words, strict=True):
        for k, t in enumerate(rows):
            if t:
                say(c, x, 0.62 - 0.19 * k, t)
    # the shoot: a hollow stem with a leaf at each node, on alternate sides
    p = sh.spline([(2.50, 1.78), (3.10, 1.96), (3.80, 2.02), (4.50, 2.22), (4.95, 2.52)], 20)
    c.polygon(sh.tube(p, 0.085, taper=0.5), fill=STEM, color="plastid", width=0.7)
    n = len(p) - 1
    for u, m, s in ((0.14, 1, 0.52), (0.33, -1, 0.50), (0.53, 1, 0.50), (0.74, -1, 0.42), (0.90, 1, 0.34)):
        q = p[int(u * n)]
        a = ray(q, 12 + 58 * m, 0.24)
        line(c, q, a, color="plastid", width=1.1)
        c.path([(q[0] - 0.02, q[1] - 0.05), (q[0] + 0.02, q[1] + 0.05)], color="plastid", width=0.8)
        blade(c, a, 12 + 38 * m, s, ARROW, wide=0.85, fill=GREEN)
    c.circle((2.50, 1.78), 0.032, fill="white", color="plastid", width=0.7)
