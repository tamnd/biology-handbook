"""B1, Chapter 15, fig:b1-15-burst-strip (section 2). A growing cell and a resting cell under penicillin."""

import numpy as np

from _b1_15 import FAINT, drug, head, rod, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4           # one panel for each step of mech:b1-15-burst
W, H = w(1), 2.95
XS = [0.66, 1.98, 3.30, 4.62]
UP, LOW = 1.98, 0.50
WIDE = 0.42


def wall(c, x, y, long, gaps=()):
    """The wall as short pieces round a rod; gaps are parts of the outline (from, to) that are missing."""
    out = sh.resample(rod(x, y, long, WIDE), n=400, closed=True)
    keep = np.ones(400, bool)
    for a, b in gaps:
        keep[int(a * 400):int(b * 400)] = False
    n = 26
    for k in range(n):
        i, j = int(400 * k / n), int(400 * (k + 0.66) / n)
        if keep[i:j + 1].all():
            c.path(out[i:j + 1], color="ink", width=2.6)


def drugs(c, x, y, long):
    for a, b in ((-0.30, 0.36), (0.02, 0.38), (0.32, 0.35), (-0.18, -0.36), (0.20, -0.37)):
        drug(c, x + a * long / 0.8, y + b, 0.055)


@figure("b1-15-burst-strip", size=(W, H), aspect="equal",
        alt="Two rows of drawings. Upper row, a growing cell in four steps: 1 a rod whose wall is drawn as a line of short pieces; 2 the same rod longer, with small penicillin "
            "marks round it and some pieces of the wall missing; 3 the rod with a round bulge of membrane coming out through a gap; 4 a torn cell with its contents flowing out. "
            "Lower row, a resting cell: a short rod with penicillin marks round it, unchanged at the first step and unchanged at the last.")
def burst(c):
    c.view(0, W, 0, H)
    head(c, 0.02, H - 0.12, "a cell that grows", pos="right")
    head(c, 0.02, 1.16, "a cell that rests", pos="right")
    # 1
    c.polygon(rod(XS[0], UP, 0.74, WIDE - 0.08), fill=FAINT, color="muted", width=0.8)
    wall(c, XS[0], UP, 0.80)
    # 2
    c.polygon(rod(XS[1], UP, 0.94, WIDE - 0.08), fill=FAINT, color="muted", width=0.8)
    wall(c, XS[1], UP, 1.00, gaps=((0.30, 0.34), (0.60, 0.66)))
    drugs(c, XS[1], UP, 0.94)
    # 3: a bulge through a gap in the upper side
    bulge = sh.union([rod(XS[2], UP, 0.94, WIDE - 0.08), sh.blob(0.19, 0.19, rough=0, n=60) + np.array([XS[2] + 0.02, UP + 0.30])], grain=0.01)
    c.polygon(bulge, fill=FAINT, color="ink", width=0.9)
    out = sh.resample(rod(XS[2], UP, 1.00, WIDE), n=400, closed=True)
    mid = [i for i in range(400) if out[i][1] > UP + 0.15 and abs(out[i][0] - XS[2] - 0.02) < 0.17]
    wall(c, XS[2], UP, 1.00, gaps=((min(mid) / 400 - 0.01, max(mid) / 400 + 0.01),))
    for a, b in ((-0.34, 0.36), (0.38, 0.34), (-0.18, -0.36), (0.22, -0.37)):
        drug(c, XS[2] + a, UP + b, 0.055)
    # 4: torn, contents out
    wall(c, XS[3], UP - 0.04, 1.00, gaps=((min(mid) / 400 - 0.05, max(mid) / 400 + 0.05), (0.62, 0.70)))
    rs = sh.rng("burst", 3)
    for _ in range(46):
        a, b = rs.uniform(-0.42, 0.42), rs.uniform(-0.10, 0.52)
        if b > 0.16 and abs(a) > 0.16 + 0.55 * (b - 0.16):
            continue
        c.circle((XS[3] + a, UP - 0.04 + b), 0.020, fill="muted", color=None)
    for x0, x1 in zip(XS[:-1], XS[1:], strict=True):
        c.arrow(((x0 + x1) / 2 - 0.09, UP), ((x0 + x1) / 2 + 0.09, UP), color="ink", width=1.2)
    for x, name in zip(XS, ("1", "2", "3", "4"), strict=True):
        say(c, x, UP - 0.52, name)
    for x in (XS[0], XS[3]):
        c.polygon(rod(x, LOW, 0.68, WIDE - 0.08), fill=FAINT, color="muted", width=0.8)
        wall(c, x, LOW, 0.74)
        drugs(c, x, LOW, 0.68)
    c.arrow((XS[0] + 0.62, LOW), (XS[3] - 0.62, LOW), color="ink", width=1.2)
    say(c, (XS[0] + XS[3]) / 2, LOW + 0.17, "the same hours")
