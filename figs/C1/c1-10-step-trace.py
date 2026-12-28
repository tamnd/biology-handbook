"""C1, Chapter 10, fig:step-trace (03-motors-that-walk.md). The staircase of a bead pulled by one kinesin: equal
rises, treads of varied length. A schematic of the kind of record, not a copy of the paper's trace (svoboda1993)."""

import numpy as np

from _c1_kit import plot_in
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


@figure("c1-10-step-trace", size=(4.0, 2.6), alt="A graph of the position of a bead pulled by one kinesin, against time. The line climbs in a"
            " staircase: flat treads joined by sharp rises, each rise about 8 nanometres tall. A double arrow"
            " marks one rise as 8 nanometres. The treads have no fixed length, so the pauses between steps vary.")
def step_trace(c):
    assert RISE == 8.0
    pts, _ = staircase(7, 9)
    f = plot_in(c, 4.0, 2.6, (0, 1.5), (0, 80), "time (s)", "position (nm)", left=0.36, xticks=[0, 0.5, 1.0, 1.5],
                yticks=[0, 16, 32, 48, 64, 80])
    line = np.vstack([pts, [1.5, pts[-1][1]]])
    c.path(f.pts(line[:, 0], line[:, 1]), color="ink", width=1.3)
    # One rise is marked: it runs from the end of a tread to the top of the rise.
    i = 6
    lo, hi = pts[2 * i - 1], pts[2 * i]
    assert hi[1] - lo[1] == RISE and lo[0] == hi[0]
    a, b = f(*lo), f(*hi)
    x = a[0] + 0.34
    for q in (a, b):
        c.segment((q[0] + 0.03, q[1]), (x + 0.05, q[1]), color="accent", width=0.6, dash="dashed")
    c.arrow((x, a[1]), (x, b[1]), color="accent", width=0.8, both=True)
    c.text((x + 0.06, (a[1] + b[1]) / 2), "8 nm", pos="right", color="accent", gap=1.5)
