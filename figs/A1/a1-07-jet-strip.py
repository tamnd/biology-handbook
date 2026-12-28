"""A1, Chapter 7, fig:a1-07-jet-strip (06). One stroke of a swimming squid in three steps."""

import numpy as np

from _a1_07 import ARMS, CODE, GREY, PALE, SHADE, put, say, smooth, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
PANELS = 3


def swimmer(c, x, k, full, jet):
    """A squid cut along its middle, arms to the left. k is the width of the mantle; the water inside is pale red."""
    q = put(x, 0, 0.98)
    for a in ARMS:
        z = sh.spline(np.array(a), 10)
        c.polygon(q(sh.tube(z, np.linspace(0.085, 0.015, len(z)))), fill=GREY, color="ink", width=0.4)
    c.polygon(q(smooth([(0.60, 0.13), (0.82, 0.30), (1.14, 0.09), (1.18, 0.0), (0.8, 0.04)])), fill=GREY, color="ink", width=0.5)
    c.polygon(q(smooth([(-0.36, 0.20 * k + 0.02), (0.1, 0.26 * k), (0.65, 0.18 * k), (1.18, 0.0), (0.65, -0.18 * k), (0.1, -0.26 * k), (-0.36, -0.20 * k - 0.02)])), fill=GREY, color="ink", width=0.8)
    d = 0.055
    c.polygon(q(smooth([(-0.40, 0.17 * k), (0.1, 0.26 * k - d), (0.60, 0.17 * k - d * 0.8), (0.95, 0.0), (0.60, -0.17 * k + d * 0.8), (0.1, -0.26 * k + d), (-0.40, -0.17 * k)])), fill=SHADE, color="ink", width=0.4)
    c.polygon(q(smooth([(-0.40, 0.10), (0.2, 0.10), (0.62, 0.05), (0.62, 0.0), (0.2, 0.0), (-0.40, -0.02)])), fill=PALE, color="ink", width=0.4)
    c.polygon(q(smooth([(-0.38, 0.14), (-0.56, 0.13), (-0.66, 0.05), (-0.64, -0.05), (-0.50, -0.08), (-0.38, -0.05)])), fill=GREY, color="ink", width=0.5)
    c.polygon(q(smooth([(-0.20, -0.05), (-0.42, -0.08), (-0.60, -0.115), (-0.60, -0.165), (-0.40, -0.17), (-0.18, -0.14)])), fill="white", color="ink", width=1.0)
    c.circle(q([(-0.52, 0.06)])[0], 0.04, fill="white", color="ink", width=0.9)
    c.circle(q([(-0.52, 0.06)])[0], 0.02, fill="ink", color=None)
    return q


@figure("a1-07-jet-strip", size=(W, H), aspect="equal", panels=PANELS, cols=1,
        alt="A swimming squid cut along its middle in three steps, with the arms on the left. First the mantle is wide and water flows in at its open edge beside the head. "
            "Then the edge is closed, the mantle is narrow, a jet of water leaves the funnel to the left, and the animal moves to the right with its tail in front. Then the mantle is "
            "narrow, no water moves, and the animal glides on more slowly to the right.")
def jet(a, b, d):
    for c in (a, b, d):
        c.view(0, W, -0.36, 0.36)
    q = swimmer(a, 2.0, 1.22, 1, 0)
    for s in (-1, 1):
        a.spline(q([(-0.78, 0.30 * s), (-0.52, 0.28 * s), (-0.30, 0.17 * s), (-0.12, 0.155 * s)]), color="accent", width=2.0, arrow="->")
    say(a, 3.55, 0.13, "the mantle is wide,", pos="right")
    say(a, 3.55, -0.12, "water flows in", pos="right")
    q = swimmer(b, 2.18, 0.72, 0, 1)
    b.arrow(q([(-0.62, -0.14)])[0], q([(-1.70, -0.25)])[0], color="accent", width=3.4)
    b.arrow(q([(1.24, 0.0)])[0], q([(1.58, 0.0)])[0], width=2.4)
    say(b, 0.30, 0.10, "jet", color="accent")
    say(b, 3.90, 0.13, "the mantle", pos="right")
    say(b, 3.90, -0.12, "squeezes", pos="right")
    q = swimmer(d, 2.62, 0.78, 0, 0)
    d.arrow(q([(1.24, 0.0)])[0], q([(1.42, 0.0)])[0], width=1.6)
    say(d, 4.12, 0.13, "the squid glides", pos="right")
    say(d, 4.12, -0.12, "and slows down", pos="right")
    a.caption = "fill"
    b.caption = "push"
    d.caption = "glide"
