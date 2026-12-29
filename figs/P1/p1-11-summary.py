"""P1, Chapter 11, fig:p1-11-summary (summary.md). The seed, the wait, the way."""

import numpy as np

from _p1_11 import COAT, STORE, WATER, acorn, bean, blade, coconut, head, lead, oval, parachute, samara, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.62
EDGES = [(0.02, 1.72), (1.80, 3.50), (3.58, W - 0.02)]


def seed(c, x):
    y = 1.42
    bean(c, x, y, 1.20, hilum=False, fill=COAT)
    bean(c, x, y, 1.08, hilum=False, fill=STORE)
    c.spline([(x - 0.42, y + 0.02), (x - 0.34, y - 0.14), (x - 0.20, y - 0.19), (x - 0.05, y - 0.10)], color="ink", width=5.4)
    c.spline([(x - 0.42, y + 0.02), (x - 0.34, y - 0.14), (x - 0.20, y - 0.19), (x - 0.05, y - 0.10)], color="white", width=3.6)
    blade(c, (x - 0.42, y + 0.0), 70, 0.24, 0.12, veins=0, width=0.7)
    say(c, x + 0.20, 2.02, "store")
    lead(c, (x + 0.20, 1.91), (x + 0.16, y + 0.10))
    say(c, x - 0.34, 0.86, "embryo")
    lead(c, (x - 0.34, 0.97), (x - 0.24, y - 0.17))
    say(c, x, 0.40, "a small plant")
    say(c, x, 0.20, "with food")


def wait(c, x):
    y = 1.68
    c.polygon(oval(x - 0.10, y, 0.42, 0.24), fill=COAT, color="ink", width=1.0)
    c.polygon(oval(x - 0.10, y, 0.12, 0.04), fill="white", color="ink", width=0.7)
    c.path([(x + 0.38, y - 0.18), (x + 0.38, y + 0.22)], color="ink", width=2.0)
    c.arrow((x + 0.74, y + 0.12), (x + 0.42, y + 0.03), color="water", width=1.4)
    say(c, x + 0.60, y - 0.30, "water")
    q = lambda v: sh.place(np.asarray(v, float), (x, 0.96), 14, 0.90)
    c.polygon(q([(-0.60, -0.08), (-0.36, -0.08), (-0.24, -0.19), (0.50, -0.19), (0.50, 0.19), (-0.24, 0.19), (-0.36, 0.08), (-0.60, 0.08)]), fill=STORE, color="ink", width=1.0)
    for u, v in ((-0.14, 0.05), (0.0, -0.08), (0.08, 0.08), (0.2, -0.02), (0.32, 0.09), (0.36, -0.10), (-0.10, -0.09), (0.21, 0.12)):
        c.polygon(q(sh.blob(0.035, 0.025, rough=0, n=14) + [u, v]), fill=COAT, color="ink", width=0.5)
    say(c, x, 0.40, "141 years")
    say(c, x, 0.20, "in the soil")


def way(c, x):
    parachute(c, x - 0.48, 1.90, 0.52, -6)
    samara(c, x - 0.02, 1.90, 0.66, 8)
    acorn(c, x, 1.34, 0.40, 12)
    coconut(c, x, 0.82, 0.62, 6)
    c.polygon([(x - 0.70, 0.56), (x + 0.70, 0.56), (x + 0.70, 0.72), (x - 0.70, 0.72)], fill=WATER, color=None)
    c.path([(x - 0.70, 0.72), (x + 0.70, 0.72)], color="water", width=1.1)
    say(c, x, 0.40, "wind, animals,")
    say(c, x, 0.20, "water")


@figure("p1-11-summary", size=(W, H), aspect="equal",
        alt="Three panels. The seed: a bean cut open, with a small embryo at the edge and a large store. The wait: a seed that keeps water out, and a bottle with seeds that waited 141 years in the soil. "
            "The way: a dandelion fruit, a maple fruit, an acorn and a coconut that floats.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The seed", "The wait", "The way"), (seed, wait, way), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
