"""P1, Chapter 10, fig:p1-10-refused (04-pollen-refused.md). Pollen of a father with S1 and S2 on three pistils."""

import numpy as np

from _p1_10 import LEAF, ONE, TWO, YOUNG, cross, loop, oval, say, tip_of, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.30
PW, PH = round((W - 0.4) / 3, 3), H - 0.26


def pistil(c, marks, stopped):
    x = PW / 2
    half = [(0.44, 2.56), (0.47, 2.44), (0.38, 2.34), (0.24, 2.20), (0.21, 1.90), (0.21, 1.40), (0.24, 1.18), (0.40, 0.98), (0.47, 0.66), (0.38, 0.32), (0.14, 0.16)]
    right = sh.spline(half, 10)
    out = np.vstack([right, (right * (-1, 1))[::-1]]) + (x, 0)
    c.polygon(out, fill=YOUNG, color="ink", width=1.1)
    c.path([(x - 0.44, 2.56), (x + 0.44, 2.56)], color="ink", width=2.2)
    c.polygon(oval(x, 0.64, 0.34, 0.36), fill="white", color="ink", width=0.7)
    # two ovules on stalks from the middle
    for m in (1, -1):
        c.path([(x, 0.36), (x + 0.10 * m, 0.42), (x + 0.16 * m, 0.52)], color="ink", width=1.0)
        c.polygon(oval(x + 0.165 * m, 0.66, 0.12, 0.155), fill=TWO, color="ink", width=0.8)
        c.polygon(oval(x + 0.165 * m, 0.70, 0.06, 0.08), fill=ONE, color="ink", width=0.6)
    for k, m in ((0, -1), (1, 1)):
        gx = x + 0.22 * m
        end = (x + 0.10 * m, 1.62) if stopped[k] else (x + 0.165 * m, 0.80)
        way = [(gx, 2.62), (x + 0.12 * m, 2.30), (x + 0.10 * m, 1.95), end] if stopped[k] else [(gx, 2.62), (x + 0.12 * m, 2.30), (x + 0.10 * m, 1.80), (x + 0.10 * m, 1.20), end]
        tip_of(way, 0.075, ONE, c, width=0.7)
        c.circle((gx, 2.72), 0.135, fill=tint("series2", 0.60), color="ink", width=0.9)
        c.label((gx, 2.72), str(k + 1), pos="center")
        if stopped[k]:
            cross(c, end[0] + 0.0, end[1] - 0.07, 0.085, 2.2)
    # the two versions of the pistil
    for n, m in zip(marks, (-1, 1), strict=True):
        u = x + 0.47 * m
        c.rounded_rect(u - 0.12, 1.66, u + 0.12, 1.92, 0.03, fill="white", color="ink", width=1.0)
        c.label((u, 1.79), str(n), pos="center")
        c.path([(u - 0.12 * m, 1.79), (x + 0.21 * m, 1.79)], color="ink", width=0.6)


@figure("p1-10-refused", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three pistils side by side. On each stigma lie two grains of the same father, marked 1 and 2. Panel a: the pistil has marks 1 and 2, and both tubes stop in the "
            "style with a cross. Panel b: the pistil has marks 1 and 3, the tube of grain 1 stops with a cross and the tube of grain 2 reaches the ovule. Panel c: the pistil has "
            "marks 3 and 4, and both tubes reach the ovary.")
def refused(a, b, d):
    for c, marks, stopped, words in ((a, (1, 2), (True, True), "its own pistil"), (b, (1, 3), (True, False), "one in common"), (d, (3, 4), (False, False), "none in common")):
        c.view(0, PW, 0.10, 0.10 + PH - 0.12)
        pistil(c, marks, stopped)
        c.caption = words
