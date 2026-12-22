"""C1, Chapter 10, fig:exr-step-trace (exercises.md). A staircase for the exercise: equal 8 nm rises, treads of
varied length, six rises in the first two seconds. The numbers are made up for the problem. The step size is not
labelled; the learner reads it off."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph

CODE = "C1"

RISE = 8.0            # each rise is 8 nm; not printed on the figure


def staircase():
    """Six rises of RISE, with treads of set but varied length that fill the first two seconds."""
    waits = [0.18, 0.42, 0.22, 0.55, 0.30, 0.25]      # sum is 1.92 s, so six rises fall before t = 2 s
    t, y = 0.0, 0.0
    pts = [(t, y)]
    for dt in waits:
        t += dt
        pts.append((t, y))
        y += RISE
        pts.append((t, y))
    pts.append((2.2, y))
    return np.array(pts), waits


@figure("c1-10-exr-step-trace", size=(3.45, 2.6), aspect="auto",
        alt="A graph of position in nanometres against time in seconds. The line climbs as a staircase of equal rises "
            "joined by flat treads of different lengths. In the first 2 seconds there are six rises.")
def exr_step_trace(c):
    assert RISE == 8.0
    pts, waits = staircase()
    rises_before_2s = sum(1 for dt in np.cumsum(waits) if dt < 2.0)
    assert rises_before_2s == 6
    f = ph.Frame(c, (0, 2.2), (0, 56))
    f.axes("t", "x", "s", r"\mathrm{nm}", xticks=[0, 1, 2], yticks=[0, 16, 32, 48])
    c.path(f.pts(pts[:, 0], pts[:, 1]), color="ink", width=1.3)
