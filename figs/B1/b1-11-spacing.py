"""B1, Chapter 11, fig:b1-11-spacing (03-makers-of-oxygen.md). Three chains of Anabaena: the usual one, one with too much of the signal, one without it."""

import math

from _b1_11 import GREEN, say, w
from bhb.figlib import figure

W, H = w(1), 2.15
N = 26
ROWS = [("(a)", "the usual chain", (2, 13, 24)), ("(b)", "too much of the signal", ()), ("(c)", "no signal", (1, 2, 6, 11, 12, 13, 18, 20, 21))]


@figure("b1-11-spacing", size=(W, H), aspect="equal",
        alt="Three rows of cells like strings of beads. Row a, the usual chain: small green cells with a larger pale cell with a double outline at every eleventh place. Row b, too much of the signal: only small green cells. "
            "Row c, no signal: several pale cells, some of them side by side, at uneven distances.")
def spacing(c):
    c.view(0, W, 0, H)
    for k, (tag, words, pale) in enumerate(ROWS):
        y = H - 0.45 - 0.70 * k
        say(c, 0.02, y + 0.31, tag, pos="right")
        say(c, 0.32, y + 0.31, words, pos="right")
        pts = [(0.14 + (W - 0.28) / (N - 1) * i, y + 0.035 * math.sin(i / 2.6 + k)) for i in range(N)]
        for i, p in enumerate(pts):
            if i in pale:
                c.circle(p, 0.118, fill="white", color="ink", width=1.0)
                c.circle(p, 0.082, fill="white", color="ink", width=0.8)
            else:
                c.circle(p, 0.088, fill=GREEN, color="ink", width=0.7)
