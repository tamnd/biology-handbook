"""B1, Chapter 16, fig:b1-16-rind (section 2). A cheese rind as a succession, after the natural rind of Wolfe and others (2014)."""

import math

import numpy as np

from _b1_16 import CHEESE, GREY, PALE, ball, head, rod, say, w, yeast
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
PANELS = 4           # one panel for each step of mech:b1-16-rind-succession
P = 1.24
GAP = (W - 0.04 - 4 * P) / 3
S, LOW, TOPY = 1.30, 0.72, 2.40
THREAD = tint("ink", 0.35)


def thread(c, x, y, h, lean, spores=False, width=1.3):
    pts = [(x, y), (x + 0.3 * lean, y + 0.4 * h), (x + 0.6 * lean, y + 0.75 * h), (x + lean, y + h)]
    c.spline(pts, color=THREAD, width=width, cap="round")
    if spores:
        sg = 1 if h > 0 else -1
        for d in (-0.06, 0.0, 0.06):
            for k in range(3):
                c.circle((x + lean + d * (1 + 0.4 * k), y + h + sg * (0.04 + 0.045 * k)), 0.018, fill="white", color="ink", width=0.5)


@figure("b1-16-rind", size=(W, H), aspect="equal",
        alt="Four cuts through the surface of a cheese, with air above. Day 0: a bare surface with a few round cells below. Week 1: ovals and some balls in a thin "
            "layer. Weeks 2 to 4: mould threads grow into the cheese and above it. Weeks 5 to 9: a thick rind with threads, spores and rods in the accent colour. A "
            "bar below gets paler, from sour to nearly neutral.")
def rind(c):
    c.view(0, W, 0, H)
    rs = sh.rng("b1-16", "rind")
    for k, name in enumerate(("day 0", "week 1", "weeks 2 to 4", "weeks 5 to 9")):
        x0 = 0.02 + k * (P + GAP)
        x1 = x0 + P
        c.polygon([(x0, LOW), (x1, LOW), (x1, S), (x0, S)], fill=CHEESE, color=None)
        for _ in range(16):
            u, v = rs.uniform(x0 + 0.06, x1 - 0.06), rs.uniform(LOW + 0.06, S - 0.10)
            if k < 2 or v < S - 0.30:
                ball(c, u, v, 0.024, fill="white", width=0.4)
        c.segment((x0, S), (x1, S), color="ink", width=1.0)
        if k == 1:
            for j in range(8):
                yeast(c, x0 + 0.13 + 0.14 * j, S + 0.055, 0.13, float(rs.uniform(-25, 25)), j % 3 == 0, fill=PALE, width=0.6)
            for j in range(5):
                ball(c, x0 + 0.20 + 0.21 * j, S + 0.145, 0.032, fill=GREY, width=0.4)
        if k == 2:
            for j in range(9):
                yeast(c, x0 + 0.10 + 0.13 * j, S + 0.055, 0.12, float(rs.uniform(-25, 25)), False, fill=PALE, width=0.6)
            for u, h, l in ((0.16, 0.42, 0.06), (0.36, 0.55, -0.05), (0.60, 0.50, 0.07), (0.82, 0.58, -0.04), (1.02, 0.44, 0.06)):
                thread(c, x0 + u, S, h, l)
                thread(c, x0 + u, S, -0.55 * h, -l, width=1.0)
        if k == 3:
            c.polygon([(x0, S), (x1, S), (x1, S + 0.17), (x0, S + 0.17)], fill=tint("muted", 0.88), color=None)
            for u, h, l, s in ((0.14, 0.62, 0.05, True), (0.32, 0.48, -0.06, False), (0.50, 0.70, 0.04, True), (0.72, 0.50, 0.05, False), (0.90, 0.66, -0.04, True), (1.08, 0.50, 0.05, False)):
                thread(c, x0 + u, S, h, l, s)
                thread(c, x0 + u, S, -0.60 * h, -l, width=1.0)
            for j in range(9):
                rod(c, x0 + 0.12 + 0.125 * j, S + 0.05 + 0.08 * (j % 2), 0.12, 0.05, float(rs.uniform(-40, 40)), fill="accent", width=0.4)
        c.path([(x0, LOW), (x1, LOW), (x1, TOPY), (x0, TOPY)], closed=True, color="muted", width=0.8)
        head(c, x0 + 0.08, H - 0.14, str(k + 1), pos="right")
        say(c, x0 + 0.24, H - 0.14, name, pos="right")
    n = 60
    for i in range(n):
        a, b = 0.02 + (W - 0.04) * i / n, 0.02 + (W - 0.04) * (i + 1) / n
        c.polygon([(a, 0.36), (min(b + 0.02, W - 0.02), 0.36), (min(b + 0.02, W - 0.02), 0.54), (a, 0.54)], fill=tint("ink", float(np.interp(i / n, (0.12, 0.55), (0.30, 0.95)))), color=None)
    c.path([(0.02, 0.36), (W - 0.02, 0.36), (W - 0.02, 0.54), (0.02, 0.54)], closed=True, color="ink", width=0.7)
    say(c, 0.02, 0.18, "surface sour", pos="right")
    say(c, W - 0.02, 0.18, "surface nearly neutral", pos="left")
