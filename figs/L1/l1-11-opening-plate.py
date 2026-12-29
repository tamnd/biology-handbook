"""L1, Chapter 11, fig:l1-11-opening-plate (index.md). The sea floor off Adak with otters (1987) and without (1997), after
the account of Estes and others (1998). The numbers of kelps and urchins are chosen by eye, not counted."""

import numpy as np

from _l1_11 import CODE, ROCK, SEA, kelp, orca, otter, rect, say, sea, urchin, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
FLOOR, TOP = 0.62, 2.72


def ground(c, x0, x1, key):
    g = sh.rng("ground", key)
    x = np.linspace(x0, x1, 14)
    y = FLOOR + 0.05 * np.sin(5 * (x - x0) + key) + g.uniform(-0.02, 0.02, 14)
    top = sh.spline(np.stack([x, y], axis=1), 6)
    c.polygon([*top, (x1, 0.28), (x0, 0.28)], fill=ROCK, color=None)
    c.path(top, color="ink", width=0.9)
    return lambda u: float(np.interp(u, top[:, 0], top[:, 1]))


@figure("l1-11-opening-plate", size=(W, H), aspect="equal",
        alt="Two pictures of the same sea floor. Left, 1987: tall brown kelps, a floating otter, and three urchins on the rock. Right, 1997: bare rock with one small kelp and thirteen"
            " urchins, and the shape of a killer whale above.")
def opening_plate(c):
    c.view(0, W, 0, H)
    m, gap = W / 2, 0.07
    for x0, x1 in ((0.03, m - gap), (m + gap, W - 0.03)):
        rect(c, x0, 0.28, x1, TOP, fill=SEA, color=None)
    yl = ground(c, 0.03, m - gap, 1)
    yr = ground(c, m + gap, W - 0.03, 1)
    for k, (x, h, n, lean) in enumerate(((0.38, 1.70, 11, 0.04), (0.80, 1.86, 12, -0.03), (1.26, 1.52, 10, 0.05), (1.72, 1.86, 12, 0.02), (2.22, 1.74, 11, -0.04))):
        kelp(c, x, yl(x), h, key=k, pairs=n + 4, lean=lean)
    for k, x in enumerate((0.57, 1.50, 2.00)):
        urchin(c, x, yl(x) + 0.055, 0.085, key=k)
    sea(c, 0.03, m - gap, TOP, waves=5)
    otter(c, 1.30, TOP + 0.06, 0.95)
    x0 = m + gap
    kelp(c, x0 + 1.86, yr(x0 + 1.86), 0.42, key=9, pairs=4)
    for k, x in enumerate((0.12, 0.31, 0.52, 0.70, 0.93, 1.12, 1.33, 1.54, 1.71, 2.03, 2.19, 2.33, 2.43)):
        r = (0.105, 0.085, 0.10, 0.075, 0.11)[k % 5]
        urchin(c, x0 + x, yr(x0 + x) + (0.06 if k % 3 else -0.10), r, key=20 + k)
    sea(c, x0, W - 0.03, TOP, waves=5)
    orca(c, x0 + 1.22, 2.10, 1.75, angle=4)
    say(c, (0.03 + m - gap) / 2, 0.13, "1987")
    say(c, (x0 + W - 0.03) / 2, 0.13, "1997")
