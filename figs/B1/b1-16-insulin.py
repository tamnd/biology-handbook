"""B1, Chapter 16, fig:b1-16-insulin (section 5). From a message to a hormone, in principle. The chains have 21 and 30 beads; the bridges are A7-B7, A20-B19 and A6-A11 (UniProt P01308)."""

import math

import numpy as np

from _b1_16 import FAINT, GREY, PALE, WATER, bubbles, head, rod, say, tank, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.35
PANELS = 4           # one panel for each step of mech:b1-16-gene-to-hormone
X = (0.50, 1.55, 2.62)


def ring(c, x, y, r, width=1.8):
    c.circle((x, y), r, fill=None, color="ink", width=width)
    a = np.radians(np.linspace(35, 145, 20))
    c.path(np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), color="accent", width=width * 2.0)


@figure("b1-16-insulin", size=(W, H), aspect="equal",
        alt="Four panels. 1, the message: a small ring of DNA with one arc in the accent colour. 2, the cell: a rod shaped bacterium with its own loop of DNA and "
            "three small rings. 3, the tank: many small rods, a stirrer, air bubbles and a cooling jacket. 4, the hormone: a chain of 21 beads and a chain of 30, "
            "joined by two bridges, and a third bridge inside the short chain.")
def insulin(c):
    c.view(0, W, 0, H)
    for k, (x, name) in enumerate(((X[0], "message"), (X[1], "cell"), (X[2], "tank"), (4.28, "hormone"))):
        head(c, x - 0.40, H - 0.13, str(k + 1))
        say(c, x + 0.04, H - 0.13, name)
    ring(c, X[0], 1.15, 0.26, 2.2)
    # the cell, upright
    x, y = X[1], 1.15
    rod(c, x, y, 1.45, 0.62, 90, fill=FAINT, width=1.6)
    t = np.linspace(0, 2 * math.pi, 200)
    r = 0.15 + 0.05 * np.sin(7 * t)
    c.path(np.stack([x + 0.95 * r * np.cos(t), y - 0.22 + 1.9 * r * np.sin(t)], axis=1), closed=True, color=GREY, width=1.2)
    for a, b in ((-0.12, 0.40), (0.13, 0.34), (0.0, 0.56)):
        ring(c, x + a, y + b, 0.065, 1.1)
    # the tank
    x = X[2]
    c.rounded_rect(x - 0.42, 0.46, x + 0.42, 1.62, 0.14, fill=tint("muted", 0.70), color="ink", width=1.0)
    tank(c, x - 0.33, 0.40, x + 0.33, 1.88, 0.80)
    rs = sh.rng("b1-16", "tank")
    for _ in range(60):
        rod(c, rs.uniform(x - 0.25, x + 0.25), rs.uniform(0.50, 1.52), 0.075, 0.030, float(rs.uniform(0, 180)), fill=GREY, color=None)
    bubbles(c, x - 0.25, x + 0.25, 0.48, 1.52, 18, "tb", 0.018)
    c.path([(x, 1.98), (x, 0.66)], color="ink", width=1.4)
    for v in (0.66, 1.10):
        c.path([(x - 0.15, v), (x + 0.15, v)], color="ink", width=2.6)
    for a, b in ((X[0] + 0.32, X[1] - 0.36), (X[1] + 0.36, X[2] - 0.46), (X[2] + 0.46, X[2] + 0.72)):
        c.arrow((a, 1.15), (b, 1.15), color="ink", width=1.4)
    # the hormone
    st, ro = 0.0605, 0.028
    bx, by, ay = 3.42, 0.86, 1.30
    A = [(bx + st * k, ay) for k in range(21)]
    B = [(bx + st * k, by) for k in range(30)]
    c.path([A[6], B[6]], color="ink", width=1.6)
    c.path([A[19], B[18]], color="ink", width=1.6)
    c.path([A[5], (A[5][0], ay + 0.14), (A[10][0], ay + 0.14), A[10]], color="ink", width=1.6)
    for p in A + B:
        c.circle(p, ro, fill="accent", color="ink", width=0.4)
    say(c, bx, ay + 0.34, "A chain, 21", pos="right")
    say(c, bx, by - 0.24, "B chain, 30", pos="right")
    say(c, X[2], 0.20, "cooling jacket")
    c.path([(X[2] - 0.38, 0.30), (X[2] - 0.38, 0.52)], color="ink", width=0.6)
