"""C1, Chapter 2, fig:spheroid. Two balls of cells cut through the middle: a small live one and a large one with a
dead core. A model, not a measurement (grimes2014)."""

import numpy as np

from bhb.figlib import WIDE, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING, MEMBRANE  # noqa: F401

# the dead core starts where oxygen runs out. With 1 - 3q^2 + 2q^3 = (233/400)^2 the core radius is q*400 = 244 um.
SMALL, LARGE, CORE = 200.0, 400.0, 244.0
LIVE = tint(LIVING, 0.6)
DEAD = tint(MEMBRANE, 0.5)


def dead_dots(c, cx, r, seed):
    """A scatter of small dots inside the dead core: a circle of radius r centred at (cx, 0)."""
    rng = np.random.default_rng(seed)
    for _ in range(160):
        rr = r * np.sqrt(rng.uniform(0, 1))
        th = rng.uniform(0, 2 * np.pi)
        c.point((cx + rr * np.cos(th), rr * np.sin(th)), color="muted", r=0.6)


@figure("c1-02-spheroid", size=(WIDE, 2.9), aspect="equal",
        alt="Two balls of cells, cut through the middle, with a bar of 200 micrometres. The smaller ball, with a "
            "radius of 200 micrometres, is alive to the centre. The larger, with a radius of 400 micrometres, "
            "has a living rim and a dead core with a different pattern.")
def spheroid(c):
    q = CORE / LARGE
    assert round(1 - 3 * q ** 2 + 2 * q ** 3, 2) == round((233 / 400) ** 2, 2)
    assert round(LARGE - CORE) == 156
    xa, xb = -LARGE - 40, SMALL + 420
    c.circle((xa, 0), SMALL, fill=LIVE, color="ink", width=1.1)
    c.text((xa, SMALL + 40), "alive to the centre", pos="center", size="footnotesize")
    c.circle((xb, 0), LARGE, fill=LIVE, color="ink", width=1.1)
    # the dead core, drawn with its own colour and pattern
    c.circle((xb, 0), CORE, fill=DEAD, color="muted", width=0.8)
    dead_dots(c, xb, CORE, seed=5)
    c.text((xb, LARGE + 40), "living rim, dead core", pos="center", size="footnotesize")
    bio.scale_bar(c, (xa - SMALL + 20, -LARGE - 40), 200)
    c.text(((xa + xb) / 2 - 60, -LARGE - 75), "cells not drawn", pos="center", color="muted")
