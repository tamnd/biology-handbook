"""L1, Chapter 7, fig:l1-07-opening-plate (index.md). Soay sheep on a slope of Hirta above the sea, a stone hut and two
rocks in the sea. Our own drawing, not to scale."""

import numpy as np

from _l1_07 import BLUE, CODE, GREEN, ROCK, sheep, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.9


def ground(x):
    """The height of the edge of the slope at x."""
    return 1.98 - 0.13 * x - 0.030 * x ** 2 - 0.10 * np.exp(-((x - 3.2) / 0.5) ** 2)


def rock(c, pts, birds=()):
    c.polygon(sh.spline(pts, 4, closed=False), fill=ROCK, color="ink", width=0.8)
    for a, b in birds:
        c.path([(a - 0.05, b + 0.03), (a, b), (a + 0.05, b + 0.03)], color="ink", width=0.6)


def hut(c, x, y):
    """A low round hut of dry stones with a roof of turf."""
    wall = [(x - 0.60, y - 0.10), (x - 0.56, y + 0.30), (x + 0.56, y + 0.30), (x + 0.60, y - 0.10)]
    c.polygon(wall, fill=tint("muted", 0.62), color="ink", width=0.8)
    for r in range(4):
        yy = y - 0.10 + 0.10 * r
        half = 0.60 - 0.01 * r
        c.segment((x - half, yy + 0.10), (x + half, yy + 0.10), color="ink", width=0.45)
        for k in range(8):
            q = x - half + 0.09 + 0.16 * k + 0.07 * (r % 2)
            if q < x + half - 0.03:
                c.segment((q, yy), (q, yy + 0.10), color="ink", width=0.45)
    c.polygon([(x + 0.02, y - 0.10), (x + 0.24, y - 0.10), (x + 0.22, y + 0.19), (x + 0.04, y + 0.19)], fill="ink", color="ink", width=0.6)
    c.spline([(x - 0.62, y + 0.27), (x - 0.52, y + 0.47), (x - 0.24, y + 0.62), (x + 0.10, y + 0.64), (x + 0.42, y + 0.52),
              (x + 0.62, y + 0.27), (x, y + 0.30)], closed=True, fill=tint(GREEN, 0.40), color="ink", width=0.8)
    for k in range(11):
        q = x - 0.46 + 0.09 * k
        top = y + 0.60 - 0.75 * (q - x) ** 2 * 0.9
        c.segment((q, top - 0.02), (q + 0.02, top + 0.07), color=GREEN, width=0.7)


@figure("l1-07-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a green island slope above the sea. In front stand three small brown sheep with long legs and curved horns,"
            " one of them grazing. Behind them, to the left, stands a low round hut of stones with a roof of turf. To the right two"
            " steep rocks rise from the sea.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 1.15), (W, 1.15), (W, H), (0, H)], fill=tint(BLUE, 0.93), color=None)
    c.polygon([(1.6, 0.0), (W, 0.0), (W, 1.62), (1.6, 1.62)], fill=tint(BLUE, 0.70), color=None)
    c.segment((1.6, 1.62), (W, 1.62), color=tint(BLUE, 0.35), width=0.7)
    rock(c, [(3.02, 1.56), (3.10, 1.90), (3.20, 2.26), (3.30, 2.52), (3.38, 2.44), (3.47, 2.20), (3.60, 1.94), (3.74, 1.56)],
         birds=((3.68, 2.50), (3.86, 2.36), (3.05, 2.62)))
    rock(c, [(4.18, 1.50), (4.26, 1.78), (4.40, 2.10), (4.55, 2.30), (4.72, 2.22), (4.82, 1.92), (5.02, 1.72), (5.10, 1.50)],
         birds=((4.95, 2.48), (4.32, 2.52)))
    for x, y, long in ((3.0, 1.52, 0.86), (4.12, 1.46, 1.08), (4.5, 1.16, 0.4), (3.75, 1.30, 0.35), (4.85, 0.92, 0.3), (4.45, 0.72, 0.35)):
        c.segment((x, y), (x + long, y), color="white", width=1.2)
    x = np.linspace(0, 4.75, 60)
    top = ground(x) - 0.028 * np.maximum(0, x - 3.4) ** 3 * 9
    edge = [(a, max(b, 0)) for a, b in zip(x, top)]
    c.polygon([(0, 0)] + edge + [(4.75, 0)], fill=tint(GREEN, 0.68), color=None)
    c.path(edge, color="ink", width=0.8)
    hut(c, 0.95, 1.72)
    rs = np.random.RandomState(4)
    for _ in range(110):
        a = rs.uniform(0.05, 4.2)
        b = rs.uniform(0.04, 1.55)
        if b < np.interp(a, x, top) - 0.16 and not (0.3 < a < 1.6 and b > 1.5):
            for d in (-0.03, 0.0, 0.03):
                c.segment((a + d * 0.5, b), (a + d * 1.6, b + 0.09), color=tint(GREEN, 0.15), width=0.6)
    sheep(c, 2.42, 0.92, 0.92)
    sheep(c, 0.92, 0.42, 1.28, mirror=True)
    sheep(c, 2.72, 0.16, 1.14, graze=True)
