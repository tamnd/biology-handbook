"""E4, Chapter 13, fig:e4-13-feather-steps (05-feathers-before-the-first-birds.md). Five steps from a thread to a lopsided vane, after the order proposed by Prum 1999."""

import numpy as np

from _e4_13 import CLEAR, CODE, SKIN, feather, oval, w  # noqa: F401
from bhb.figlib import figure

PANELS = 5
W, H = w(1), 2.55


def skin(c):
    c.view(-0.5, 0.5, -0.25, 1.9)
    c.polygon([(-0.48, -0.22), (0.48, -0.22), (0.48, 0), (-0.48, 0)], fill=SKIN, color=None)
    c.segment((-0.48, 0), (0.48, 0), color="ink", width=1.0)
    c.polygon([(-0.045, 0.0), (0.045, 0.0), (0.035, -0.15), (-0.035, -0.15)], fill="white", color="ink", width=0.7)


@figure("e4-13-feather-steps", size=(W, H), aspect="equal", panels=PANELS, cols=5,
        alt="Five drawings of a feather on the skin: one thread; a tuft of threads from one base; a shaft with separate branches; a shaft with a closed vane, equal on both sides; a closed vane with the shaft near the front edge.")
def steps(a, b, c, d, e):
    for p, words in ((a, "thread"), (b, "tuft"), (c, "shaft"), (d, "closed vane"), (e, "lopsided")):
        skin(p)
        p.caption = words
    a.spline([(0, -0.05), (0.02, 0.6), (-0.03, 1.1), (0.05, 1.5)], color="ink", width=2.0)
    for u, h in ((-0.4, 0.95), (-0.28, 1.2), (-0.15, 1.35), (0.0, 1.42), (0.14, 1.36), (0.27, 1.22), (0.39, 0.98)):
        b.spline([(0.0, 0.05), (0.25 * u, 0.45), (0.75 * u, 0.8 * h), (u, h)], color="ink", width=1.1)
    b.path([(0, -0.05), (0, 0.12)], color="ink", width=2.4)
    c.path([(0, -0.05), (0, 1.55)], color="ink", width=2.0)
    for y in np.linspace(0.35, 1.4, 9):
        r = 0.34 * min(1, (1.75 - y) / 0.9)
        for s in (-1, 1):
            c.spline([(0, y), (0.55 * s * r, y + 0.14), (s * r, y + 0.2)], color="ink", width=1.0)
    feather(d, 0, -0.05, 1.7, turn=90, front=0.5, fill=CLEAR, width=0.9, barbs=15, spread=0.4)
    feather(e, 0, -0.05, 1.7, turn=90, front=0.76, fill=CLEAR, width=0.9, barbs=15, spread=0.36)
