"""F12, Chapter 6, fig:f12-06-litter-bags (04-a-bag-for-the-leaves.md). Left: a net bag of half a millimetre without and with doors. Right: the share of the work
of larger animals and of microbes with small animals, Dahlsjoe and co-workers 2024: 96 and 4 under ash, 68 and 31 in the other plots."""

import numpy as np

from _f12_06 import BROWN, GOLD, GREY, WATER, leaf, millipede, oval, rect, say, springtail, tint, w, woodlouse, worm
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3
BIG, SMALL = tint(BROWN, 0.20), tint(WATER, 0.45)
BARS = [("under ash trees", 96, 4), ("in the other plots", 68, 31)]


def bag(c, x0, y0, s, doors):
    rect(c, x0, y0, x0 + s, y0 + s, "white", "ink", 1.2)
    rs = sh.rng("bag", 3)
    for k in range(9):
        u, v = rs.uniform(0.24, 0.76, 2)
        a = np.radians(40 * k)
        leaf(c, (x0 + s * u - 0.18 * np.cos(a), y0 + s * v - 0.18 * np.sin(a)), 40 * k, 0.40, fill=(BROWN, GOLD, tint(BROWN, 0.3))[k % 3], veins=2, width=0.5, stalk=0.08)
    for t in np.arange(0.06, s, 0.06):
        c.path([(x0 + t, y0), (x0 + t, y0 + s)], color=GREY, width=0.35)
        c.path([(x0, y0 + t), (x0 + s, y0 + t)], color=GREY, width=0.35)
    rect(c, x0, y0, x0 + s, y0 + s, None, "ink", 1.2)
    for u, v in doors:
        c.polygon(oval(x0 + s * u, y0 + s * v, 0.085), fill="#3A2A1C", color="ink", width=0.8)


@figure("f12-06-litter-bags", size=(W, H), aspect="equal",
        alt="On the left two net bags with leaves: a closed one, into which only tiny animals and microbes get, and one with round holes, where a worm, a woodlouse and a millipede go in and out. On the right two bars of 100 parts. Under ash trees 96 parts are the work of larger animals and 4 of small ones. In the other plots 68 parts are of larger animals and 31 of small ones.")
def draw(c):
    c.view(0, W, 0, H)
    s = 1.16
    x0 = 0.62
    bag(c, x0, 1.92, s, ())
    springtail(c, (0.30, 2.62), 0.22, 0)
    springtail(c, (0.34, 2.20), 0.18, 8)
    say(c, x0 + s / 2, 1.76, "closed")
    bag(c, x0, 0.32, s, ((0.20, 0.76), (0.80, 0.78), (0.22, 0.24), (0.80, 0.30), (0.52, 0.52)))
    worm(c, ((0.86, 1.20), (0.56, 1.14), (0.36, 1.10), (0.12, 1.02)), wide=0.085)
    woodlouse(c, (0.34, 0.60), 0.34, 5)
    millipede(c, ((1.57, 0.66), (1.74, 0.62), (1.88, 0.72), (2.02, 0.66)), wide=0.06)
    say(c, x0 + s / 2, 0.16, "with doors")
    # the bars
    a, k, high = 2.56, 2.55 / 100, 0.42
    for j, (name, big, small) in enumerate(BARS):
        y = 2.20 - 0.98 * j
        say(c, a, y + high + 0.14, name, pos="right", gap=0)
        rect(c, a, y, a + k * big, y + high, BIG, "ink", 0.8)
        rect(c, a + k * big, y, a + k * (big + small), y + high, SMALL, "ink", 0.8)
        say(c, a + k * big / 2, y + high / 2, str(big))
        if small > 9:
            say(c, a + k * (big + small / 2), y + high / 2, str(small))
        else:
            say(c, a + k * (big + small / 2), y - 0.13, str(small))
    for y, f, t in ((0.72, BIG, "larger animals"), (0.42, SMALL, "small ones and microbes")):
        rect(c, a, y - 0.07, a + 0.20, y + 0.07, f, "ink", 0.7)
        say(c, a + 0.28, y, t, pos="right", gap=0)
    say(c, a, 3.12, "of 100 parts of the work", pos="right", gap=0)
