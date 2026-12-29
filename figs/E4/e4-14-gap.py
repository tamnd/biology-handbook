"""E4, Chapter 14, fig:e4-14-gap (06-why-the-last-finds-stop-too-early.md). The step of the proof: a circle with six points, cut at one of them and unrolled."""

import numpy as np

from _e4_14 import line, say, w
from bhb.figlib import figure

W, H = w(1), 2.3
FINDS = (0.13, 0.30, 0.42, 0.63, 0.80)


@figure("e4-14-gap", size=(W, H), aspect="equal",
        alt="Panel a: a circle with six points. One is hollow and marked cut here; the arc that ends at it is thick. Panel b: the circle unrolled as a level line with five filled points. The "
            "thick piece reaches from the last point to the right end and is marked gap. Below it: five finds, six pieces.")
def gap(c):
    c.view(0, W, 0, H)
    x0, y0, r = 0.95, 1.05, 0.62
    # the circle runs clockwise from the cut at the top
    at = lambda t: (x0 + r * np.sin(2 * np.pi * t), y0 + r * np.cos(2 * np.pi * t))  # noqa: E731
    c.path([at(t) for t in np.linspace(0, 1, 120)], color="ink", width=1.3)
    c.path([at(t) for t in np.linspace(FINDS[-1], 1, 40)], color="accent", width=3.6)
    for t in FINDS:
        c.point(at(t), r=3.2, color="ink")
    c.point(at(0), r=3.4, color="ink", hollow=True)
    say(c, 0.02, H - 0.1, "(a)~~on a circle", pos="right")
    say(c, x0, y0 + r + 0.15, "cut here")
    a, b, y = 2.4, 5.12, 1.05
    long = b - a
    line(c, (a, y), (b, y), width=1.3)
    line(c, (a + FINDS[-1] * long, y), (b, y), color="accent", width=3.6)
    for t in FINDS:
        c.point((a + t * long, y), r=3.2, color="ink")
    for x in (a, b):
        c.point((x, y), r=3.4, color="ink", hollow=True)
    say(c, 2.2, H - 0.1, "(b)~~unrolled", pos="right")
    say(c, a + (FINDS[-1] + 1) / 2 * long, y + 0.2, "gap", color="accent")
    say(c, (a + b) / 2, y - 0.3, "five finds, six pieces")
