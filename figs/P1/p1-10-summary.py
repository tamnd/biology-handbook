"""P1, Chapter 10, fig:p1-10-summary (summary.md). The chapter in three pictures."""

import numpy as np

from _p1_10 import CREAM, LEAF, ONE, PETAL, THREE, TWO, YOUNG, bat, cross, curve, grain, lead, line, loop, nucleus, oval, say, sperm, tip_of, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.10
PW, PH = round((W - 0.4) / 3, 3), H - 0.26


def pistil(c, x, y, s=1.0, ovule=True):
    half = np.array([(0.13, 1.60), (0.15, 1.52), (0.07, 1.42), (0.06, 1.00), (0.08, 0.82), (0.22, 0.64), (0.27, 0.40), (0.18, 0.14), (0.07, 0.04)])
    r = sh.spline(half, 10)
    c.polygon(np.vstack([r, (r * (-1, 1))[::-1]]) * s + (x, y), fill=LEAF, color="ink", width=1.0)
    if ovule:
        c.polygon(oval(x, y + 0.40 * s, 0.17 * s, 0.24 * s), fill="white", color="ink", width=0.6)
        c.path([(x, y + 0.17 * s), (x, y + 0.28 * s)], color="ink", width=1.0)
        c.polygon(oval(x, y + 0.40 * s, 0.10 * s, 0.13 * s), fill=TWO, color="ink", width=0.8)


@figure("p1-10-summary", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels. The flower: a pistil with stigma, style and ovary and one ovule, and a stamen with its anther beside it. The way: a grain drifts in the wind to a "
            "stigma, a bat carries another one, and below a tube is stopped with a cross where its mark equals one of the pistil. The seed: one tube with two sperm cells, and "
            "arrows to an embryo with 2n and an endosperm with 3n.")
def summary(a, b, d):
    for c in (a, b, d):
        c.view(0, PW, 0, PH)
    # the flower
    c = a
    x, y = 0.98, 0.55
    line(c, (x, 0.12), (x, y + 0.06), color="plastid", width=3.4)
    line(c, (x - 0.02, y + 0.04), (x - 0.36, y + 0.50), (x - 0.42, y + 1.22), color="ink", width=1.4)
    c.polygon(oval(x - 0.42, y + 1.34, 0.085, 0.16, 4), fill="series2", color="ink", width=0.9)
    c.path([(x - 0.42, y + 1.22), (x - 0.42, y + 1.47)], color="ink", width=0.6)
    pistil(c, x, y)
    say(c, x + 0.02, y + 1.80, "stigma")
    say(c, x + 0.14, y + 1.20, "style", pos="right")
    say(c, x + 0.31, y + 0.40, "ovary", pos="right")
    say(c, x - 0.62, y + 1.66, "anther")
    say(c, x - 0.56, y - 0.22, "ovule")
    lead(c, (x - 0.48, y - 0.10), (x - 0.06, y + 0.34))
    a.caption = "the flower"
    # the way
    c = b
    y = 2.30
    for u, v in ((0.10, 0.18), (0.22, 0.00)):
        line(c, (u, y + v), (u + 0.18, y + v + 0.03), (u + 0.36, y + v), color="muted", width=1.1)
    c.path([(0.46, y + 0.24), (1.24, y - 0.16)], color="ink", width=0.9, dash="dashed")
    grain(c, 0.46, y + 0.24, 0.05)
    grain(c, 1.24, y - 0.16, 0.05)
    for k in range(7):
        p = np.array([1.34, y - 0.36 + 0.075 * k])
        for m in (1, -1):
            c.path([p, p + (0.12 * m, 0.06)], color="plastid", width=0.8)
    c.path([(1.34, y - 0.40), (1.34, y + 0.18)], color="plastid", width=1.4)
    bat(c, 0.70, 1.46, 1.10, angle=-20)
    grain(c, 0.79, 1.68, 0.045)
    # a grain with the mark 1 on a style with 1 and 2
    y = 0.50
    c.polygon([(0.42, y - 0.17), (1.60, y - 0.17), (1.60, y + 0.17), (0.42, y + 0.17)], fill=YOUNG, color=None)
    for m in (1, -1):
        c.path([(0.42, y + 0.17 * m), (1.60, y + 0.17 * m)], color="ink", width=1.0)
    c.polygon(oval(0.40, y, 0.09, 0.28), fill=LEAF, color="ink", width=0.9)
    tip_of([(0.30, y), (0.60, y + 0.01), (0.88, y)], 0.08, ONE, c, width=0.8)
    c.circle((0.20, y), 0.13, fill=tint("series2", 0.60), color="ink", width=0.9)
    c.label((0.20, y), "1", pos="center")
    cross(c, 0.98, y, 0.09, 2.2)
    for u, n in ((1.02, "1"), (1.34, "2")):
        c.rounded_rect(u - 0.11, y + 0.27, u + 0.11, y + 0.52, 0.03, fill="white", color="ink", width=1.0)
        c.label((u, y + 0.395), n, pos="center")
    b.caption = "the way"
    # the seed
    c = d
    x, y = 0.84, 1.98
    c.polygon(oval(x + 0.18, y, 0.56, 0.44), fill=TWO, color="ink", width=1.0)
    c.polygon(oval(x + 0.18, y, 0.44, 0.32), fill=tint("series3", 0.82), color="ink", width=0.9)
    c.polygon([(x - 0.42, y - 0.05), (x - 0.24, y - 0.05), (x - 0.24, y + 0.05), (x - 0.42, y + 0.05)], fill="white", color=None)
    p = tip_of([(0.04, y + 0.50), (0.12, y + 0.20), (0.26, y + 0.02), (0.60, y)], 0.10, "white", c, width=0.9)
    sperm(c, *p[78], 0, 0.8)
    sperm(c, *p[104], 0, 0.8)
    c.polygon(oval(x + 0.05, y - 0.13, 0.105, 0.105), fill=ONE, color="ink", width=0.9)
    for m in (1, -1):
        c.polygon(oval(x + 0.37 + 0.078 * m, y + 0.04, 0.078, 0.078), fill=ONE, color="ink", width=0.9)
    c.arrow((x - 0.06, y - 0.50), (x - 0.30, y - 0.92), color="ink", width=1.4)
    c.arrow((x + 0.38, y - 0.50), (x + 0.46, y - 0.92), color="ink", width=1.4)
    c.polygon(oval(0.42, 0.76, 0.24, 0.17), fill=TWO, color="ink", width=1.0)
    c.label((0.42, 0.76), "2n", pos="center")
    c.polygon(oval(1.24, 0.76, 0.34, 0.24), fill=THREE, color="ink", width=1.0)
    c.label((1.24, 0.76), "3n", pos="center")
    say(c, 0.40, 0.36, "embryo")
    say(c, 1.18, 0.36, "endosperm")
    d.caption = "the seed"
