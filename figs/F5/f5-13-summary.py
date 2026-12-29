"""F5, Chapter 13, fig:f5-13-summary (summary.md). The chapter on one page: a front that runs, and a pattern that
stands."""

import numpy as np

from _f5_13 import ACTIVATOR, CODE, HERE, INHIBITOR, both_ways, box, push, small_wave, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2


@figure("f5-13-summary", size=(W, H), aspect="equal",
        alt="Two halves. Above, under the words growth and movement: a front in three steps from left to right with an"
            " arrow named two root r D. Below, under the words two substances: a box named activator and a box named"
            " inhibitor, with dashed arrows. The activator has a plus arrow to itself and one to the inhibitor, the"
            " inhibitor has a minus arrow to the activator. Beside them stand a short double arrow for the activator, a"
            " long double arrow for the inhibitor, and a row of stripes.")
def summary(c):
    c.view(0, W, 0, H)
    c.text((0.05, 3.05), "growth and movement", pos="right", color="mutedtext")
    x = np.linspace(0.3, 4.9, 160)
    base, high = 2.0, 0.6
    c.path([(0.3, base), (5.1, base)], color="ink", width=0.8, arrow="->")
    for k, m in enumerate((1.2, 2.5, 3.8)):
        c.path([(a, base + high * small_wave((a - m) / 0.13)) for a in x], color=HERE, width=1.4)
        if k < 2:
            c.arrow((m + 0.12, base + high / 2), (m + 1.18, base + high / 2), width=1.1)
            c.text((m + 0.65, base + high / 2 + 0.14), "$2\\sqrt{rD}$")
    c.segment((0.05, 1.77), (W - 0.05, 1.77), color="light", width=0.8)

    c.text((0.05, 1.6), "two substances", pos="right", color="mutedtext")
    y = 0.95
    box(c, 0.8, y, "activator", ACTIVATOR, wide=0.86, high=0.36)
    box(c, 2.25, y, "inhibitor", INHIBITOR, wide=0.86, high=0.36)
    push(c, (0.55, y + 0.19), (0.42, y + 0.36), (0.8, y + 0.44), (1.14, y + 0.36), (1.02, y + 0.19), sign="+", at=(0.8, y + 0.44))
    push(c, (1.24, y + 0.08), (1.81, y + 0.08), sign="+", at=(1.52, y + 0.08))
    push(c, (1.81, y - 0.1), (1.24, y - 0.1), sign="-", at=(1.52, y - 0.1))
    both_ways(c, 0.8, 0.55, 0.17, color=ACTIVATOR, width=1.4)
    both_ways(c, 2.25, 0.55, 0.62, color=INHIBITOR, width=1.4)
    c.text((0.8, 0.33), "near")
    c.text((2.25, 0.33), "far")
    c.arrow((2.95, y), (3.35, y), width=1.2)
    for k in range(6):
        a = 3.55 + 0.29 * k
        c.path([(a, 0.55), (a + 0.145, 0.55), (a + 0.145, 1.35), (a, 1.35)], closed=True, color=None, fill=tint(ACTIVATOR, 0.15))
    c.path([(3.5, 0.55), (5.2, 0.55), (5.2, 1.35), (3.5, 1.35)], closed=True, color="ink", width=0.8)
    c.text((4.35, 0.33), "a pattern that stands")
