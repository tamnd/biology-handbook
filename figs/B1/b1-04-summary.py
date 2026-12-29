"""B1, Chapter 4, fig:b1-04-summary (summary.md). Thin food, a thin living layer, and neighbours that share."""

import numpy as np

from _b1_04 import CODE, GREEN, GREY, LAYER, PALE, SAP, SHADE, ball, heterocyst, lead, oval, rod, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.3
A, B = 0.84, 1.9


@figure("b1-04-summary", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels. Food: a small ball marked 1 and a ball of twice the radius marked one quarter, with arrows of food. The two ends: a tiny cell with "
            "the word all living, and a cut through a wide thread with a thin living layer around a vacuole. Together: a chain with one heterocyst and arrows "
            "between the cells, over a block with three layers.")
def summary(a, b, d):
    for c in (a, b, d):
        c.view(-A, A, 0, B)
    for y, r, words in ((1.52, 0.15, "1"), (0.60, 0.30, r"$\tfrac{1}{4}$")):
        for t in np.radians((20, 160, 200, 340) if r < 0.2 else (20, 160, 200, 340)):
            u = np.array([np.cos(t), np.sin(t)])
            a.arrow(np.array([0, y]) + u * (r + 0.27), np.array([0, y]) + u * (r + 0.04), color="accent", width=1.4)
        ball(a, 0, y, r)
        say(a, 0, y, words)
    a.caption = "food for each volume"
    b.polygon(rod([(-0.09, 1.70), (0, 1.73), (0.09, 1.70)], 0.05), fill=LAYER, color="ink", width=0.7)
    say(b, 0, 1.62, "all living", pos="below", gap=0.5)
    b.circle((0, 0.66), 0.56, fill=LAYER, color="ink", width=1.2)
    b.circle((0, 0.66), 0.56 * (1 - 3.3 / 25), fill=SAP, color="ink", width=0.8)
    say(b, 0, 0.66, "vacuole")
    b.caption = "the two ends"
    for k in range(7):
        u = -0.72 + 0.225 * k + (0.03 if k > 3 else (0 if k < 3 else 0.015)) + (0.02 if k > 3 else 0)
        if k == 3:
            heterocyst(d, u, 1.42, 0.135, 0.145)
        else:
            d.circle((u, 1.42), 0.108, fill=GREEN, color="ink", width=0.8)
    for s in (1, -1):
        d.arrow((-0.03 + s * 0.50, 1.66), (-0.03 + s * 0.10, 1.66), color="accent", width=1.3)
        d.arrow((-0.03 + s * 0.10, 1.18), (-0.03 + s * 0.50, 1.18), color="ink", width=1.3)
    say(d, -0.03, 1.70, "sugar", pos="above", gap=0.5)
    say(d, -0.03, 1.13, "nitrogen", pos="below", gap=0.5)
    for k, f in enumerate((GREEN, PALE, GREY)):
        y0, y1 = 0.78 - 0.24 * k, 0.54 - 0.24 * k
        d.polygon([(-0.72, y0), (0.72, y0), (0.72, y1), (-0.72, y1)], fill=f, color="ink", width=0.8)
    d.caption = "together"
