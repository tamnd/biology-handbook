"""P1, Chapter 14, fig:p1-14-chapter-map. The way through the chapter: three sections on the fight, three on the pair."""

import numpy as np

from _p1_14 import LEAF, OVATE, SOIL, STEM, blade, caterpillar, cells, chilli_cut, coil, enzyme, head, lumps_on, net, parent, pod, say, sh, taper, thread, w, wasp
from bhb.figlib import figure, tint

W, H = w(1), 3.40
B, T, G = 1.60, 1.18, 0.245
LOW, HIGH = 0.03, 1.93


def chilli(c, x, y):
    chilli_cut(c, x - 0.26, y, 0.34, width=0.9)
    pod(c, (x + 0.26, y + 0.36), -72, 0.72)


def mustard(c, x, y):
    for m, f in ((-1, None), (1, None)):
        c.rounded_rect(x + m * 0.34 - 0.31, y - 0.30, x + m * 0.34 + 0.31, y + 0.30, 0.06, fill=tint("wall", 0.82), color="wall", width=2.0)
    for u, v, d in ((-0.50, 0.13, 0), (-0.38, -0.12, 20), (-0.24, 0.10, -30)):
        parent(c, x + u, y + v, 0.040, d)
    for u, v, d in ((0.20, 0.10, 200), (0.46, 0.08, 40), (0.33, -0.14, 300)):
        enzyme(c, x + u, y + v, 0.072, d)


def call(c, x, y):
    q = blade(c, OVATE, (x - 0.66, y - 0.22), 6, 1.02, fill=LEAF, wide=0.8, bites=((0.42, 0.24, 0.09), (0.57, 0.19, 0.08)))
    caterpillar(c, q([(0.98, 0.02), (0.86, 0.09), (0.70, 0.14)]), 0.075, n=7)
    for u, v in ((-0.28, 0.16), (-0.16, 0.30), (-0.02, 0.18), (0.10, 0.33), (0.20, 0.19)):
        c.circle((x + u, y + v), 0.018, fill="accent", color=None)
    wasp(c, (x + 0.52, y + 0.28), 0.27, deg=-12, mirror=True)


def lumps(c, x, y):
    a = [(x - 0.66, y + 0.16), (x - 0.10, y + 0.04), (x + 0.66, y + 0.12)]
    for b in ([(x - 0.24, y + 0.06), (x - 0.34, y - 0.12), (x - 0.52, y - 0.34)], [(x + 0.26, y + 0.05), (x + 0.36, y - 0.10), (x + 0.58, y - 0.32)]):
        taper(c, b, 0.05, tip=0.4, color="ink", width=0.5)
        lumps_on(c, b, ((0.62, 1 if b[2][0] < x else -1, 0.075),), 0.04)
    taper(c, a, 0.085, tip=0.8, color="ink", width=0.5)
    lumps_on(c, a, ((0.12, 1, 0.085), (0.36, 1, 0.09), (0.52, -1, 0.095), (0.72, 1, 0.08)), 0.07)


def fungus(c, x, y):
    c.polygon([(x - 0.72, y + 0.20), (x + 0.72, y + 0.20), (x + 0.72, y + 0.40), (x - 0.72, y + 0.40)], fill=SOIL, color=None)
    cells(c, np.array([-0.72, -0.24, 0.24, 0.72]) + x, y - 0.38, y + 0.20)
    thread(c, [(x - 0.60, y + 0.32), (x - 0.10, y + 0.29), (x + 0.24, y + 0.27), (x + 0.24, y + 0.0), (x + 0.24, y - 0.20)], "map", width=1.3, wander=0.006)
    thread(c, [(x + 0.10, y + 0.28), (x + 0.40, y + 0.33), (x + 0.64, y + 0.29)], "map2", width=1.0, wander=0.008)
    room = [(x - 0.19, y - 0.33), (x + 0.21, y - 0.33), (x + 0.21, y + 0.15), (x - 0.19, y + 0.15)]
    net(c, x + 0.24, y - 0.09, 0.105, "map", deg=180, spread=33, width=1.3, inside=np.array(room, float))


def dodder(c, x, y):
    coil(c, x, y - 0.32, y + 0.32, 3, 0.20, 0.075, STEM, True)
    c.polygon([(x - 0.14, y - 0.40), (x + 0.14, y - 0.40), (x + 0.14, y + 0.40), (x - 0.14, y + 0.40)], fill=STEM, color="plastid", width=0.8)
    coil(c, x, y - 0.32, y + 0.32, 3, 0.20, 0.075, STEM, False)
    blade(c, OVATE, (x + 0.14, y + 0.24), 12, 0.46)
    blade(c, OVATE, (x - 0.14, y - 0.20), 172, 0.46)


@figure("p1-14-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in two rows. The fight: 1 a chilli burns, 2 bitter, sharp and hard, 3 a bitten leaf calls. The pair: 4 lumps on the root, 5 a fungus in "
            "the root, 6 from partner to thief. Each box holds a small picture. Arrows lead from box to box, and one arrow leads from the first row down to the second.")
def chapter_map(c):
    c.view(0, W, 0, H)
    todo = (("a chilli burns", chilli), ("bitter, sharp and hard", mustard), ("a bitten leaf calls", call), ("lumps on the root", lumps), ("a fungus in the root", fungus), ("from partner to thief", dodder))
    for k, (words, draw) in enumerate(todo):
        x0, y0 = (k % 3) * (B + G), HIGH if k < 3 else LOW
        x0 = max(x0, 0.01)
        c.rounded_rect(x0, y0, x0 + B - 0.01, y0 + T, 0.06, fill="white", color="muted", width=0.9)
        draw(c, x0 + B / 2 + 0.04, y0 + 0.71)
        say(c, x0 + B / 2, y0 + 0.14, words)
        head(c, x0 + 0.09, y0 + T - 0.11, str(k + 1))
        if k % 3 < 2:
            c.arrow((x0 + B + 0.02, y0 + T / 2), (x0 + B + G - 0.03, y0 + T / 2), color="ink", width=1.2)
    x = 2 * (B + G) + B / 2
    c.path([(x, HIGH - 0.03), (x, 1.64), (1.00, 1.64)], color="ink", width=1.2)
    c.arrow((1.00, 1.64), (1.00, LOW + T + 0.03), color="ink", width=1.2)
    head(c, 0.0, HIGH + T + 0.15, "The fight", pos="right")
    head(c, 0.0, LOW + T + 0.17, "The pair", pos="right")
