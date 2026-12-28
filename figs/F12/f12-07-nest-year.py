"""F12, Chapter 7, fig:f12-07-nest-year (02-a-wasp-at-the-glass.md). One year of a nest of the common wasp in a land with a cold winter."""

import numpy as np

from _f12_07 import FAINT, GREY, LIGHT, PALE, RED, SOFT, closed, glass, line, nest, oval, put, w, wasp
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = 2.55, 1.42


def ground(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.01, 0.01, W - 0.01, H - 0.01, 0.06, color="muted", width=0.6, fill="white")


def beam(c, x0, x1):
    c.polygon([(x0, H - 0.17), (x1, H - 0.17), (x1, H - 0.03), (x0, H - 0.03)], fill=PALE, color="ink", width=0.8)
    for y in (0.08, 0.12):
        line(c, (x0 + 0.05, H - y), ((x0 + x1) / 2, H - y - 0.012), (x1 - 0.05, H - y), width=0.4)


def worm(c, x, y, s):
    p = sh.spline([(x - 0.5 * s, y), (x - 0.2 * s, y + 0.10 * s), (x + 0.15 * s, y - 0.02 * s), (x + 0.5 * s, y + 0.06 * s)], 8)
    c.polygon(sh.tube(p, 0.20 * s), fill=RED, color="ink", width=0.7)
    for i in (5, 9, 13, 17, 21):
        c.path([p[i] + [0, 0.09 * s], p[i] + [0, -0.09 * s]], color="ink", width=0.4)


@figure("f12-07-nest-year", size=(w(1), 3.55), panels=4, cols=2, aspect="equal",
        alt="Four panels. a, spring: one large wasp on a paper nest of five cells. b, early summer: a round nest with many wasps, and one brings a "
            "caterpillar. c, late summer: a larger nest, and three wasps fly to a glass with a sweet drink. d, winter: a torn, empty nest, and one "
            "large wasp under bark.")
def year(a, b, d, e):
    for c in (a, b, d, e):
        ground(c)
    # spring: five cells on a stalk, and the queen
    beam(a, 0.35, 2.2)
    x0, top = 0.72, 1.02
    a.path([(1.22, H - 0.17), (1.22, top)], color="ink", width=2.6)
    for i in range(5):
        x = x0 + 0.2 * i
        a.polygon([(x, top), (x + 0.2, top), (x + 0.2, top - 0.27), (x + 0.1, top - 0.31), (x, top - 0.27)], fill=LIGHT, color="ink", width=0.9)
        a.polygon(oval(x + 0.1, top - 0.09, 0.028, 0.055), fill="white", color="ink", width=0.7)
    wasp(a, put(1.27, 0.36, 0.80), 0.85, mark=False)
    a.caption = "spring: one queen"
    # early summer
    beam(b, 0.15, 1.35)
    b.path([(0.75, H - 0.17), (0.75, 1.17)], color="ink", width=3.2)
    nest(b, 0.75, 0.70, 0.46, 3)
    for x, y, t in ((0.62, 0.84, 0), (0.92, 0.62, 180), (0.60, 0.50, 10), (0.20, 0.26, 20), (1.48, 1.18, 180), (1.20, 0.22, 180)):
        wasp(b, put(x, y, 0.28, t if t != 180 else 0, t == 180), 0.38, mark=False)
    wasp(b, put(1.90, 0.88, 0.62, 0, True), 0.7, mark=False)
    worm(b, 1.86, 0.62, 0.40)
    b.arrow((1.52, 0.72), (1.27, 0.72), color="accent", width=1.6)
    b.caption = "early summer: meat for the young"
    # late summer
    beam(d, 0.10, 1.35)
    d.path([(0.70, H - 0.17), (0.70, 1.20)], color="ink", width=3.2)
    nest(d, 0.70, 0.64, 0.57, 5)
    for x, y, m in ((0.55, 0.90, 0), (0.86, 0.92, 1), (0.45, 0.62, 1), (0.80, 0.62, 0), (0.62, 0.36, 0), (0.93, 0.44, 1), (0.19, 1.13, 0), (0.18, 0.14, 0), (1.22, 0.14, 1)):
        wasp(d, put(x, y, 0.26, 0, bool(m)), 0.36, mark=False)
    glass(d, 2.18, 0.10, 0.42, 0.62)
    wasp(d, put(2.02, 0.86, 0.36), 0.48, mark=False)
    wasp(d, put(1.66, 1.10, 0.36, -15), 0.48, mark=False)
    wasp(d, put(1.62, 0.70, 0.36, -5), 0.48, mark=False)
    d.path(sh.spline([(1.30, 0.88), (1.46, 0.90), (1.62, 0.90), (1.80, 0.88)], 8), color="accent", width=1.6, arrow="->")
    d.caption = "late summer: sugar for the adults"
    # winter
    beam(e, 0.12, 1.30)
    e.path([(0.68, H - 0.17), (0.68, 1.16)], color="ink", width=3.2)
    nest(e, 0.68, 0.64, 0.52, 4, torn=True)
    e.path([(1.45, 0.14), (2.45, 0.14)], color="ink", width=1.0)
    wasp(e, put(1.97, 0.42, 0.62), 0.7, mark=False)
    bark = closed((1.44, 0.62), (1.62, 0.84), (1.95, 0.92), (2.30, 0.84), (2.48, 0.58), (2.40, 0.56), (2.22, 0.74), (1.95, 0.80), (1.66, 0.73), (1.52, 0.58))
    e.polygon(bark, fill=SOFT, color="ink", width=0.9)
    for u in (1.66, 1.84, 2.04, 2.24):
        e.path([(u, 0.765 if abs(u - 1.95) > 0.2 else 0.82), (u + 0.04, 0.855 if abs(u - 1.95) < 0.2 else 0.82)], color="ink", width=0.6)
    for x, y in ((1.55, 1.18), (1.80, 1.06), (2.08, 1.20), (2.34, 1.08), (1.70, 1.30), (2.22, 1.32)):
        for g in (0, 60, 120):
            u = np.array([np.cos(np.radians(g)), np.sin(np.radians(g))]) * 0.035
            e.path([(x - u[0], y - u[1]), (x + u[0], y + u[1])], color="muted", width=0.7)
    e.caption = "winter: a new queen, hidden"
