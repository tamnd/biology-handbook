"""P1, Chapter 7, fig:p1-07-shade-swap (section 5). Tip and old leaves of fat hen in light or in shade, and the new leaf that follows [@yano2001]."""

import math

import numpy as np

from _p1_07 import GREEN, LEAF, SKIN, WALL, head, line, round_cell, say, tall_cell, turned, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.04
DARK = tint("ink", 0.72)


def goose(c, x, y, s, angle, fill=LEAF):
    """A leaf of fat hen: a stalk and a blade like a diamond with a few teeth."""
    half = [(0.0, 0.0), (0.22, 0.02), (0.30, 0.10), (0.44, 0.27), (0.50, 0.23), (0.60, 0.21), (0.66, 0.165), (0.76, 0.14), (0.82, 0.09), (0.92, 0.05), (1.0, 0.0)]
    p = np.vstack([half, (np.array(half) * [1, -1])[::-1][1:-1]])
    c.polygon(turned(p, (x, y), angle, s), fill=fill, color="ink", width=0.8)
    c.path(turned([(0.0, 0), (0.90, 0)], (x, y), angle, s), color="ink", width=0.6)


def plant(c, x, tip_dark):
    """A plant with old leaves below and a young tip. One of the two parts stands under a grey cover."""
    y0, y1 = 0.62, 2.42
    lo, hi = (1.98, 2.86) if tip_dark else (0.70, 1.86)
    c.rounded_rect(x - 0.62, lo, x + 0.62, hi, 0.06, fill=DARK, color="ink", width=0.8)
    c.segment((x - 0.62, y0), (x + 0.62, y0), color="ink", width=1.0)
    line(c, (x, y0), (x - 0.01, 1.5), (x, y1), color=GREEN, width=2.4)
    for y, s, a in ((1.00, 0.66, 0.40), (1.12, 0.66, math.pi - 0.35), (1.40, 0.62, 0.55), (1.52, 0.60, math.pi - 0.50)):
        goose(c, x, y, s, a)
    for y, s, a in ((2.16, 0.30, 0.75), (2.18, 0.30, math.pi - 0.75), (2.38, 0.22, 1.25), (2.38, 0.22, math.pi - 1.25)):
        goose(c, x, y, s, a, fill=tint("plastid", 0.78))
    ys = (1.62, 1.24) if tip_dark else (2.62, 2.24)
    for y in ys:
        c.arrow((x - 1.00, y + 0.16), (x - 0.68, y), color="accent", width=1.3)


def inside(c, x0, layers):
    """A piece of the new leaf, cut across."""
    x1, bot, top = x0 + 1.03, 0.98, 2.36
    for y0, y1 in ((top - 0.12, top), (bot, bot + 0.12)):
        for k in range(4):
            a = x0 + (x1 - x0) * k / 4
            c.polygon(turned(sh.blob((x1 - x0) / 8 - 0.004, 0.056, 0, n=36, power=4.0), (a + (x1 - x0) / 8, (y0 + y1) / 2), 0), fill=SKIN, color=WALL, width=0.8)
    high = 0.40 if layers == 2 else 0.52
    y = top - 0.13
    for _ in range(layers):
        for k in range(6):
            a = x0 + 0.01 + k * 0.170
            tall_cell(c, a, a + 0.158, y - high, y, n=8)
        y -= high + 0.012
    spots = ([(0.16, 0.24, 0.13, 0.095), (0.52, 0.27, 0.15, 0.10), (0.86, 0.23, 0.13, 0.095)] if layers == 2 else
             [(0.16, 0.25, 0.13, 0.10), (0.52, 0.22, 0.14, 0.085), (0.86, 0.27, 0.13, 0.11), (0.33, 0.49, 0.15, 0.10), (0.74, 0.51, 0.15, 0.09)])
    for k, (dx, dy, a, b) in enumerate(spots):
        round_cell(c, x0 + dx, bot + dy, a, b, n=6, seed=k)


@figure("p1-07-shade-swap", size=(W, H), aspect="equal",
        alt="Two plants of fat hen, each beside a cut through one of its new leaves. Left: a grey cover shades the young tip while light falls on the old leaves; the new leaf has two layers of tall "
            "cells. Right: the grey cover shades the old leaves while light falls on the tip; the new leaf has one layer of tall cells.")
def swap(c):
    c.view(0, W, 0.28, 0.28 + H)
    for x, dark, layers, t in ((0.90, True, 2, "tip in the shade"), (3.54, False, 1, "tip in the light")):
        head(c, x + 0.42, 3.18, t)
        plant(c, x, dark)
        x0 = x + 0.68
        inside(c, x0, layers)
        c.path([(x + 0.10, 2.52), (x + 0.75, 2.52), (x + 0.85, 2.42)], color="ink", width=0.6)
        say(c, x0 + 0.50, 0.80, "the new leaf:")
        say(c, x0 + 0.50, 0.60, "two tall layers" if layers == 2 else "one tall layer")
        say(c, x, 0.40, "old leaves lit" if dark else "old leaves shaded")
