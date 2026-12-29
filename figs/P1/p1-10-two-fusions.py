"""P1, Chapter 10, fig:p1-10-two-fusions (06-two-fertilisations-in-one-seed.md). Double fertilisation in six steps."""

import numpy as np

from _p1_10 import ONE, ONE_PALE, THREE, TWO, TWO_PALE, cross, curve, loop, nucleus, oval, put, sperm, tip_of, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
PANELS = 6
PW, PH = round((W - 0.4) / 3, 3), 1.30
X, Y = 1.00, 0.64


def ovule(c, stage):
    q = put(X, Y)
    c.polygon(q(sh.blob(0.62, 0.60, 0, n=80, power=2.2)), fill=TWO, color="ink", width=1.0)
    c.polygon(q(sh.blob(0.53, 0.51, 0, n=80, power=2.2)), fill=THREE if stage == 5 else (THREE if stage == 4 else ONE_PALE), color="ink", width=0.9)
    # the opening at the left end
    c.polygon(q([(-0.66, -0.045), (-0.50, -0.045), (-0.50, 0.045), (-0.66, 0.045)]), fill="white", color=None)
    for m in (1, -1):
        c.path(q([(-0.618, 0.045 * m), (-0.525, 0.045 * m)]), color="ink", width=0.8)


def helper(c, m, dead=False):
    c.polygon(loop([(X - 0.515, Y + 0.02 * m), (X - 0.45, Y + 0.23 * m), (X - 0.32, Y + 0.33 * m), (X - 0.20, Y + 0.26 * m), (X - 0.30, Y + 0.09 * m)]), fill=tint("muted", 0.55) if dead else ONE, color="ink", width=0.8,
              )
    if dead:
        cross(c, X - 0.315, Y + 0.245 * m, 0.05, 1.6)


def egg(c, two=False):
    c.polygon(loop([(X - 0.40, Y), (X - 0.28, Y + 0.12), (X - 0.10, Y + 0.13), (X + 0.01, Y), (X - 0.10, Y - 0.13), (X - 0.28, Y - 0.12)]), fill=TWO if two else tint("series3", 0.25), color="ink", width=1.0)


@figure("p1-10-two-fusions", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Six panels of one ovule. Panel a: a pollen tube with two sperm cells nears the opening of the ovule. Panel b: the tip of the tube is inside, at a helper. Panel c: "
            "the tube has burst, and two sperm cells lie between egg cell and central cell. Panel d: one sperm cell touches the egg cell, the other one the two nuclei of the "
            "central cell. Panel e: the zygote carries 2n and the central cell 3n. Panel f: a small embryo with 2n lies in a wide store with 3n.")
def two_fusions(*cs):
    for k, c in enumerate(cs):
        c.view(0, PW, 0, PH)
        ovule(c, k)
    a, b, d, e, f, g = cs
    for k, c in enumerate(cs[:5]):
        # the tube
        if k == 0:
            p = tip_of([(0.02, Y - 0.34), (0.10, Y - 0.16), (0.16, Y - 0.04), (0.30, Y)], 0.09, "white", c, width=0.9)
            for u, ang in ((66, 48), (98, 22)):
                sperm(c, *p[u], ang, 0.62)
        helper(c, -1)
        helper(c, 1, dead=k >= 2)
        if k >= 1:
            p = tip_of([(0.02, Y - 0.34), (0.10, Y - 0.16), (0.20, Y - 0.02), (0.44, Y), (0.56, Y + 0.10)], 0.075, "white", c, width=0.9)
            if k >= 2:      # the tip has burst
                tip = p[-1]
                c.polygon(oval(tip[0] + 0.03, tip[1] + 0.03, 0.05, 0.05), fill=tint("muted", 0.55), color=None)
            if k == 1:
                sperm(c, *p[74], 2, 0.60)
                sperm(c, *p[100], 30, 0.60)
        egg(c, two=k == 4)
        if k < 4:
            nucleus(c, X - 0.17, Y, r=0.075)
            for m in (1, -1):
                nucleus(c, X + 0.30, Y + 0.085 * m, r=0.08)
        else:
            nucleus(c, X - 0.18, Y, "2n", r=0.095, edge="series4", wide=1.35)
            nucleus(c, X + 0.28, Y, "3n", r=0.105, edge="series2", wide=1.35)
    sperm(d, X + 0.075, Y + 0.12, 60)
    sperm(d, X + 0.085, Y - 0.12, 120)
    sperm(e, X + 0.025, Y + 0.03, 90)
    sperm(e, X + 0.195, Y - 0.02, 90)
    # the embryo in its store
    c = g
    for m in (1, -1):
        c.polygon(loop([(X - 0.10, Y + 0.02 * m), (X + 0.04, Y + 0.07 * m), (X + 0.02, Y + 0.17 * m), (X - 0.16, Y + 0.14 * m), (X - 0.24, Y + 0.05 * m)]), fill=TWO, color="ink", width=0.8)
    c.polygon(oval(X - 0.25, Y, 0.14, 0.105), fill=TWO, color="ink", width=1.0)
    c.path([(X - 0.52, Y), (X - 0.38, Y)], color="ink", width=2.4)
    for r in (0.26, 0.38, 0.46):
        for t in np.radians(np.arange(-130, 131, 26 if r > 0.3 else 40)):
            x, y = X + 0.02 + r * np.cos(t), Y + r * 0.95 * np.sin(t)
            if x > X + 0.10 or abs(y - Y) > 0.24:
                if (x - X) ** 2 + (y - Y) ** 2 < 0.47 ** 2 and not (abs(y - Y) < 0.12 and x < X + 0.45):
                    c.circle((x, y), 0.016, fill="series2", color=None)
    c.label((X - 0.25, Y), "2n", pos="center")
    c.label((X + 0.26, Y), "3n", pos="center")
    for c, words in zip(cs, ("the tube comes", "at a helper", "the tube bursts", "two fusions", "zygote and store", "embryo in its store"), strict=True):
        c.caption = words
