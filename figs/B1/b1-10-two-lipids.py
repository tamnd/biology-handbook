"""B1, Chapter 10, fig:b1-10-two-lipids (section 3). The lipid of a bacterium, that of an archaeon, and one with two heads."""

import numpy as np

from _b1_10 import GREY, PALE, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.30
XS = (0.88, 2.64, 4.40)
TOP = 2.78


def tail(c, x, y0, y1, branched, width=1.5):
    """A zigzag from y0 to y1, with a short side branch at each fourth corner when `branched`."""
    n = max(6, round(abs(y1 - y0) / 0.055))
    y = np.linspace(y0, y1, n + 1)
    p = [(x + (0.026 if k % 2 else -0.026), v) for k, v in enumerate(y)]
    c.path(p, color="ink", width=width)
    if branched:
        for k in range(2, n, 4):
            c.segment(p[k], (p[k][0] - 0.075, p[k][1]), color="ink", width=width)


def top(c, x, y, hand, ester, up=1):
    """Head and middle piece. The middle piece is a hook; `hand` turns it round. Returns the height at which the tails start."""
    c.polygon([(x - hand * 0.20, y - up * 0.27), (x + hand * 0.20, y - up * 0.27), (x + hand * 0.20, y - up * 0.36), (x - hand * 0.07, y - up * 0.36), (x - hand * 0.20, y - up * 0.36)], fill=GREY, color="ink", width=0.8)
    c.polygon([(x - hand * 0.20, y - up * 0.27), (x - hand * 0.20, y - up * 0.10), (x - hand * 0.10, y - up * 0.10), (x - hand * 0.10, y - up * 0.27)], fill=GREY, color="ink", width=0.8)
    c.circle((x - hand * 0.15, y), 0.13, fill=PALE, color="ink", width=1.0)
    for m in (-1, 1):
        c.segment((x + m * 0.13, y - up * 0.36), (x + m * 0.13, y - up * 0.50), color="ink", width=1.5)
        if ester:
            for u in (-0.013, 0.013):
                c.segment((x + m * 0.13, y - up * 0.47 + u), (x + m * 0.13 + 0.10, y - up * 0.47 + u), color="accent", width=1.0)
        c.circle((x + m * 0.13, y - up * 0.43), 0.032, fill="accent", color=None)
    return y - up * 0.50


def layer(c, x, y, ends, branched):
    """A piece of membrane, 1.4 wide and 0.62 high, its middle at y."""
    for k in range(9):
        u = x + (k - 4) * 0.165
        for m in (1, -1):
            for v in (-0.035, 0.035):
                a, b = y + m * 0.24, y + m * (0.0 if ends else 0.025)
                c.segment((u + v, a), (u + v, b), color="ink", width=0.9)
                if branched:
                    for t in (0.06, 0.13):
                        c.segment((u + v, y + m * t), (u + v - 0.028, y + m * t), color="ink", width=0.8)
            c.circle((u, y + m * 0.29), 0.066, fill=PALE, color="ink", width=0.8)


@figure("b1-10-two-lipids", size=(W, H), aspect="equal",
        alt="Three drawings side by side. Left: a lipid of a bacterium with a round head, a middle piece and two straight tails, with the bond marked ester, and a double layer of such "
            "lipids below. Middle: a lipid of an archaeon with a round head, a middle piece in mirror image and two tails with small side branches, with the bond marked ether, and a "
            "double layer below. Right: a lipid with a head at each end and two branched tails that run through the whole membrane, and a single layer of such lipids below.")
def lipids(c):
    c.view(0, W, 0, H)
    for x, name in zip(XS, ("a bacterium", "an archaeon", "with two heads"), strict=True):
        head(c, x, H - 0.13, name)
    for x, hand, ester, word in ((XS[0], 1, True, "ester"), (XS[1], -1, False, "ether")):
        y = top(c, x, TOP, hand, ester)
        for m in (-1, 1):
            tail(c, x + m * 0.13, y, 1.32, not ester)
        c.segment((x + (0.27 if ester else 0.19), TOP - 0.45), (x + 0.36, TOP - 0.45), color="accent", width=0.8)
        say(c, x + 0.38, TOP - 0.45, word, pos="right", color="accent")
    x = XS[2]
    y = top(c, x, TOP, -1, False)
    z = top(c, x, 1.30, 1, False, up=-1)
    for m in (-1, 1):
        tail(c, x + m * 0.13, y, z, True)
    for q in (TOP - 0.43, 1.30 + 0.43):
        c.segment((x + 0.19, q), (x + 0.36, q), color="accent", width=0.8)
        say(c, x + 0.38, q, "ether", pos="right", color="accent")
    for x, ends, branched, words in ((XS[0], False, False, "two layers"), (XS[1], False, True, "two layers"), (XS[2], True, True, "one layer")):
        layer(c, x, 0.68, ends, branched)
        say(c, x, 0.12, words)
