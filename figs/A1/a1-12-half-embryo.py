"""A1, Chapter 12, fig:a1-12-half-embryo (section 5). The way of a whole embryo and the way of one free cell, as Driesch saw them."""

import numpy as np

from _a1_12 import CLEAR, CODE, lines, oval, pluteus, polar, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3
CELL = tint("accent", 0.62)
X = [0.5, 1.42, 2.38, 3.42]
HI, LO = 2.3, 0.88


def ring(c, x, y, r, n, a0=0.0, a1=360.0, fill=CELL, wide=0.11):
    """A ball of one sheet of cells in a cut, or a part of it."""
    d = (a1 - a0) / n
    for k in range(n):
        t = np.linspace(a0 + d * k, a0 + d * (k + 1), 6)
        c.polygon(np.array([polar(x, y, r, u) for u in t] + [polar(x, y, r - wide, u) for u in t[::-1]]), fill=fill, color="ink", width=0.6)


@figure("a1-12-half-embryo", size=(W, H), aspect="equal",
        alt="Two rows. Above, a whole embryo: two cells in a membrane, a half and a half of a ball of cells, a hollow ball, a larva with four arms. Below, one free cell: a"
            " single cell, half a ball that is open at one side, a smaller hollow ball, a smaller larva with four arms. At the right a crossed-out half larva.")
def half(c):
    c.view(0, W, 0, H)
    say(c, 0.05, 3.13, "a whole embryo", pos="right")
    say(c, 0.05, 1.5, "one free cell", pos="right")
    # above
    c.circle((X[0], HI), 0.34, fill=None, color="ink", width=0.6)
    for m in (-1, 1):
        c.polygon(oval(X[0] + 0.15 * m, HI, 0.15, 0.25), fill=CELL if m < 0 else CLEAR, color="ink", width=0.8)
    ring(c, X[1], HI, 0.33, 7, 90, 270, wide=0.17)
    ring(c, X[1], HI, 0.33, 7, -90, 90, fill=CLEAR, wide=0.17)
    ring(c, X[2], HI, 0.36, 14, 90, 270, wide=0.09)
    ring(c, X[2], HI, 0.36, 14, -90, 90, fill=CLEAR, wide=0.09)
    pluteus(c, X[3], HI, 0.95)
    # below
    c.polygon(oval(X[0], LO, 0.15, 0.25), fill=CELL, color="ink", width=0.8)
    ring(c, X[1] + 0.1, LO, 0.33, 7, 90, 270, wide=0.17)
    ring(c, X[2], LO, 0.285, 14, wide=0.09)
    pluteus(c, X[3], LO, 0.72, fill=CELL)
    for y in (HI, LO):
        for a, b in zip(X[:-1], X[1:], strict=True):
            c.path([(a + 0.4, y), (b - (0.4 if b < 3 else 0.46), y)], color="ink", width=1.0, arrow="->")
    for x, t in zip(X, (["two cells"], ["evening"], ["next", "morning"], ["days later"]), strict=True):
        lines(c, x, 0.28, t)
    # the other idea
    xx = 4.72
    c.segment((4.12, 0.45), (4.12, 2.85), color="muted", width=0.8, dash="dashed")
    lines(c, xx, 1.72, ["the old idea:", "half a larva"])
    pts = np.array([(0.0, -0.5), (0.10, -0.38), (0.22, -0.1), (0.36, 0.2), (0.44, 0.48), (0.37, 0.5), (0.24, 0.24), (0.165, 0.14), (0.155, 0.3), (0.14, 0.42), (0.085, 0.42), (0.07, 0.25), (0.0, 0.1)])
    c.polygon(np.array([(xx + 0.2 - 0.95 * u, LO + 0.05 + 0.95 * v) for u, v in pts]), fill="white", color="ink", width=0.8)
    for m in (-1, 1):
        c.segment((xx - 0.33, LO + 0.05 - 0.4 * m), (xx + 0.33, LO + 0.05 + 0.4 * m), color="ink", width=1.6)
