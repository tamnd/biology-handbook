"""E4, Chapter 1, fig:e4-01-two-clocks (05-two-clocks-in-one-crystal.md). Six spots of the zircon 01JH36-69: the
206Pb/238U ages with twice their 1-sigma errors, from table 2 of Valley and others (2015), American Mineralogist 100. The
207Pb/235U ages were worked out from the 206Pb/238U and the 207Pb/206Pb ages of the same table, with the decay constants
of Jaffey and others (1971) and 137.88 atoms of uranium-238 for each atom of uranium-235."""

import math

from _e4_01 import CODE, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(0.9), 3.55
L8, L5, RATIO = 1.55125e-10, 9.8485e-10, 137.88
CORE = [(4412, 25, 4382), (4349, 24, 4365), (4391, 29, 4374)]         # 206/238 age, its error, 207/206 age
RIM = [(3436, 42, 3379), (2798, 19, 3391), (3053, 32, 3430)]
LO, HI = 2600, 4600
X0, Y0, S = 0.66, 0.6, 2.55 / (HI - LO)


def fast_age(slow, both):
    """The 207Pb/235U age in millions of years."""
    r76 = (math.exp(L5 * both * 1e6) - 1) / (math.exp(L8 * both * 1e6) - 1) / RATIO
    r75 = r76 * RATIO * (math.exp(L8 * slow * 1e6) - 1)
    return math.log(1 + r75) / L5 / 1e6


def at(a, b):
    return X0 + S * (a - LO), Y0 + S * (b - LO)


@figure("e4-01-two-clocks", size=(W, H), aspect="equal",
        alt="Ages from two kinds of uranium against each other. Three filled dots lie on the line of equal ages near 4,400; of three hollow dots one lies on it near 3,400 and two below it.")
def clocks(c):
    c.view(0, W, 0, H)
    for v in range(3000, 4501, 500):
        c.segment(at(LO, v), at(HI, v), color="light", width=0.4)
        c.segment(at(v, LO), at(v, HI), color="light", width=0.4)
    c.segment(at(LO, LO), at(HI + 40, LO), color="ink", width=0.7)
    c.segment(at(LO, LO), at(LO, HI + 40), color="ink", width=0.7)
    for v in range(3000, 4501, 500):
        x, y = at(v, LO)
        c.tick((x, y), (0, -1), 3.5)
        say(c, x, y - 0.15, f"{v // 1000},{v % 1000:03d}")
        x, y = at(LO, v)
        c.tick((x, y), (-1, 0), 3.5)
        say(c, x - 0.07, y, f"{v // 1000},{v % 1000:03d}", pos="left")
    say(c, X0 + S * 1000, 0.2, "age from uranium-235, million years")
    say(c, X0 - 0.45, Y0 + S * 2000 + 0.24, "age from uranium-238, million years", pos="right")
    c.segment(at(LO, LO), at(HI, HI), color="ink", width=0.9)
    for data, fill in ((CORE, "accent"), (RIM, "white")):
        for slow, err, both in data:
            a = fast_age(slow, both)
            p, q = at(a, slow - 2 * err), at(a, slow + 2 * err)
            c.segment(p, q, color="accent", width=0.9)
            for e in (p, q):
                c.segment((e[0] - 0.025, e[1]), (e[0] + 0.025, e[1]), color="accent", width=0.9)
            c.circle(at(a, slow), 0.03, fill=fill, color="accent", width=1.2, n=30)
    say(c, *at(4330, 4420), "core", pos="left")
    say(c, *at(3340, 3585), "rim", pos="left")
    say(c, *at(3370, 3110), "rim, lead lost", pos="right")
    x, y = X0 + S * 2000 + 0.12, Y0 + S * 1880
    say(c, x, y, ["on the line:", "equal ages"], pos="right", color="mutedtext")
