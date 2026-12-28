"""A1, Chapter 11, fig:a1-11-kopec (section 5). Three trials of Stefan Kopec with caterpillars of the gypsy moth, before and after."""

import numpy as np

from _a1_11 import PALE, caterpillar, line, moth_pupa, say, w
from bhb.figlib import figure

W, H = w(1), 3.20
YS = [2.46, 1.44, 0.42]
X0, X1 = 0.36, 2.16
P0, P1 = 3.22, 4.86


def cord(c, y, x0, x1, gap=None):
    for a, b in ((x0, x1),) if gap is None else ((x0, gap - 0.05), (gap + 0.05, x1)):
        c.path([(a, y - 0.055), (b, y - 0.055)], color="ink", width=1.6)
    for x in np.linspace(x0, x1, 9):
        if gap is None or abs(x - gap) > 0.07:
            c.circle((x, y - 0.055), 0.024, fill="ink", color=None)


def larva(c, x0, x1, y, **kw):
    caterpillar(c, np.stack([np.linspace(x0, x1, 121), np.full(121, y)], axis=1), 0.34, **kw)


def thread(c, x, y):
    c.path([(x, y - 0.15), (x, y + 0.15)], color="accent", width=2.8)
    line(c, (x, y + 0.15), (x + 0.07, y + 0.27), (x + 0.16, y + 0.25), color="accent", width=1.3)
    line(c, (x, y + 0.15), (x - 0.06, y + 0.28), (x - 0.14, y + 0.27), color="accent", width=1.3)


@figure("a1-11-kopec", size=(W, H), aspect="equal",
        alt="Three rows, each with a caterpillar at the left, an arrow, and the result at the right. Row 1, thread on day 7: the caterpillar has a tight thread round the "
            "middle; at the right the front half is a pupa with bands and the rear half is still a caterpillar. Row 2, thread some days later: both halves are "
            "pupa. Row 3, nerve cord cut: no thread, a gap in the cord line; at the right the whole body is a pupa.")
def kopec(c):
    c.view(0, W, 0, H)
    mid = (X0 + X1) / 2
    pm = (P0 + P1) / 2
    for k, (y, words) in enumerate(zip(YS, ("1  thread on day 7", "2  thread some days later", "3  nerve cord cut, no thread"), strict=True)):
        say(c, 0.02, y + 0.50, words, pos="right")
        larva(c, X0, X1, y)
        c.arrow((2.44, y), (2.98, y), width=1.6)
        if k < 2:
            cord(c, y, X0 + 0.12, X1 - 0.08)
            thread(c, mid, y)
        else:
            cord(c, y, X0 + 0.12, X1 - 0.08, mid)
    y = YS[0]
    larva(c, P0, P1 + 0.10, y, first=0.53)
    moth_pupa(c, P0 - 0.06, pm + 0.52, y, 0.34, last=0.62)
    thread(c, pm, y)
    say(c, P0 + 0.36, y + 0.50, "pupa")
    say(c, P1 - 0.36, y + 0.50, "caterpillar")
    y = YS[1]
    moth_pupa(c, P0 - 0.06, pm + 0.52, y, 0.34, last=0.62)
    moth_pupa(c, (pm - 0.62 * 4.92) / 0.38, 4.92, y, 0.34, first=0.62)
    thread(c, pm, y)
    say(c, P0 + 0.36, y + 0.50, "pupa")
    say(c, P1 - 0.36, y + 0.50, "pupa")
    y = YS[2]
    moth_pupa(c, P0 - 0.06, P1, y, 0.38)
    say(c, pm, y + 0.50, "pupa")
