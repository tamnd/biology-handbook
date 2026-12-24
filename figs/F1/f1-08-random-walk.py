"""F1, Chapter 8, fig:random-walk. Many random walks from one point after 1, 4 and 16 steps. Sixteen times the steps
makes the cloud four times as wide, not sixteen times, because the width grows as the square root of the steps.
"""

import numpy as np

from _f1_08 import CODE, KEY, w, walks  # noqa: F401
from bhb.figlib import figure

WALKERS = 24
STEP = 1.0
BOX = 5.6          # a fixed faint boundary, the same in every panel, so the three clouds share one scale


def panel(c, paths, n):
    """One panel with the first n steps of every walk; the walk of one molecule is the accent colour."""
    c.circle((0, 0), BOX, color="light", width=0.6, dash="dashed")              # fixes the scale across panels
    c.circle((0, 0), np.sqrt(n) * STEP, color="muted", width=0.7, dash="dashed")  # the typical distance
    for wk in range(WALKERS):
        pts = paths[wk, : n + 1]
        key = wk == 0
        c.path(pts, color=KEY if key else "muted", width=1.1 if key else 0.5)
        c.point(pts[-1], color=KEY if key else "ink", r=1.6 if key else 1.0)
    c.point((0, 0), color="ink", r=1.4)


@figure("f1-08-random-walk", size=(w(0.95), 2.1), panels=3,
        alt="Three round panels side by side, each showing many thin crooked paths that all start at a central dot."
            " In the first panel, after 1 step of time, the ends form a tight ring close to the centre. In the second,"
            " after 4 steps, the ends form a cloud about twice as wide. In the third, after 16 steps, the cloud is"
            " about four times as wide as the first. Sixteen times the steps makes the cloud four times as wide, not"
            " sixteen times, because the width grows as the square root of the number of steps.")
def random_walk(a, b, c):
    assert round(np.sqrt(16) / np.sqrt(1)) == 4
    assert round(np.sqrt(4) / np.sqrt(1)) == 2
    paths = walks(20270901, WALKERS, 16, STEP)
    for panel_c, n, cap in ((a, 1, "1 step"), (b, 4, "4 steps"), (c, 16, "16 steps")):
        panel(panel_c, paths, n)
        panel_c.caption = cap
