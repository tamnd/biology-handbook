"""G1, Chapter 15, fig:environment-blur. How sharp classes become a smooth curve: the genes alone give five sharp
bars, the conditions of life spread each class into a rounded bump, and the overlapping bumps add together into one
continuous bell curve.
"""

import math

from _g1_15 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint

BASE = 1.0
PEAK = 2.0
COUNTS = [1, 4, 6, 4, 1]
FILL = tint("ink", 0.35)


def bump(cx, mean, sd, amp, x0, x1, n=40):
    return [(x0 + (x1 - x0) * i / n, BASE + amp * math.exp(-0.5 * (((x0 + (x1 - x0) * i / n) - mean) / sd) ** 2))
            for i in range(n + 1)]


@figure("g1-15-environment-blur", size=(w(1), 3.0), aspect="auto",
        alt="Three charts in a row with arrows between them. The first, titled genes alone, shows five sharp bars in"
            " the ratio one to four to six to four to one. The second, titled each class spread by the conditions,"
            " shows the same five classes, but each bar is now a small rounded bump instead of a sharp bar, and the"
            " bumps overlap their neighbours. The third, titled what you measure, shows one smooth bell-shaped curve"
            " with no gaps, formed by adding the overlapping bumps together. A label reads genes set the classes; the"
            " conditions smooth them into a curve.")
def environment_blur(c):
    top = max(COUNTS)

    # panel 1: genes alone, sharp bars
    cx = 2.2
    pos1 = [cx + (k - 2) * 0.42 for k in range(5)]
    for x, v in zip(pos1, COUNTS):
        bar(c, x, BASE, BASE + PEAK * v / top, 0.34, fill=FILL, edge="ink")
    c.segment((cx - 1.2, BASE), (cx + 1.2, BASE), color="ink", width=1.0)
    c.text((cx, 3.4), "genes alone", pos="center", size="footnotesize")

    # panel 2: each class spread into a rounded bump
    cx = 6.4
    pos2 = [cx + (k - 2) * 0.42 for k in range(5)]
    for x, v in zip(pos2, COUNTS):
        c.spline(bump(cx, x, 0.3, PEAK * v / top, x - 0.9, x + 0.9), color="muted", width=1.0)
    c.segment((cx - 1.75, BASE), (cx + 1.75, BASE), color="ink", width=1.0)
    c.text((cx, 3.4), "each class spread by the conditions", pos="center", size="footnotesize")

    # panel 3: the sum, one smooth curve
    cx = 10.9
    xs = [cx - 1.8 + 3.6 * i / 80 for i in range(81)]
    curve = []
    for x in xs:
        y = sum(PEAK * v / top * math.exp(-0.5 * ((x - (cx + (k - 2) * 0.42)) / 0.3) ** 2)
                for k, v in enumerate(COUNTS))
        curve.append((x, BASE + 0.5 * y))
    c.spline(curve, color="ink", width=1.4)
    c.segment((cx - 1.8, BASE), (cx + 1.8, BASE), color="ink", width=1.0)
    c.text((cx, 3.4), "what you measure", pos="center", size="footnotesize")

    c.arrow((4.0, 2.0), (4.7, 2.0), color="muted", width=1.0)
    c.arrow((8.4, 2.0), (9.1, 2.0), color="muted", width=1.0)
    c.text((6.4, 0.55), "genes set the classes; the conditions smooth them into a curve", pos="center",
           size="footnotesize", color="mutedtext")
