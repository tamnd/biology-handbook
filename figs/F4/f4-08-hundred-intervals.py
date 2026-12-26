"""F4, Chapter 8, fig:hundred-intervals. A hundred 95 percent confidence intervals, each from its own sample of one

population. The vertical line is the true mean. About ninety-five cross it, and about five, marked, miss it.
"""

from _f4_08 import CODE, tick_cross, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A column of many short horizontal intervals, one above the other, each a confidence interval from its own"
       " sample. A single vertical line runs down the whole column, marking the true mean. Most intervals cross the"
       " vertical line and are drawn in the normal ink colour. A few intervals, scattered through the column, sit"
       " entirely to the left or right of the line and do not cross it, and these are drawn in the accent colour and"
       " marked with a small cross. A note at the foot reads about five in a hundred miss the true mean, and you"
       " cannot tell from one interval which kind you hold.")

TRUE = 5.0
HALF = 1.15          # the half-width of each interval, in scale units

# centre of each interval, as an offset from the true mean; a run of twenty, with two that miss
CENTRES = [-0.5, 0.3, -0.8, 0.6, 1.9, -0.2, 0.9, -1.0, 0.4, -0.6,
           0.1, -1.9, 0.7, -0.4, 1.0, -0.3, 0.5, -0.7, 0.2, -0.1]


@figure("f4-08-hundred-intervals", size=(w(0.85), 3.4), aspect="auto", alt=ALT)
def hundred_intervals(c):
    top = 6.6
    step = 0.3
    c.segment((TRUE, 0.55), (TRUE, top + 0.25), color="mutedtext", width=1.0, dash="dashed")
    c.text((TRUE, top + 0.25), "true mean", pos="above", size="scriptsize", color="mutedtext")

    for i, d in enumerate(CENTRES):
        y = top - i * step
        lo, hi = TRUE + d - HALF, TRUE + d + HALF
        misses = lo > TRUE or hi < TRUE
        col = "accent" if misses else "ink"
        c.segment((lo, y), (hi, y), color=col, width=1.0)
        c.segment((lo, y - 0.07), (lo, y + 0.07), color=col, width=0.8)
        c.segment((hi, y - 0.07), (hi, y + 0.07), color=col, width=0.8)
        c.point((TRUE + d, y), color=col, r=1.5)
        if misses:
            c.text((hi + 0.15, y), "misses", pos="right", size="scriptsize", color="accent")

    c.text((5.0, 0.1), "about five in a hundred miss the true mean", pos="center", size="scriptsize")
