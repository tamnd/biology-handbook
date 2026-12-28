"""A1, Chapter 1, fig:a1-01-opening-plate (index.md). A breadcrumb sponge on a rock of the shore, with white powder in the
water that leaves it. Our own drawing, not to scale."""

import random

import numpy as np

from _a1_01 import BROWN, CODE, GREEN, crust, lines, tube, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.4
R = 3.95          # the right edge of the scene; the labels stand beside it
LINE_UP = 0.0825


def weed(c, x, y, s, lean):
    """A brown seaweed with forked flat fronds."""
    col = tint(BROWN, 0.25)
    for a, b, t in ((0.0, 1.0, 0.0), (0.45, 0.85, 0.32), (0.3, 0.75, -0.3), (0.62, 1.05, 0.2)):
        p0 = (x + lean * a * s * 0.5, y + a * s * 0.9)
        p1 = (p0[0] + t * s * 0.5 + 0.03, y + (a + b) / 2 * s)
        p2 = (p0[0] + t * s * 0.9 + lean * 0.35 * s * (b - a), y + b * s)
        tube(c, [p0, p1, p2], [0.035 * s, 0.075 * s, 0.05 * s], fill=col)


@figure("a1-01-opening-plate", size=(W, H), aspect="equal",
        alt="A rock under shallow water. A lumpy green crust with low cones covers its top between brown seaweeds. White powder"
            " rises from the round holes of three cones.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0.05), (R, 0.05), (R, H - 0.12), (0, H - 0.12)], fill=tint("water", 0.62), color=None)
    c.spline([(0, H - 0.12), (0.7, H - 0.08), (1.5, H - 0.14), (2.4, H - 0.08), (3.2, H - 0.14), (R, H - 0.1)], color=tint("water", 0.2), width=1.0)
    for x, y, s, lean in ((0.3, 0.75, 1.3, 0.3), (0.62, 0.85, 1.05, -0.3), (3.45, 0.8, 1.35, 0.25), (3.7, 0.7, 1.0, -0.2)):
        weed(c, x, y, s, lean)
    rock = [(0, 0.05), (0, 0.72), (0.3, 0.86), (0.7, 0.95), (1.2, 1.08), (2.0, 1.1), (2.8, 1.06), (3.3, 0.94), (3.7, 0.84), (R, 0.7), (R, 0.05)]
    c.polygon(rock, fill=tint("ink", 0.72), color=tint("ink", 0.4), width=0.9)
    rng = random.Random(3)
    for _ in range(46):
        x, y = rng.uniform(0.1, R - 0.15), rng.uniform(0.12, 0.66)
        c.path([(x, y), (x + rng.uniform(0.04, 0.1), y + rng.uniform(-0.02, 0.03))], color=tint("ink", 0.5), width=0.7)
    holes = crust(c, 2.0, 1.02, 1.42, cones=((-0.55, 0.2), (-0.12, 0.29), (0.3, 0.13), (0.55, 0.24)), wide=0.82)
    for x, y in [(1.05 + 0.13 * k + 0.05 * (k % 2), 1.08 + 0.045 * (k % 3)) for k in range(15)]:
        c.circle((x, y), 0.013, color=None, fill=tint(GREEN, 0.1), n=8)
    for k in (0, 1, 3):
        hx, hy = holes[k]
        u = np.linspace(0, 1, 14)
        mid = hx + 0.12 * np.sin(3.2 * u + k)  - 0.12 * np.sin(k)
        half = 0.035 + 0.13 * u ** 0.8
        y = hy + 0.02 + 1.12 * u
        c.spline([*zip(mid - half, y), *zip((mid + half)[::-1], y[::-1])], closed=True, fill=tint("water", 0.9), color=None)
        for _ in range(60):
            q = rng.random() ** 0.8
            m, h = np.interp(q, u, mid), np.interp(q, u, half)
            c.circle((m + rng.uniform(-1, 1) * h, hy + 0.04 + 1.12 * q), rng.uniform(0.008, 0.017), color=None, fill="white", n=8)
    x = R + 0.12
    for y, to, words in ((2.62, (holes[3][0] + 0.14, 2.45), ["white powder", "in the water"]),
                         (1.9, (holes[3][0] + 0.05, holes[3][1]), ["wide opening"]),
                         (1.3, (3.72, 1.42), ["seaweed"]),
                         (0.72, (2.9, 1.12), ["breadcrumb", "sponge"])):
        c.segment((x - 0.03, y), to, color="ink", width=0.6)
        lines(c, x, y + LINE_UP * (len(words) - 1), words, pos="right", gap=0)
