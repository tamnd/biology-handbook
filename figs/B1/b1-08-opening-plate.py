"""B1, Chapter 8, fig:b1-08-opening-plate (index.md). A tin of veal of 1824, the ship, and what heat had left in the gravy."""

import numpy as np

from _b1_08 import GREY, PALE, SHADE, dead, lead, oval, say, spore, w
from bhb.figlib import figure, tint

W, H = w(1), 3.4


def ship(c, x, y, s):
    """A sailing ship with three masts, seen from the side, with its bow at the left."""
    def p(*q):
        return [(x + s * a, y + s * b) for a, b in q]
    for m, h in ((-0.42, 1.02), (0.0, 1.22), (0.40, 0.95)):
        c.path(p((m, 0.0), (m, h)), color="ink", width=1.2)
        for lo, hi, half in ((0.24, 0.50, 0.19), (0.53, 0.75, 0.155), (0.78, 0.94, 0.115)):
            k = h / 1.22
            c.polygon(p((m - half, lo * k), (m - half * 0.86 - 0.03, (lo + hi) / 2 * k), (m - half * 0.82, hi * k), (m + half * 0.82, hi * k), (m + half * 0.86 - 0.03, (lo + hi) / 2 * k), (m + half, lo * k)), fill="white", color="ink", width=0.8)
    c.path(p((-0.68, 0.18), (-1.0, 0.36)), color="ink", width=1.4)
    c.path(p((-1.0, 0.36), (-0.42, 0.90)), color="ink", width=0.5)
    c.polygon(p((-0.74, 0.19), (-0.60, 0.13), (0.55, 0.13), (0.74, 0.22), (0.68, -0.06), (-0.58, -0.06)), fill=tint("ink", 0.25), color="ink", width=0.9)
    c.path(p((-0.66, 0.08), (0.68, 0.10)), color="white", width=1.6)


def floe(c, x, y, a, h):
    c.polygon([(x - a, y), (x - 0.7 * a, y + h), (x - 0.1 * a, y + 0.8 * h), (x + 0.4 * a, y + 1.15 * h), (x + a, y + 0.2 * h), (x + 0.9 * a, y)], fill="white", color="ink", width=0.8)


@figure("b1-08-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing in two parts. On the left a round tin stands on a plank, with its near side cut open: pieces of veal lie in pale gravy. Behind it is a sailing ship with three masts between floes of ice. A small spot in the gravy is joined by two lines to a large round view on the right. In it lie faded rods with broken outlines and three small ovals with thick coats.")
def plate(c):
    c.view(0, W, 0, H)
    # sea and ship
    c.polygon([(0.0, 1.62), (2.75, 1.62), (2.75, 1.98), (0.0, 1.98)], fill=SHADE, color=None)
    ship(c, 1.06, 2.02, 0.95)
    c.segment((0.0, 1.98), (2.75, 1.98), color="ink", width=0.7)
    for q in ((0.10, 1.80, 0.20, 0.11), (1.92, 1.92, 0.30, 0.20), (2.50, 1.78, 0.20, 0.12)):
        floe(c, *q)
    # plank and tin
    c.polygon([(0.0, 0.24), (2.60, 0.24), (2.60, 0.42), (0.0, 0.42)], fill=PALE, color="ink", width=0.9)
    x, y0, y1, a, b = 1.25, 0.46, 1.60, 0.72, 0.13
    t = np.linspace(np.pi, 2 * np.pi, 40)
    low = np.stack([x + a * np.cos(t), y0 + b * np.sin(t)], 1)
    c.polygon(np.vstack([[(x - a, y1)], low, [(x + a, y1)]]), fill=tint("ink", 0.70), color="ink", width=1.2)
    c.polygon(oval(x, y1, a, b), fill=tint("ink", 0.80), color="ink", width=1.2)
    c.circle((x, y1), 0.055, fill=tint("ink", 0.45), color="ink", width=0.7)
    # the cut window
    win = [(x - 0.50, 0.50), (x + 0.50, 0.50), (x + 0.50, 1.36), (x - 0.50, 1.36)]
    c.polygon(win, fill=tint("accent", 0.90), color="ink", width=1.1)
    rs = np.random.RandomState(5)
    for u, v, p, q, g in ((-0.28, 0.67, 0.17, 0.12, 10), (0.08, 0.68, 0.16, 0.11, -15), (0.36, 0.74, 0.11, 0.15, 5), (-0.30, 0.98, 0.15, 0.13, 40), (0.02, 0.97, 0.13, 0.12, 0), (-0.14, 1.23, 0.18, 0.09, 4), (0.33, 1.22, 0.13, 0.10, 20)):
        o = oval(x + u, v, p, q, n=12, angle=g) + rs.uniform(-0.012, 0.012, (12, 2))
        c.spline(list(o) + [tuple(o[0])], fill=GREY, color="ink", width=0.8)
        c.path([(x + u - 0.4 * p, v - 0.02), (x + u + 0.4 * p, v + 0.02)], color="white", width=0.8)
    # the round view
    X, Y, R = 4.02, 1.70, 1.22
    s = (x + 0.27, 0.99)
    c.circle(s, 0.055, color="ink", width=1.0)
    for g in (113, 247):
        q = (X + R * np.cos(np.radians(g)), Y + R * np.sin(np.radians(g)))
        c.segment((s[0] + 0.03, s[1] + (0.05 if g < 180 else -0.05)), q, color="ink", width=0.6)
    c.circle((X, Y), R, fill="white", color="ink", width=1.4)
    for u, v, g, k in ((-0.62, 0.42, 35, 1), (0.27, 0.86, -10, 1), (0.60, 0.55, 70, 1), (-0.72, -0.28, -40, 1), (0.05, -0.05, 15, 1), (0.72, -0.20, -25, 1), (-0.18, -0.82, 5, 1), (0.42, -0.62, 40, 1), (-0.18, 0.36, -60, 1)):
        dead(c, X + u, Y + v, 0.46 * k, 0.17, g)
    for u, v, g in ((-0.36, -0.44, 30), (0.36, 0.22, -20), (0.16, -0.40, 80)):
        spore(c, X + u, Y + v, 0.105, g, width=2.0)
    say(c, 3.35, 3.24, "living spore")
    lead(c, (3.50, 3.15), (X + 0.33, Y + 0.30))
    say(c, 4.62, 0.20, "dead cell")
    lead(c, (4.55, 0.30), (X + 0.44, Y - 0.72))
    say(c, x, 0.10, "roast veal, 1824")
