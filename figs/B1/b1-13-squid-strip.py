"""B1, Chapter 13, fig:b1-13-squid-strip (section 4). How the lamp of a young squid fills with one kind of bacterium."""

import numpy as np

from _b1_13 import GREY, PALE, lead, oval, rod, say, snake, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.55
VX, VY = 2.55, 1.36
SKIN = 0.92
PORES = (0.34, 0.70, 1.06)
ROOMS = [(1.92, 0.30, 0.215, 0.15), (2.00, 0.70, 0.215, 0.15), (1.92, 1.10, 0.215, 0.15)]
FLESH = tint("muted", 0.86)


def organ(c, hairs=1.0, glow=False):
    c.polygon([(SKIN, 0.02), (2.50, 0.02), (2.50, VY - 0.02), (SKIN, VY - 0.02)], fill=FLESH, color=None)
    for (x, y, a, b), p in zip(ROOMS, PORES, strict=True):
        if glow:
            c.polygon(oval(x, y, a + 0.09, b + 0.055), fill=tint("accent", 0.82), color=None)
        line = sh.spline([(SKIN - 0.02, p), (1.25, p), (1.50, (p + y) / 2), (x - a * 0.8, y)], 8)
        c.polygon(sh.tube(line, np.full(len(line), 0.12)), fill="white", color="ink", width=0.8)
        c.polygon(oval(x, y, a, b), fill="white", color="ink", width=0.8)
        line = sh.spline([(SKIN - 0.05, p), (1.25, p), (1.50, (p + y) / 2), (x - a * 0.6, y)], 8)
        c.polygon(sh.tube(line, np.full(len(line), 0.095)), fill="white", color=None)
    edges = [0.02] + [v for p in PORES for v in (p - 0.06, p + 0.06)] + [VY - 0.02]
    for lo, hi in zip(edges[::2], edges[1::2], strict=True):
        c.path([(SKIN, lo), (SKIN, hi)], color="ink", width=1.4)
        for k, y in enumerate(np.arange(lo + 0.03, hi - 0.01, 0.042)):
            if hairs == 1 or k % 4 == 1:
                n = 0.13 if hairs == 1 else 0.06
                c.path([(SKIN, y), (SKIN - n * 0.6, y + 0.01), (SKIN - n, y + 0.035)], color="ink", width=0.7)


def other(c, x, y, k):
    if k % 3 == 0:
        c.circle((x, y), 0.032, fill=GREY, color=None)
    elif k % 3 == 1:
        snake(c, x, y, 0.15, 35 * k, width=1.3)
    else:
        rod(c, x, y, 0.15, 0.035, 50 * k, fill=GREY)


def fischeri(c, x, y, angle=0.0):
    rod(c, x, y, 0.105, 0.052, angle)


@figure("b1-13-squid-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels, each a section through one side of the young lamp. Panel a: a field of beating hairs with three pores, and mucus that holds bacteria of "
            "several shapes. Panel b: a crowd in front of the pores, mostly short rods in the strong colour. Panel c: one rod in each of three ducts on the way to "
            "three small rooms. Panel d: the three rooms are full of rods and give off light, and the hairs are almost gone.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, VX, 0, VY)
    mucus = sh.spline([(0.74, 0.12), (0.76, 0.70), (0.74, 1.24), (0.52, 1.24), (0.38, 0.98), (0.30, 0.68), (0.40, 0.36), (0.54, 0.12)], 8, closed=True)
    # a
    c = a
    c.polygon(mucus, fill=PALE, color=GREY, width=0.7)
    organ(c)
    for k, (x, y) in enumerate([(0.10, 0.20), (0.18, 0.52), (0.09, 0.86), (0.20, 1.20), (0.46, 0.98), (0.62, 1.12), (0.45, 0.44), (0.62, 0.24), (0.63, 0.86), (0.44, 0.72)]):
        other(c, x, y, k)
    fischeri(c, 0.62, 0.56, 30)
    fischeri(c, 0.22, 0.34, 80)
    say(c, 1.30, 0.88, "pore")
    lead(c, (1.13, 0.88), (0.96, 0.74))
    say(c, 2.00, 0.70, "room")
    c.caption = "mucus traps many kinds"
    # b
    c = b
    c.polygon(mucus, fill=PALE, color=GREY, width=0.7)
    organ(c)
    for k, (x, y) in enumerate([(0.08, 0.24), (0.16, 0.60), (0.08, 0.98), (0.22, 1.24), (0.20, 0.36), (0.36, 0.92)]):
        other(c, x, y, k)
    for k, (x, y) in enumerate([(0.68, 0.32), (0.58, 0.42), (0.68, 0.48), (0.55, 0.58), (0.67, 0.63), (0.56, 0.74), (0.68, 0.78), (0.58, 0.90), (0.68, 0.95), (0.60, 1.06), (0.68, 1.12), (0.46, 0.50), (0.45, 0.68), (0.47, 0.82), (0.56, 0.27)]):
        fischeri(c, x, y, 40 * k)
    c.caption = "one kind leads in the crowd"
    # c
    c = d
    organ(c)
    for k, (x, y) in enumerate([(0.10, 0.30), (0.30, 0.62), (0.12, 1.00), (0.36, 1.18), (0.44, 0.22)]):
        other(c, x, y, k)
    for k, (x, y) in enumerate([(0.58, 0.48), (0.52, 0.86)]):
        fischeri(c, x, y, 55 * k)
    fischeri(c, 1.18, 0.34, 0)
    fischeri(c, 1.42, 0.70, 0)
    fischeri(c, 1.30, 1.063, 5)
    c.caption = "a few swim in"
    # d
    c = e
    organ(c, hairs=0, glow=True)
    for (x, y, p, q), s in zip(ROOMS, (0, 1, 2), strict=True):
        for k, u in enumerate((-0.125, 0.0, 0.125)):
            for m, v in enumerate((-0.085, 0.0, 0.085) if u == 0 else (-0.05, 0.05)):
                fischeri(c, x + u, y + v, 25 * (k + m + s))
    for k, (x, y) in enumerate([(0.12, 0.28), (0.40, 0.60), (0.18, 0.92), (0.46, 1.16)]):
        other(c, x, y, k)
    c.caption = "light, and the hairs go"
