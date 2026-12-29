"""B1, Chapter 12, fig:b1-12-meal-strip (section 3). One meal in a slipper animalcule: fill, acid, cut, empty."""

import math

import numpy as np

from _b1_12 import CODE, CELL, MOUTH, bar, lead, oval, say, slipper, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.55
LONG = 2.36
X, Y = 1.29, 0.53


def dash(c, x, y, t, broken=False, long=0.050):
    d = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))]) * long / 2
    p = np.array([x, y])
    if broken:
        for u in (-0.75, 0.75):
            c.path([p + d * (u - 0.22) * 1.2, p + d * (u + 0.22) * 1.2], color="ink", width=1.0)
    else:
        c.path([p - d, p + d], color="ink", width=1.2)


def food(c, x, y, r, n, broken=False, seed=0):
    rs = sh.rng("meal", seed)
    room = sh.Room(oval(x, y, r * 0.80), 0.004)
    for p in room.scatter(rs, n, r * 0.44):
        dash(c, *p, rs.uniform(0, 180), broken, 0.034)


def bubble(c, x, y, r, fill):
    c.polygon(oval(x, y, r), fill=fill, color="ink", width=1.0)


@figure("b1-12-meal-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four outlines of the same slipper-shaped cell, each with its mouth furrow. Panel a: bacteria stream into the mouth and a round "
            "vacuole with white ground swells at its end. Panel b: the vacuole has left the mouth, is smaller and is dark. Panel c: the vacuole is on the other side "
            "of the cell, larger and light, with small enzyme bubbles beside it and broken food inside. Panel d: the vacuole has reached the skin near the rear and "
            "empties to the outside.")
def strip(a, b, d, e):
    qs = []
    for c in (a, b, d, e):
        c.view(0, 2.58, 0.02, 0.90)
        qs.append(slipper(c, X, Y, LONG, cilia=0.026, hair=0.5, width=0.9))
    # a: the food vacuole swells at the end of the throat
    m = qs[0]([MOUTH])[0]
    at = (m[0] - 0.075, m[1] + 0.02)
    bubble(a, *at, 0.092, "white")
    food(a, *at, 0.092, 7, seed=1)
    for u, v, t in ((0.18, -0.052, 12), (0.225, -0.038, 5), (0.27, -0.050, 0), (0.315, -0.034, -8), (0.36, -0.062, 4), (0.40, -0.085, -20), (0.45, -0.075, 25), (0.36, -0.092, 10)):
        dash(a, *qs[0]([(u, v)])[0], t)
    say(a, 2.56, 0.13, "bacteria", pos="left")
    lead(a, (2.18, 0.22), (2.16, 0.33))
    a.caption = "fill"
    # b: small, dark, on the way to the rear
    p = qs[1]([(-0.20, -0.045)])[0]
    bubble(b, *p, 0.058, tint("ink", 0.30))
    b.path([(m[0] - 0.08, m[1] - 0.01), (p[0] + 0.10, p[1] - 0.005)], color="accent", width=1.3, arrow="->")
    say(b, 0.02, 0.13, "acid", pos="right")
    lead(b, (0.37, 0.17), (p[0] - 0.05, p[1] - 0.03))
    b.caption = "acid"
    # c: on the other side, large and light
    p = qs[2]([(-0.205, 0.022)])[0]
    bubble(d, *p, 0.112, "white")
    food(d, *p, 0.112, 9, broken=True, seed=3)
    for u, v in ((0.135, 0.06), (0.15, -0.03), (0.11, -0.10), (-0.035, -0.150), (-0.115, -0.10)):
        bubble(d, p[0] + u, p[1] + v, 0.024, "accent")
    say(d, 0.02, 0.13, "enzymes", pos="right")
    lead(d, (0.46, 0.21), (p[0] - 0.14, p[1] - 0.115))
    d.caption = "cut"
    # d: open at the skin near the rear
    s = qs[3]([(-0.32, -0.086)])[0]
    r, up = 0.080, 0.062
    e.polygon(oval(s[0], s[1] + up, r), fill="white", color=None)
    e.polygon([(s[0] - 0.045, s[1] - 0.075), (s[0] + 0.045, s[1] - 0.075), (s[0] + 0.045, s[1] + 0.03), (s[0] - 0.045, s[1] + 0.03)], fill="white", color=None)
    t = np.radians(np.linspace(-55, 235, 60))
    e.path(np.stack([s[0] + r * np.cos(t), s[1] + up + r * np.sin(t)], axis=1), color="ink", width=1.0)
    for x, y, u in ((0.0, 0.09, 20), (-0.025, 0.03, 80), (0.02, -0.03, 60), (-0.03, -0.09, 10), (0.05, -0.11, 100), (-0.09, -0.13, 40), (0.0, -0.16, 0)):
        dash(e, s[0] + x, s[1] + y, u, True, 0.034)
    say(e, 0.66, 0.13, "waste", pos="right")
    e.caption = "empty"
