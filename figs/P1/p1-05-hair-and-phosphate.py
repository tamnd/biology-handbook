"""P1, Chapter 5, fig:p1-05-hair-and-phosphate (section 3). The soil that a bare and a hairy root have emptied of phosphate after five days, to scale.

Per metre of root the examples give 0.329 and 1.23 cubic centimetres. As full rings round a root of 0.145 mm these reach the radii computed below."""

import math

import numpy as np

from _p1_05 import PALE, oval, ray, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
PW, PH = 2.60, 2.62
S = 1.52            # inches for a millimetre
R0 = 0.145
RINGS = [math.sqrt(R0 ** 2 + v / math.pi) for v in (0.329, 1.23)]   # mm: cubic mm for each mm of root
M = (PW / 2, 1.36)


def draw(c, ring, hairs):
    rs = sh.rng("p1-05", "phosphate")
    pts = []
    for i in range(27):
        for j in range(26):
            p = np.array([0.05 + 0.10 * i + rs.uniform(-0.03, 0.03), 0.06 + 0.10 * j + rs.uniform(-0.03, 0.03)])
            if 0.02 < p[0] < PW - 0.02 and 0.03 < p[1] < PH - 0.03:
                pts.append(p)
    for p in pts:
        if np.hypot(*(p - M)) > ring * S + 0.015 and not (p[1] < 0.42 and p[0] > PW - 1.05):
            c.circle(tuple(p), 0.017, fill="ink", color=None, n=10)
    c.polygon(oval(*M, ring * S, n=72), color="ink", width=0.9, dash="dashed")
    if hairs:
        for k in range(16):
            a = 11 + 22.5 * k
            q = [ray(M, a, R0 * S * 0.9), ray(M, a + (-1) ** k * 2, (R0 + 0.25) * S), ray(M, a, (R0 + 0.5) * S - 0.01)]
            c.polygon(sh.tube(sh.spline(q, 8), 0.028), fill="white", color="ink", width=0.5)
    c.polygon(oval(*M, R0 * S), fill=PALE, color="ink", width=1.0)
    x = PW - 0.12
    c.path([(x - 0.5 * S, 0.12), (x, 0.12)], color="ink", width=2.0)
    say(c, x - 0.25 * S, 0.28, "0.5 mm")


@figure("p1-05-hair-and-phosphate", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two cross cuts of a root in soil, at the same scale. Soil that still holds phosphate is dotted. Left: a bare root with a narrow empty ring around it, out to 0.36 "
            "millimetres from the middle. Right: the same root with hairs, and the empty ring reaches out to 0.64 millimetres, as far as the tips of the hairs. A scale bar shows "
            "0.5 millimetres.")
def hair(a, b):
    for c, ring, h in ((a, RINGS[0], False), (b, RINGS[1], True)):
        c.view(0, PW, 0, PH)
        draw(c, ring, h)
    a.caption = "a bare root"
    b.caption = "a root with hairs"
