"""P1, Chapter 12, fig:p1-12-moss-strip (section 2). One round of a moss in six steps."""

import numpy as np

from _p1_12 import DIP, HAP, HAPS, WATER, capsule, curve, flask, lead, line, moss_leaf, moss_shoot, sac, say, sets, spore, swimmer, thread, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 6
W, H = w(1), 3.6


def cup(c, x, y, s=1.0):
    """The tip of a leafy shoot cut open: leaves on both sides."""
    c.polygon([(x - 0.07 * s, y - 0.30 * s), (x + 0.07 * s, y - 0.30 * s), (x + 0.10 * s, y), (x - 0.10 * s, y)], fill=HAP, color="ink", width=0.8)
    for m in (1, -1):
        for u, a, l in ((-0.24, 58, 0.42), (-0.14, 46, 0.50), (-0.03, 36, 0.52)):
            moss_leaf(c, (x + m * 0.07 * s, y + u * s), 90 - m * a, l * s, 0.14 * s, bend=m * 0.12)


@figure("p1-12-moss-strip", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="A strip of six panels. Panel a: a round spore, and beside it a spore from which a branched thread grows, marked n. Panel b: two leafy shoots on a "
            "thread, one with sacs of sperm at its tip, the other with a flask that holds an egg, marked n. Panel c: a drop of water covers both tips, and small "
            "sperm cells with two whips swim to the flask. Panel d: a stalk with a young capsule under a cap stands on the leafy shoot; the stalk and capsule are "
            "marked 2n, the shoot and the cap n. Panel e: one cell of the capsule marked 2n gives four spores marked n. Panel f: the open capsule lets spores out "
            "into the wind.")
def strip(a, b, d, e, f, g):
    for c in (a, b, d, e, f, g):
        c.view(0, 1.70, 0, 1.40)
    c = a
    spore(c, 0.25, 1.05, 0.12)
    c.arrow((0.42, 1.0), (0.60, 0.90), color="ink", width=0.9)
    thread(c, [(0.68, 0.78), (0.95, 0.70), (1.25, 0.74), (1.60, 0.66)], 0.075, 7)
    thread(c, [(1.02, 0.71), (1.12, 0.92), (1.30, 1.05), (1.36, 1.22)], 0.07, 5)
    thread(c, [(1.22, 0.72), (1.12, 0.52), (0.92, 0.42), (0.86, 0.22)], 0.07, 5)
    spore(c, 0.70, 0.79, 0.10)
    sets(c, 1.50, 0.92)
    c.caption = "spore and thread"

    c = b
    thread(c, [(0.10, 0.14), (0.55, 0.18), (1.10, 0.13), (1.60, 0.17)], 0.06, 12)
    for x in (0.42, 1.22):
        moss_shoot(c, x, 0.18, 0.46, leaf=0.22, rows=5, threads=False, width=0.5)
    for u, an in ((-0.10, 112), (0.0, 90), (0.10, 68)):
        sac(c, 0.42 + u * 0.6, 0.72, 0.30, an, dots=True)
    flask(c, 1.22, 0.70, 0.46)
    lead(c, (1.24, 0.82), (1.44, 0.98))
    say(c, 1.46, 1.05, "egg")
    say(c, 0.42, 1.17, "sperm")
    sets(c, 0.82, 0.45)
    c.caption = "two kinds of shoot"

    c = d
    drop = sh.spline([(0.14, 0.42), (0.10, 0.85), (0.38, 1.18), (0.85, 1.26), (1.35, 1.20), (1.62, 0.86), (1.56, 0.42), (0.85, 0.30)], 10, closed=True)
    c.polygon(drop, fill=WATER, color="water", width=1.1)
    cup(c, 0.44, 0.40, 0.72)
    cup(c, 1.22, 0.40, 0.72)
    sac(c, 0.40, 0.40, 0.36, 102, dots=False)
    sac(c, 0.49, 0.40, 0.36, 76, dots=False)
    flask(c, 1.22, 0.40, 0.56)
    for x, y, an in ((0.58, 0.98, 20), (0.80, 1.10, 8), (1.00, 0.94, 12), (1.13, 1.08, -35)):
        swimmer(c, x, y, 0.17, an)
    c.caption = "sperm swim in rain"

    c = e
    line(c, (0.85, 0.55), (0.86, 0.75), (0.85, 0.90), width=2.8)
    line(c, (0.85, 0.55), (0.86, 0.75), (0.85, 0.90), width=1.7, color="series4")
    moss_shoot(c, 0.85, 0.10, 0.55, leaf=0.27, rows=6, threads=False, width=0.5)
    capsule(c, 0.85, 0.86, 0.32, 90, cap=True)
    sets(c, 1.02, 1.24)
    sets(c, 1.10, 0.84, two=True)
    sets(c, 1.34, 0.38)
    c.caption = "a child on its mother"

    c = f
    c.circle((0.36, 0.70), 0.23, fill=DIP, color="ink", width=1.0)
    c.circle((0.36, 0.70), 0.085, fill="series4", color=None)
    sets(c, 0.36, 0.33, two=True)
    c.arrow((0.68, 0.70), (0.96, 0.70), color="ink", width=1.2)
    for x, y in ((1.17, 0.84), (1.42, 0.84), (1.17, 0.58), (1.42, 0.58)):
        spore(c, x, y, 0.115)
    sets(c, 1.295, 0.30)
    c.caption = "meiosis"

    c = g
    line(c, (0.42, 0.05), (0.42, 0.35), (0.44, 0.56), width=2.8)
    line(c, (0.42, 0.05), (0.42, 0.35), (0.44, 0.56), width=1.7, color="series4")
    capsule(c, 0.44, 0.52, 0.44, 78, open_=True)
    rs = sh.rng("wind", 5)
    for k in range(13):
        u = k / 12
        c.circle((0.66 + 0.90 * u, 1.02 + 0.14 * np.sin(3.2 * u) + rs.uniform(-0.09, 0.09)), 0.022, fill=HAP, color="ink", width=0.4)
    for y, x0 in ((0.76, 0.80), (0.62, 0.92)):
        p = curve([(x0, y), (x0 + 0.24, y + 0.05), (x0 + 0.46, y - 0.01), (x0 + 0.66, y + 0.03)], 40)
        c.path(p, color="muted", width=0.9, arrow="->")
    sets(c, 1.42, 1.29)
    sets(c, 0.22, 0.74, two=True)
    c.caption = "spores in the wind"
