"""B1, Chapter 16, fig:b1-16-three-things (section 7). One drop, one pot and one genome with their numbers."""

import math

import numpy as np

from _b1_16 import FAINT, GREY, PALE, WATER, chain, head, oval, pot, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.10
P = 1.68
GAP = (W - 0.04 - 3 * P) / 2
D = 0.05                                   # a drop in mL
assert round(16.7e6 * D) == 835000 and round(8600 * D) == 430 and round(294 * D) == 15


def phage(c, x, y, s):
    a = np.radians(np.arange(30, 390, 60))
    c.polygon(np.stack([x + 0.30 * s * np.cos(a), y + 0.22 * s + 0.32 * s * np.sin(a)], axis=1), fill=PALE, color="ink", width=0.8)
    c.path([(x, y - 0.08 * s), (x, y - 0.42 * s)], color="ink", width=2.0)
    for m in (1, -1):
        c.path([(x, y - 0.40 * s), (x + m * 0.22 * s, y - 0.28 * s), (x + m * 0.34 * s, y - 0.52 * s)], color="ink", width=0.7)


@figure("b1-16-three-things", size=(W, H), aspect="equal",
        alt="Three panels. The drop: signs for a bacterium, a flagellate, a ciliate and a virus with their numbers in one drop, 835,000, 430, 15 and from 2.5 to "
            "8.4 million. The pot: a yoghurt pot, an enlarged view with balls in chains and rods, and the words at least 10 million in 1 gram. The genome: a ring "
            "of 1,864,998 bases, 1,562 genes and 270 broken genes.")
def three(c):
    c.view(0, W, 0, H)
    x0 = [0.02 + k * (P + GAP) for k in range(3)]
    for x, name in zip(x0, ("One drop", "One pot", "One genome")):
        c.rounded_rect(x, 0.02, x + P, H - 0.30, 0.08, fill="white", color="muted", width=0.8)
        head(c, x + P / 2, H - 0.13, name)
    # the drop
    x = x0[0] + P / 2
    t = np.linspace(0, 2 * np.pi, 80)
    c.polygon(np.stack([x + 0.26 * np.cos(t), 2.28 + 0.24 * np.sin(t) + 0.17 * np.maximum(0, np.sin(t)) ** 7], axis=1), fill=WATER, color="ink", width=1.0)
    ix, tx = x0[0] + 0.24, x0[0] + 0.45
    ys = (1.80, 1.40, 1.00, 0.52)
    rod(c, ix, ys[0], 0.22, 0.09, 25, fill=GREY)
    c.polygon(oval(ix - 0.03, ys[1], 0.085, 0.07), fill=PALE, color="ink", width=0.8)
    c.spline([(ix + 0.05, ys[1] + 0.02), (ix + 0.10, ys[1] + 0.09), (ix + 0.13, ys[1] + 0.02), (ix + 0.18, ys[1] + 0.10)], color="ink", width=0.8)
    e = oval(ix, ys[2], 0.15, 0.085, 15, 44)
    m = np.array([ix, ys[2]])
    for p in e[::2]:
        c.path([p, p + (p - m) / np.hypot(*(p - m)) * 0.035], color="ink", width=0.5)
    c.polygon(e, fill=PALE, color="ink", width=0.8)
    c.polygon(oval(ix + 0.02, ys[2], 0.05, 0.03, 15), fill=GREY, color=None)
    phage(c, ix, ys[3], 0.26)
    say(c, tx, ys[0], "835,000 bacteria", pos="right")
    say(c, tx, ys[1], "430 flagellates", pos="right")
    say(c, tx, ys[2], "15 ciliates", pos="right")
    say(c, tx, ys[3] + 0.10, "2.5 to 8.4", pos="right")
    say(c, tx, ys[3] - 0.10, "million viruses", pos="right")
    # the pot
    x = x0[1] + P / 2
    pot(c, x - 0.42, 1.95, 0.56)
    vx, vy, vr = x + 0.18, 1.42, 0.55
    c.path([(x - 0.42, 2.20), (vx - 0.44, vy + 0.33)], color="ink", width=0.6)
    c.path([(x - 0.42, 2.20), (vx + 0.12, vy + 0.537)], color="ink", width=0.6)
    c.circle((vx, vy), vr, fill="white", color="ink", width=1.2)
    chain(c, vx - 0.14, vy + 0.26, 0.045, 7, 12, fill=GREY, bend=0.02)
    chain(c, vx + 0.16, vy - 0.30, 0.045, 6, -20, fill=GREY, bend=0.02)
    chain(c, vx - 0.28, vy - 0.12, 0.045, 5, 65, fill=GREY, bend=0.02)
    rod(c, vx + 0.27, vy + 0.08, 0.36, 0.075, 50, fill="accent", width=0.6)
    rod(c, vx - 0.02, vy + 0.03, 0.28, 0.075, -30, fill="accent", width=0.6)
    say(c, x, 0.52, "at least 10 million")
    say(c, x, 0.32, "living cells in 1 gram")
    # the genome
    x, y, r = x0[2] + P / 2, 1.78, 0.64
    c.circle((x, y), r, fill=None, color="ink", width=3.2)
    rs = sh.rng("b1-16", "pseudo")
    for a in rs.uniform(0, 2 * math.pi, 22):
        u = np.array([math.cos(a), math.sin(a)])
        c.path([np.array([x, y]) + u * (r - 0.06), np.array([x, y]) + u * (r + 0.06)], color="accent", width=1.6)
    say(c, x, y + 0.10, "1,864,998")
    say(c, x, y - 0.10, "bases")
    say(c, x, 0.72, "1,562 genes")
    say(c, x, 0.42, "270 broken genes", color="accent")
