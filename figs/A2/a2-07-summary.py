"""A2, Chapter 7, fig:a2-07-summary (summary.md). The door, the place, the change. The curve of the third panel is the signal of a canal: it jumps, fades with a time constant, and jumps the other way at the stop."""

import numpy as np

from _a2_07 import FLUID, NERVE, SHADE, eyeball, finger, head, oval, say, snail, strokes, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]


def door(c, x):
    y = 1.66
    c.arrow((x - 0.72, y), (x - 0.36, y), width=2.0)
    c.polygon(sh.spline(np.array([(x - 0.28, y - 0.17), (x - 0.32, y + 0.12), (x - 0.12, y + 0.22), (x + 0.10, y + 0.14), (x + 0.14, y), (x + 0.10, y - 0.14), (x - 0.12, y - 0.23)]), 8, closed=True), fill=SHADE, color="ink", width=0.9)
    c.path([(x + 0.13, y), (x + 0.76, y)], color=NERVE, width=3.0)
    c.polygon(oval(x - 0.08, y, 0.075), fill="white", color="ink", width=0.7)
    a, b = x - 0.14, x + 0.76
    for v, n, words in ((1.02, 4, "weak"), (0.60, 12, "strong")):
        c.segment((a, v), (b, v), color="ink", width=0.7)
        strokes(c, a + (b - a) * (np.arange(n) + 0.5) / n, v, 0.24)
        say(c, x - 0.80, v + 0.12, words, pos="right")
    say(c, x, 0.20, "the rate says how much")


def place(c, x):
    u = x - 0.48
    finger(c, u, 1.82, 0.30)
    snail(c, u, 1.24, 0.19, turns=2.2)
    eyeball(c, u + 0.02, 0.70, 0.19)
    for y, words in ((1.78, "where"), (1.24, "which tone"), (0.70, "from where")):
        say(c, x - 0.10, y, words, pos="right")
    say(c, x, 0.20, "the fibre says what")


def change(c, x):
    a, b, y = x - 0.72, x + 0.72, 1.24
    c.path([(a, y), (b, y)], color="ink", width=0.7, dash="dashed")
    s = np.linspace(0, 1, 60)
    up = np.stack([a + 0.16 + 0.60 * s, y + 0.62 * np.exp(-s * 3.6)], axis=1)
    dn = np.stack([a + 0.76 + 0.66 * s, y - 0.60 * np.exp(-s * 3.6)], axis=1)
    c.path([(a, y), (a + 0.16, y), *up, *dn], color="accent", width=1.7)
    c.rounded_rect(a + 0.16, 0.44, a + 0.76, 0.52, 0.02, fill=FLUID, color="ink", width=0.7)
    say(c, a + 0.46, y + 0.80, "start")
    say(c, a + 1.02, y + 0.18, "stop")
    say(c, a + 0.84, 0.48, "turn", pos="right")
    say(c, x, 0.20, "new things count most")


@figure("a2-07-summary", size=(W, H), aspect="equal",
        alt="Three panels. The door: a stimulus meets a cell, and below it a weak and a strong push give few and many equal strokes. The place: a fingertip, a "
            "cochlea and an eye, each with the word for what its place means: where, which tone, from where. The change: a curve that jumps up when a turn starts, fades, and "
            "jumps down when it stops.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The door", "The place", "The change"), (door, place, change), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
