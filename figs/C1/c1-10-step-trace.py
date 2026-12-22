"""C1, Chapter 10, fig:step-trace (03-motors-that-walk.md). The staircase of a bead pulled by one kinesin: equal
rises, treads of varied length. A schematic of the kind of record, not a copy of the paper's trace (svoboda1993)."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph

CODE = "C1"

RISE = 8.0            # one step is 8 nm (svoboda1993)


def staircase(seed, n):
    """The points of a staircase: a flat tread of a random wait, then a sharp rise of RISE."""
    rng = np.random.default_rng(seed)
    t, y = 0.0, 0.0
    pts = [(t, y)]
    waits = []
    for _ in range(n):
        dt = float(rng.uniform(0.04, 0.22))
        waits.append(dt)
        t += dt
        pts.append((t, y))
        y += RISE
        pts.append((t, y))
    return np.array(pts), waits


@figure("c1-10-step-trace", size=(4.0, 2.6), aspect="auto",
        alt="A graph of the position of a bead pulled by one kinesin against time. The line climbs as a staircase of "
            "flat treads joined by sharp equal rises. A bracket marks one rise as 8 nanometres. The treads vary in "
            "length, so the pauses between steps vary.")
def step_trace(c):
    assert RISE == 8.0
    pts, _ = staircase(7, 9)
    tmax = 1.4
    f = ph.Frame(c, (0, tmax), (0, 80))
    f.axes("t", "x", "s", r"\mathrm{nm}", xticks=[0, 0.5, 1.0], yticks=[0, 16, 32, 48, 64, 80])
    c.path(f.pts(pts[:, 0], pts[:, 1]), color="ink", width=1.3)
    # mark one rise as 8 nm, in the accent: rise i runs from pts[2i-1] (tread end) to pts[2i] (rise top)
    i = 6
    lo, hi = pts[2 * i - 1], pts[2 * i]
    assert hi[1] - lo[1] == RISE and lo[0] == hi[0]
    c.brace(f(*hi), f(*lo), r"8\ \mathrm{nm}", color="accent")
