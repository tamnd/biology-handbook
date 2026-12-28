"""A1, Chapter 1, fig:a1-01-collars (06-the-nearest-living-relatives.md). (a) A choanoflagellate; (b) a collar cell in the wall
of a room of a sponge. Our own drawing after the descriptions in Mah and others (2014), not to scale."""

import numpy as np

from _a1_01 import CODE, GREEN, collared, ellipse, lines, rod, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = 2.6, 2.75
X = 1.0


def wave(c, x, y0, y1, amp, waves):
    u = np.linspace(0, 1, 50)
    c.path(np.stack([x + amp * np.minimum(1, 4 * u) * np.sin(2 * np.pi * waves * u), y0 + (y1 - y0) * u], axis=1), color="ink", width=1.3)


def tag(c, x, y, words, to):
    c.segment((x - 0.03, y), to, color="muted", width=0.6)
    c.text((x, y), "\\strut " + words, pos="right", gap=0)


@figure("a1-01-collars", size=(w(1), 3.1), panels=2, cols=2, aspect="equal",
        alt="(a) An egg-shaped cell with a nucleus, a funnel of straight fingers, a long wavy hair in its middle and bacteria outside."
            " (b) A cell between two neighbours in a wall; its fingers form a straight tube with fine threads, with a long hair.")
def collars(a, b):
    for c in (a, b):
        c.view(0, W, 0, H)
    collared(a, X, 0.62, 0.9, fingers=9, width=1.3, tail=1.75)
    for x, y, t in ((0.725, 1.3, 109), (0.655, 1.5, 109), (1.26, 1.22, 71), (0.79, 1.11, 109)):
        rod(a, x, y, t, long=0.13, thick=0.05)
    tag(a, 1.42, 2.15, "flagellum", (X + 0.06, 2.12))
    tag(a, 1.62, 1.62, "collar", (X + 0.31, 1.55))
    tag(a, 1.62, 1.2, "bacterium", (1.29, 1.22))
    tag(a, 1.62, 0.55, "nucleus", (X + 0.1, 0.52))
    a.caption = "a choanoflagellate"
    c, col = b, GREEN
    for m in (-1, 1):
        c.spline([(X + m * 0.4, 0.24), (X + m * 0.4, 0.6), (X + m * 0.46, 0.92), (X + m * 0.65, 0.96), (X + m * 0.86, 0.9), (X + m * 0.92, 0.6),
                  (X + m * 0.9, 0.24)], closed=True, fill=tint(col, 0.75), color=tint(col, 0.1), width=1.0)
        c.circle((X + m * 0.66, 0.5), 0.1, color=None, fill=tint(col, 0.35), n=20)
    c.spline([(X - 0.34, 0.24), (X - 0.36, 0.6), (X - 0.28, 0.98), (X, 1.07), (X + 0.28, 0.98), (X + 0.36, 0.6), (X + 0.34, 0.24)], closed=True,
             fill=tint(col, 0.5), color=tint(col, 0.0), width=1.2)
    c.circle((X, 0.56), 0.14, color=None, fill=tint(col, 0.05), n=24)
    xs = np.linspace(-0.23, 0.23, 7)
    for y in np.arange(1.2, 1.78, 0.085):
        c.path([(X - 0.23, y), (X + 0.23, y)], color=tint(col, 0.3), width=0.45)
    for q in xs:
        c.path([(X + q, 1.0 + 0.04 * (1 - (q / 0.23) ** 2)), (X + q, 1.84)], color=tint(col, 0.0), width=1.1)
    wave(c, X, 1.06, 2.6, 0.075, 2.0)
    tag(b, 1.42, 2.3, "flagellum", (X + 0.05, 2.28))
    tag(b, 1.42, 1.55, "collar", (X + 0.24, 1.55))
    lines(b, X - 0.66, 1.33, ["neighbour", "cell"])
    tag(b, 1.98, 0.1, "nucleus", (X + 0.1, 0.48))
    b.caption = "a collar cell of a sponge"
