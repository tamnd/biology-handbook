"""F4, Chapter 14, fig:summary. The chapter on one picture: plot first, then draw two numbers from the cloud, the
correlation for how tight and the line for how large, and keep the two warnings in view.
"""

import numpy as np

from _f4_14 import CHIRP, CODE, TEMP, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of the method. On the left a scatter plot of points climbing to the right, marked plot"
       " first. Two arrows lead right to the numbers drawn from the cloud. The upper one leads to the correlation r"
       " equals nought point nine nine, marked how tight. The lower one leads to a straight line through the cloud"
       " with its slope b and intercept a, marked how large. Below the line two warning signs: one crossing out an"
       " arrow from the cloud to the word cause, marked correlation is not causation; the other showing the line"
       " running dashed off the edge of the box of points, marked do not read past the edge. A banner across the top"
       " reads two measurements, one line.")

MUTED = "mutedtext"
CLOUD = np.array([(0.35, 0.75), (0.75, 1.08), (1.15, 1.21), (1.55, 1.47), (1.95, 1.87)])     # the cricket pattern
B, A = np.polyfit(CLOUD[:, 0], CLOUD[:, 1], 1)


def mini_axes(c, x, y, wide, high):
    c.arrow((x, y), (x + wide, y), color="muted", width=0.8)
    c.arrow((x, y), (x, y + high), color="muted", width=0.8)


def cloud(c, x, y, s=1.0, r=1.5):
    for dx, dy in CLOUD:
        c.point((x + s * dx, y + s * dy), r=r)


@figure("f4-14-summary", size=(w(0.9), 3.4), alt=ALT)
def summary(c):
    assert round(np.corrcoef(TEMP, CHIRP)[0, 1], 2) == round(np.corrcoef(CLOUD.T)[0, 1], 2) == 0.99
    c.text((4.7, 6.2), "two measurements, one line", pos="center", size="footnotesize")

    # left: plot first
    mini_axes(c, 0.4, 3.3, 2.4, 2.2)
    cloud(c, 0.4, 3.3)
    c.text((1.6, 3.2), "plot first", pos="below", color=MUTED)
    c.arrow((3.1, 4.7), (4.0, 5.15), color="muted", width=1.0)
    c.arrow((3.1, 4.2), (4.0, 3.85), color="muted", width=1.0)

    # upper right: how tight
    c.label((5.5, 5.3), r"r = 0.99", pos="center")
    c.text((7.2, 5.3), "how tight", pos="right", color=MUTED)

    # lower right: how large, the line with its intercept a and its slope b
    x0, y0, s = 4.5, 2.95, 0.85
    mini_axes(c, x0, y0, 2.35, 1.9)
    cloud(c, x0, y0, s, r=1.3)
    c.segment((x0, y0 + s * A), (x0 + s * 2.35, y0 + s * (A + B * 2.35)), color="accent", width=1.2)
    c.label((x0, y0 + s * A), r"a", pos="left")
    lo, hi = 1.2, 2.2                                    # a step of 1 to the right goes with a climb of b
    c.path([(x0 + s * lo, y0 + s * (A + B * lo)), (x0 + s * hi, y0 + s * (A + B * lo)),
            (x0 + s * hi, y0 + s * (A + B * hi))], color=MUTED, width=0.7, dash="densely dashed")
    c.label((x0 + s * hi, y0 + s * (A + B * (lo + hi) / 2)), r"b", pos="right")
    c.label((x0 + s * (lo + hi) / 2, y0 + s * (A + B * lo)), r"1", pos="below")
    c.text((7.2, y0 + 0.9), "how large", pos="right", color=MUTED)

    c.segment((0.2, 2.3), (9.2, 2.3), color="light", width=0.8)

    # warning 1: correlation is not causation
    cloud(c, 0.55, 0.65, 0.5, r=1.2)
    c.arrow((1.85, 1.3), (2.85, 1.3), color="muted", width=1.0)
    c.text((2.9, 1.3), "cause", pos="right")
    c.segment((2.1, 1.0), (2.6, 1.6), color="accent", width=1.4)
    c.text((2.2, 0.55), "correlation is not causation", pos="below", color=MUTED)

    # warning 2: do not read past the edge
    x1, y1, s = 6.0, 0.75, 0.55
    c.rounded_rect(x1, y1, x1 + 1.2, y1 + 1.15, 0.06, color="muted", width=0.8, fill=tint("ink", 0.97))
    cloud(c, x1, y1, s, r=1.2)
    ends = [(x1 + s * t, y1 + s * (A + B * t)) for t in (0.15, 1.2 / s, 3.1)]
    c.segment(ends[0], ends[1], color="accent", width=1.2)
    c.segment(ends[1], ends[2], color="accent", width=1.2, dash="densely dashed")
    c.text((6.9, 0.55), "do not read past the edge", pos="below", color=MUTED)
