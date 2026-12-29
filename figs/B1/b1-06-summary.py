"""B1, Chapter 6, fig:b1-06-summary (summary.md). The chapter in four small pictures."""

import numpy as np

from _b1_06 import CODE, rod, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
VW, VH = 2.52, 1.42


def axes(c, up, across):
    c.view(0, VW, 0, VH)
    c.path([(0.22, 1.18), (0.22, 0.24), (2.36, 0.24)], color="ink", width=1.0)
    say(c, 0.10, 1.32, up, pos="right")
    say(c, 2.44, 0.10, across, pos="left")


@figure("b1-06-summary", size=(W, H), aspect="equal", panels=4, cols=2,
        alt="Four panels. Panel a, the curve: a growth curve with lag, exponential, stationary and decline. Panel b, the food: a curve of speed against food that "
            "bends and comes near a ceiling, with a mark at half. Panel c, the place: three hills of growth rate for cold, warm and hot places, each steep on the "
            "right side. Panel d, the surface: a mound of cells in jelly on a surface with a water channel, light cells outside and dark cells inside.")
def summary(a, b, d, e):
    axes(a, "cells that can divide", "time")
    p = [(0.26, 0.34), (0.56, 0.36), (0.98, 0.86), (1.20, 1.00), (1.74, 1.00), (2.28, 0.66)]
    a.spline(p, color="accent", width=2.0)
    for x, y, n in ((0.42, 0.48, "1"), (0.68, 0.72, "2"), (1.47, 0.85, "3"), (2.12, 0.98, "4")):
        a.text((x, y), n)
    axes(b, "speed", "food")
    t = np.linspace(0, 1, 60)
    b.path([(0.22, 1.12), (2.36, 1.12)], color="ink", width=0.9, dash="dashed")
    b.path(np.stack([0.22 + 2.1 * t, 0.24 + 0.88 * t / (0.12 + t)], axis=1), color="accent", width=2.0)
    b.path([(0.22, 0.68), (0.472, 0.68), (0.472, 0.24)], color="ink", width=0.9, dash="dashed")
    b.point((0.472, 0.68), color="accent", r=2.6)
    say(b, 0.58, 0.62, "half", pos="right")
    axes(d, "speed", "warmth")
    for x, name in ((0.62, "cold"), (1.28, "warm"), (1.94, "hot")):
        d.spline([(x - 0.36, 0.26), (x - 0.08, 0.66), (x + 0.12, 0.98), (x + 0.22, 0.74), (x + 0.28, 0.26)], color="accent", width=1.8)
        say(d, x + 0.02, 0.40, name)
    e.view(0, VW, 0, VH)
    e.polygon([(0, 0.02), (VW, 0.02), (VW, 0.16), (0, 0.16)], fill=tint("ink", 0.42), color=None)
    for lo, hi in ((-1.0, 0.24), (0.36, 1.0)):
        xs = np.linspace(lo, hi, 40)
        e.polygon([(1.26 + lo, 0.16), *[(1.26 + x, 0.16 + 0.95 * np.sqrt(max(0.0, 1 - x * x))) for x in xs], (1.26 + hi, 0.16)], fill=tint("accent", 0.85), color="accent", width=0.8)
    for j, y in enumerate(np.arange(0.08, 0.9, 0.125)):
        for x in np.arange(-0.86 + 0.13 * (j % 2), 0.95, 0.25):
            room = 0.95 * np.sqrt(max(0.0, 1 - min(1, abs(x) + 0.11) ** 2))
            if y < room - 0.04 and abs(x - 0.30) > 0.175:
                rod(e, 1.26 + x, 0.16 + y, 0.20, 0.085, 0, fill=tint("ink", 0.30) if room - y > 0.32 and abs(x) < 0.62 else "white", width=0.7)
    a.caption = "a day in a flask"
    b.caption = "food sets the speed"
    d.caption = "each place has its microbes"
    e.caption = "together in a jelly"
