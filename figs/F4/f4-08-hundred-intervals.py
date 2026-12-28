"""F4, Chapter 8, fig:hundred-intervals. A hundred 95 percent confidence intervals, each from its own sample of one

population. The vertical line is the true mean. About ninety-five cross it, and about five, marked, miss it.
"""

import random
from statistics import mean, stdev

from _f4_08 import CODE, tick_cross, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A column of many short horizontal intervals, one above the other, each a confidence interval from its own"
       " sample. A single vertical line runs down the whole column, marking the true mean. Most intervals cross the"
       " vertical line and are drawn in the normal ink colour. A few intervals, scattered through the column, sit"
       " entirely to the left or right of the line and do not cross it, and these are drawn in the accent colour and"
       " marked with a small cross. A note at the foot reads about five in a hundred miss the true mean, and you"
       " cannot tell from one interval which kind you hold.")

W, H = w(0.85), 3.6
N = 10                      # units in each sample
T = 2.262                   # the multiplier t of a 95 percent interval from ten units
UNIT = 0.62                 # inches for one standard deviation of the population
PITCH = 0.0288              # inches from one interval to the next


def intervals(seed=4061):
    """A hundred 95 percent intervals, (centre, half-width) in standard deviations from the true mean, each from its
    own normal sample of N units."""
    rng = random.Random(seed)
    out = []
    for _ in range(100):
        xs = [rng.gauss(0, 1) for _ in range(N)]
        out.append((mean(xs), T * stdev(xs) / N ** 0.5))
    return out


ROWS = intervals()
assert sum(abs(m) > h for m, h in ROWS) == 5


@figure("f4-08-hundred-intervals", size=(W, H), alt=ALT)
def hundred_intervals(c):
    c.view(0, W, 0, H)
    cx, top = W / 2, H - 0.3
    c.text((cx, H - 0.12), "true mean", size="footnotesize")
    for i, (m, h) in enumerate(ROWS):
        y = top - i * PITCH
        misses = abs(m) > h
        lo, hi = cx + UNIT * (m - h), cx + UNIT * (m + h)
        c.segment((lo, y), (hi, y), color="accent" if misses else "ink", width=1.5 if misses else 0.7)
        if misses:
            # the cross stands clear of the ends of the neighbours
            near = ROWS[max(0, i - 2):i + 3]
            x = max(a + b for a, b in near) if m > 0 else min(a - b for a, b in near)
            tick_cross(c, cx + UNIT * x + (0.1 if m > 0 else -0.1), y, s=0.045)
    c.segment((cx, top - 99.8 * PITCH), (cx, H - 0.22), color="ink", width=1.1)
    c.text((cx, 0.29), "about five in a hundred miss the true mean,", size="footnotesize", color="accent")
    c.text((cx, 0.11), "and you cannot tell from one interval which kind you hold", size="footnotesize")
