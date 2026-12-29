"""L1, Chapter 11, fig:l1-11-fish-path (05-fish-that-help-flowers.md). Two ponds after Knight and others (2005), and the
visits of insects to a bush in twenty minutes, two values read by eye from Figure 3 of the paper."""

import numpy as np

from _l1_11 import CODE, SEA, bee, bush, dragonfly, fish, frame, nymph, rect, say, sea, tint, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
VISITS = {"with": 4.7, "without": 0.4}
LAND = tint("wall", 0.70)


def pond(c, x):
    """The edge of a pond, 1.85 wide: the water on the left and the bank on the right."""
    edge = sh.spline(np.array([(x, 0.62), (x + 0.55, 0.66), (x + 0.86, 0.80), (x + 1.12, 1.12), (x + 1.40, 1.16), (x + 1.85, 1.15)]), 10)
    rect(c, x, 0.60, x + 1.20, 1.02, fill=SEA, color=None)
    c.polygon([(x, 0.45), *edge, (x + 1.85, 0.45)], fill=LAND, color=None)
    c.path(edge, color="ink", width=0.8)
    sea(c, x, x + 1.02, 1.02, high=0.015, waves=5)
    bush(c, x + 1.45, 1.13, 0.80, flowers=9, width=0.7)


@figure("l1-11-fish-path", size=(W, H), aspect="equal",
        alt="Two drawings of a pond edge and a graph. Pond with fish: two fish, one dragonfly, and three bees at a bush with yellow flowers. Pond without fish: dragonfly larvae in the"
            " water, four dragonflies, and one bee far from the bush. Graph: about 4.7 visits to a bush in twenty minutes at ponds with fish, about 0.4 without.")
def fish_path(c):
    c.view(0, W, 0, H)
    a, b = 0.03, 2.03
    pond(c, a)
    fish(c, a + 0.27, 0.80, 0.36, width=0.7)
    fish(c, a + 0.66, 0.89, 0.26, width=0.6, mirror=True)
    dragonfly(c, a + 0.42, 1.62, 0.42, angle=200)
    bee(c, a + 0.93, 2.02, 0.20, angle=-12)
    bee(c, a + 1.42, 2.16, 0.20, angle=-40)
    bee(c, a + 1.80, 2.14, 0.18, angle=30, mirror=True)
    pond(c, b)
    nymph(c, b + 0.24, 0.78, 0.25, angle=20)
    nymph(c, b + 0.62, 0.82, 0.25, angle=160)
    nymph(c, b + 0.40, 0.91, 0.20, angle=-10)
    for x, y, s, t in ((0.36, 1.45, 0.42, 200), (0.74, 1.93, 0.42, 205), (1.42, 2.30, 0.44, 185), (1.72, 2.02, 0.36, 250)):
        dragonfly(c, b + x, y, s, angle=t)
    bee(c, b + 0.22, 2.30, 0.20, mirror=True, angle=10)
    f = frame(c, (0, 2), (0, 5), "", "visits to a bush", xticks=(), yticks=(0, 1, 2, 3, 4, 5), over=(0.04, 0.05), box=(4.20, 0.62, 5.20, 2.25))
    for u, v, fill in ((0.55, VISITS["with"], tint("accent", 0.55)), (1.45, VISITS["without"], tint("muted", 0.60))):
        p, q = f(u - 0.30, 0), f(u + 0.30, v)
        rect(c, *p, *q, fill=fill, color="ink", width=0.7)
        say(c, (p[0] + q[0]) / 2, q[1] + 0.11, f"{v}")
    say(c, f(0.55, 0)[0], 0.50, "fish")
    say(c, f(1.45, 0)[0], 0.50, "no fish")
    say(c, a + 0.92, 0.22, "(a)~pond with fish")
    say(c, b + 0.92, 0.22, "(b)~pond without fish")
    say(c, 4.68, 0.22, "(c)~in 20 minutes")
