"""A2, Chapter 15, fig:a2-15-two-ways (section 2). One meiosis with two ways of sharing the cell. One pair of chromosomes stands for the 23 pairs."""

import numpy as np

from _a2_15 import FAINT, MULLER, SHADE, WOLFF, head, num, say, sperm, w
from bhb.figlib import figure

PANELS = 4           # the four columns are the four steps
W, H = w(1), 3.50
X = (0.62, 1.88, 3.22, 4.60)


def rod(c, x, y, s, color):
    c.spline([(x - 0.03 * s, y - s / 2), (x + 0.02 * s, y), (x - 0.03 * s, y + s / 2)], color=color, width=1.7, cap="round")


def cross(c, x, y, s, color):
    for d in (-1, 1):
        c.spline([(x + 0.30 * s * d, y - s / 2), (x + 0.05 * s * d, y), (x + 0.30 * s * d, y + s / 2)], color=color, width=1.7, cap="round")


def cell(c, x, y, r, what="", s=0.15, fill=SHADE):
    c.circle((x, y), r, fill=fill, color="ink", width=1.0)
    if what == "pair":
        cross(c, x - 0.062, y, s, WOLFF)
        cross(c, x + 0.062, y, s, MULLER)
    elif what:
        (cross if what[0] == "x" else rod)(c, x, y, s, WOLFF if what[1] == "b" else MULLER)


@figure("a2-15-two-ways", size=(W, H), aspect="equal",
        alt="Two rows with the same four steps from left to right: start, first division, second division, end. Upper row, sperm: one round cell, then two of the same size, then four small ones, "
            "then four sperm with tails, with the words: about 64 days. Lower row, egg: one round cell, then a large cell with one small body, then a large cell with a sperm at its edge and two small bodies, "
            "then one large egg cell, with the words: 12 to 50 years of waiting, then some hours.")
def two_ways(c):
    c.view(0, W, 0, H)
    for k, (x, words) in enumerate(zip(X, ("start", "1st division", "2nd division", "end"))):
        num(c, x - 0.46, H - 0.13, k + 1)
        head(c, x - 0.34, H - 0.13, words, pos="right")
    for y0, y1 in ((1.80, 3.18), (0.03, 1.72)):
        c.rounded_rect(0.02, y0, W - 0.02, y1, 0.07, fill=FAINT, color=None)
    head(c, 0.12, 3.03, "Sperm:", pos="right")
    say(c, 0.86, 3.03, "about 64 days", pos="right")
    y = 2.37
    cell(c, X[0], y, 0.19, "pair")
    for d, col in ((0.26, "xb"), (-0.26, "xo")):
        cell(c, X[1], y + d, 0.155, col)
    for d, col in ((0.40, "rb"), (0.135, "rb"), (-0.135, "ro"), (-0.40, "ro")):
        cell(c, X[2], y + d, 0.112, col, 0.12)
        sperm(c, X[3] - 0.20, y + d, 0.62, 180)
    c.arrow((X[0] + 0.30, y), (X[1] - 0.26, y), color="ink", width=1.3)
    c.arrow((X[1] + 0.27, y), (X[2] - 0.24, y), color="ink", width=1.3)
    c.arrow((X[2] + 0.24, y), (X[3] - 0.36, y), color="ink", width=1.3)

    head(c, 0.12, 1.57, "Egg:", pos="right")
    say(c, 0.58, 1.57, "12 to 50 years of waiting, then some hours", pos="right")
    y = 0.72
    cell(c, X[0], y, 0.26, "pair")
    big = 0.40
    for k in (1, 2, 3):
        cell(c, X[k], y, big, ("xb", "rb", "rb")[k - 1], 0.17)
    edge = big + 0.075
    p = lambda k, deg, q: (X[k] + q * np.cos(np.radians(deg)), y + q * np.sin(np.radians(deg)))
    cell(c, *p(1, 62, edge), 0.095, "xo", 0.10)
    cell(c, *p(2, 52, edge), 0.095, "xo", 0.10)
    cell(c, *p(2, 88, edge), 0.085, "rb", 0.10)
    sperm(c, *p(2, 146, big + 0.02), 0.40, -34)
    for deg, r in ((52, 0.095), (88, 0.085)):
        q = p(3, deg, edge)
        c.circle(q, r, fill="white", color="muted", width=0.9, dash="dotted")
    c.arrow((X[0] + 0.33, y), (X[1] - 0.48, y), color="ink", width=1.3)
    c.arrow((X[1] + 0.47, y), (X[2] - 0.48, y), color="ink", width=1.3)
    c.arrow((X[2] + 0.47, y), (X[3] - 0.48, y), color="ink", width=1.3)
    say(c, X[0], 0.17, "before birth")
    say(c, X[1], 0.17, "after the wait")
    say(c, X[2], 0.17, "a sperm enters")
    say(c, X[3], 0.17, "one egg")
