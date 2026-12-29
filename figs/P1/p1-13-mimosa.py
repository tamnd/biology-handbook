"""P1, Chapter 13, fig:p1-13-mimosa (07-the-leaf-that-folds.md). A leaf of Mimosa pudica open and folded, after the sizes in the Lucid fact sheet, and the joint at the foot of
its stalk as a model with few cells."""

import math

import numpy as np

from _p1_13 import GREY, LEAF, SOFT, STEM, Tissue, bent, lead, oval, rod, say, w
from bhb.figlib import figure

W, H = w(1), 3.15
VW, VH = 1.72, 2.66


def pinna(c, at, angle, s, folded=False, pairs=13):
    """A side stalk with pairs of leaflets, s long."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    o = np.array([-d[1], d[0]])
    at = np.asarray(at, float)
    c.path([at, at + d * s], color="ink", width=0.9)
    for k in range(pairs):
        q = at + d * s * (0.30 + 0.68 * k / (pairs - 1))
        long = s * (0.19 if 0 < k < pairs - 2 else 0.14) / 2
        for m in (1, -1):
            if folded:
                e = q + d * long * 0.85 + o * m * 0.018
                c.polygon(oval(*e, long, 0.018, angle + m * 10, n=14), fill=LEAF, color="ink", width=0.35)
            else:
                e = q + o * m * long * 1.05
                c.polygon(oval(*e, long, s * 0.022, angle + m * 84, n=14), fill=LEAF, color="ink", width=0.35)


def stem(c, x):
    rod(c, [(x, 0.05), (x + 0.02, 1.2), (x, 2.58)], 0.11, spline=True)


def stalk(c, x, y, angle, s):
    a = math.radians(angle)
    e = np.array([x + s * math.cos(a), y + s * math.sin(a)])
    c.path([(x, y), e], color="ink", width=2.6)
    c.path([(x, y), e], color=STEM, width=1.3)
    for k in (0.35, 0.65):
        q = np.array([x, y]) + (e - [x, y]) * k
        c.path([q, q + 0.075 * np.array([math.sin(a), -math.cos(a)])], color="ink", width=0.8)
    c.polygon(oval(x + 0.04 * math.cos(a), y + 0.04 * math.sin(a), 0.065, 0.05, angle), fill="plastid", color="ink", width=0.6)
    return e


def joint(c, y, deg, slack):
    """The joint at the foot of the stalk, cut lengthwise. slack makes the lower cells small."""
    c.polygon([(0.10, y - 0.42), (0.34, y - 0.42), (0.34, y + 0.42), (0.10, y + 0.42)], fill=SOFT, color="ink", width=0.9)
    p = bent(0.34, y, 0.03, 0.62, -deg, 0.0, start=8, n=60)
    t = Tissue(p, 0.44, tip=0.001)
    c.polygon(t.edge(), fill="white", color="ink", width=1.0)
    q = bent(p[-1][0], p[-1][1], 0.52, 0, 0, start=8 - deg, n=20)
    rod(c, q, 0.17, fill=STEM)
    n = 5
    for k in range(n):
        s = (k + 0.5) / n
        d = p[int(s * 59)] - p[max(int(s * 59) - 2, 0)]
        ang = math.degrees(math.atan2(d[1], d[0]))
        for u, small in ((-0.80, False), (-0.38, False), (0.38, slack), (0.80, slack)):
            c.polygon(oval(*t.at(s, u), 0.036 if small else 0.056, 0.024 if small else 0.043, ang, n=20), fill=STEM if not small else SOFT, color="ink", width=0.6)
    c.path([t.at(s, 0) for s in np.linspace(0, 1, 20)], color=GREY, width=2.4)
    return t


@figure("p1-13-mimosa", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Panel a: a leaf of the sensitive plant with a prickly stalk and four side stalks that spread like fingers, each with many pairs of open leaflets. Panel b: the same "
            "leaf after a touch, with the leaflets folded together along the side stalks and the stalk hanging down. Panel c: the joint at the foot of the stalk cut lengthwise, "
            "before, with full round cells above and below, and after, with the lower cells shrunk and small arrows of water that leave them. The stalk drops.")
def mimosa(a, b, d):
    for c in (a, b, d):
        c.view(0, VW, 0, VH)
    stem(a, 0.10)
    e = stalk(a, 0.16, 0.76, 48, 0.62)
    for m, s in ((100, 1.00), (59, 1.12), (18, 1.05), (-23, 0.92)):
        pinna(a, e, m, s * 0.98)
    a.caption = "open"
    stem(b, 0.14)
    e = stalk(b, 0.20, 1.92, -50, 0.62)
    for m, s in ((30, 0.98), (10, 1.08), (-10, 1.04), (-28, 0.90)):
        pinna(b, e, -50 + m, s, folded=True)
    b.caption = "after a knock"
    joint(d, 2.12, 0, False)
    t = joint(d, 1.02, 42, True)
    for s in (0.25, 0.55, 0.85):
        q, r = t.at(s, 0.9), t.at(s, 1.75)
        d.arrow(tuple(q), tuple(r), color="water", width=1.4)
    say(d, 1.30, 2.52, "before")
    say(d, 1.34, 1.30, "after")
    say(d, 0.66, 0.50, "water")
    d.caption = "the joint"
    _ = lead
