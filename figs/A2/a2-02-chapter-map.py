"""A2, Chapter 2, fig:a2-02-chapter-map. The six sections in three groups, with a small picture in each box."""

import math

import numpy as np

from _a2_02 import CODE, FAINT, GREY, PALE, RED, SHADE, Plot, bell, closed, dial, head, line, oval, put, say, sh, snow, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A map with six numbered boxes in three groups. A loop that holds: 1 frost and 37 degrees, 2 sensor and answer, 3 the error that stays, 4 the way back. A loop that pushes on: 5 birth and clotting. The limits:"
       " 6 what normal means. Arrows lead from the first group to the other two. Each box holds a small picture.")
W, H = w(1), 3.1
BW, BH = 1.42, 1.02


def group(c, x0, y0, x1, y1, name):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=FAINT, color="muted", width=0.7)
    head(c, (x0 + x1) / 2, y1 - 0.14, name)


def box(c, x, y, n, words):
    """A white box with its lower left corner at (x, y), a number and one line of words at its foot."""
    c.polygon([(x, y), (x + BW, y), (x + BW, y + BH), (x, y + BH)], fill="white", color="ink", width=0.9)
    c.circle((x + 0.15, y + BH - 0.15), 0.10, fill="accent", color=None)
    say(c, x + 0.15, y + BH - 0.15, n, color="white")
    say(c, x + BW / 2, y + 0.13, words)


def glass(c, x, y):
    c.path([(x, y), (x, y + 0.50)], width=6.0)
    c.path([(x, y), (x, y + 0.50)], color="white", width=4.2)
    c.path([(x, y), (x, y + 0.34)], color="accent", width=2.6)
    c.circle((x, y), 0.085, fill="accent", color="ink", width=0.9)


@figure("a2-02-chapter-map", size=(W, H), alt=ALT)
def chart(c):
    c.view(0, W, 0, H)
    group(c, 0.02, 0.15, 3.22, 2.95, "a loop that holds")
    group(c, 3.62, 1.62, 5.27, 2.95, "a loop that pushes on")
    group(c, 3.62, 0.15, 5.27, 1.48, "the limits")
    for x, y, n, words in ((0.12, 1.60, "1", "frost and 37 °C"), (1.70, 1.60, "2", "sensor and answer"), (0.12, 0.28, "3", "the error stays"), (1.70, 0.28, "4", "the way back"), (3.735, 1.68, "5", "birth, clotting"), (3.735, 0.21, "6", "what is normal")):
        box(c, x, y, n, words)
    for x, y, r in ((0.55, 2.22, 0.12), (0.42, 1.98, 0.08), (1.24, 2.40, 0.09), (1.30, 2.05, 0.12)):
        snow(c, x, y, r)
    glass(c, 0.92, 1.95)
    dial(c, 2.10, 2.17, 0.22, -60, gap=True)
    c.spline([(2.38, 2.30), (2.56, 2.34), (2.74, 2.28)], color="accent", width=1.6, arrow="->")
    q = put(2.84, 2.12, 0.62)
    c.polygon(q(closed((-0.30, 0), (-0.16, 0.12), (0.0, 0.15), (0.16, 0.12), (0.30, 0), (0.16, -0.12), (0.0, -0.15), (-0.16, -0.12))), fill=RED, color="ink", width=1.0)
    for v in (-0.05, 0.0, 0.05):
        line(c, *q([(-0.20, 0.6 * v), (0, v), (0.20, 0.6 * v)]), width=0.5)
    p = Plot(c, (0.42, 1.40, 0.60, 1.12), (0, 10), (0, 1.25))
    p.level(0.12)
    p.draw(lambda t: 0.12 if t < 1 else 0.12 + 0.8 * (1 - math.exp(-(t - 1) / 1.6)), 0, 10)
    c.path([p.at(8.6, 0.15), p.at(8.6, 0.88)], width=0.9, arrow="<->")
    p = Plot(c, (2.02, 2.98, 0.60, 1.12), (0, 10), (0, 1.25))
    p.level(0.12)
    p.draw(lambda t: 0.12 + (1.0 if t < 1.5 else math.exp(-(t - 1.5) / 1.9)), 0, 10)
    p = Plot(c, (4.05, 5.00, 2.00, 2.52), (0, 10), (0, 1.1))
    p.level(0, dash="solid")
    p.draw(lambda t: 0.0105 * math.exp(0.65 * t) if t < 7 else math.exp(-3.5 * (t - 7)) * 0.0105 * math.exp(4.55), 0, 10)
    p = Plot(c, (4.05, 5.00, 0.53, 1.06), (-3, 3), (0, 1.1))
    bell(p, 0, 1, -3, 3, -1.96, 1.96)
    p.level(0, dash="solid")
    for y0, y1 in ((2.10, 2.10), (0.80, 0.80)):
        c.path([(3.26, y0), (3.58, y1)], width=1.6, arrow="->")
