"""F12, Chapter 4, fig:f12-04-beads (03-beads-on-a-string.md). Three strings of beads: starch and protein are cut, fibre is not."""

import numpy as np
from _f12_04 import CLAY, GREEN, STARCH, beads, head, oval, put, say, scissors, tint, w

from bhb.figlib import figure

W, H = w(1), 2.95
KINDS = [tint(CLAY, 0.15), tint(CLAY, 0.65), tint("#7A5AA0", 0.45), tint("#2493B8", 0.45), tint("#6E8798", 0.35)]


def odd(c, x, y, k, r=0.09):
    """One bead of protein: five forms for the twenty kinds."""
    q = put(x, y, r)
    form = [oval(0, 0, 1.0), [(-0.9, -0.9), (0.9, -0.9), (0.9, 0.9), (-0.9, 0.9)], [(-1.1, -0.85), (1.1, -0.85), (0, 1.15)], [(0, 1.25), (1.0, 0), (0, -1.25), (-1.0, 0)],
            [(np.cos(a), np.sin(a)) for a in np.radians(np.arange(0, 360, 60))]][k]
    c.polygon(q(form), fill=KINDS[k], color="ink", width=0.8)


@figure("f12-04-beads", size=(W, H), aspect="equal",
        alt="Three rows. Starch: a string of equal round beads, scissors, and single beads. Protein: a string of beads of different forms, scissors, and single beads of these forms. Fibre: the round beads of starch with crossed links, and shut scissors.")
def draw(c):
    c.view(0, W, 0, H)
    x0, step, sx = 0.98, 0.265, 3.36
    # starch
    y = 2.44
    head(c, 0.06, y, "starch", pos="right")
    beads(c, [(x0 + step * i, y + 0.05 * np.sin(1.1 * i)) for i in range(8)], 0.09, STARCH)
    scissors(c, sx, y, 0.62, 180, 24)
    for dx, dy in ((0.62, 0.14), (0.95, -0.12), (1.22, 0.16), (1.50, -0.08), (0.78, -0.26), (1.70, 0.18)):
        c.circle((sx + dx - 0.02, y + dy), 0.09, fill=STARCH, color="ink", width=0.8)
    # protein
    y = 1.50
    head(c, 0.06, y, "protein", pos="right")
    kinds = [0, 2, 1, 4, 3, 1, 0, 2]
    pts = [(x0 + step * i, y + 0.05 * np.sin(1.1 * i + 1)) for i in range(8)]
    c.path(pts, color="ink", width=1.1)
    for p, k in zip(pts, kinds):
        odd(c, *p, k)
    scissors(c, sx, y, 0.62, 180, 24)
    for (dx, dy), k in zip(((0.62, 0.14), (0.95, -0.12), (1.22, 0.16), (1.50, -0.08), (0.78, -0.26), (1.70, 0.18)), (2, 0, 1, 4, 3, 2)):
        odd(c, sx + dx - 0.02, y + dy, k)
    # fibre
    y = 0.50
    head(c, 0.06, y, "fibre", pos="right")
    pts = [(x0 + step * i, y) for i in range(8)]
    for a, b in zip(pts, pts[1:]):
        for m in (1, -1):
            c.path([(a[0] + 0.04, a[1] + 0.055 * m), (b[0] - 0.04, b[1] - 0.055 * m)], color=tint(GREEN, 0.0), width=1.8)
    for p in pts:
        c.circle(p, 0.075, fill=STARCH, color="ink", width=0.8)
    scissors(c, sx + 0.10, y, 0.62, 180, 4)
    say(c, sx + 0.52, y, "does not fit", pos="right", gap=0)
    for yy in (1.96, 1.00):
        c.path([(0.06, yy), (W - 0.06, yy)], color=tint("#6E8798", 0.55), width=0.6)
