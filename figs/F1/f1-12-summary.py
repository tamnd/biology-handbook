"""F1, Chapter 12, fig:summary. The chapter in one picture: one rule, doubling, carried from the two-day question

through the runaway sum of 132 doublings to the limit that always stops it.
"""

import math

from _f1_12 import CODE, bacterium, earth, w  # noqa: F401
from bhb.figlib import figure

CX = [1.9, 5.5, 9.1, 12.7]
HW, HH = 1.55, 2.3
YC = 3.2


def _box(c, cx):
    c.rounded_rect(cx - HW, YC - HH, cx + HW, YC + HH, 0.25, color="ink", width=1.0, fill="white")


@figure("f1-12-summary", size=(w(0.8), 2.4), aspect="auto",
        alt="Four boxes left to right joined by arrows. The first, the rule, reads number equals start times two"
            " to the n. The second, the question, shows a bacterium and a globe and reads one cell to the mass of"
            " the Earth. The third, the sum, reads 132 doublings equals about 44 hours. The fourth, the limit,"
            " shows an S-shaped curve levelling at a dashed line and reads a flask stops at about 40 doublings, the"
            " carrying capacity. One rule, doubling, carried from a question through a runaway sum to the limit"
            " that always stops it.")
def summary(c):
    for cx in CX:
        _box(c, cx)
    for a, b in zip(CX[:-1], CX[1:]):
        c.path([(a + HW + 0.05, YC), (b - HW - 0.05, YC)], color="ink", width=1.0, arrow="->")

    # Box 1: the rule.
    c.text((CX[0], YC + HH - 0.45), "the rule", pos="below", size="footnotesize")
    c.text((CX[0], YC + 0.4), "double", pos="below", size="footnotesize")
    c.text((CX[0], YC - 0.1), "n times:", pos="below", size="footnotesize")
    c.text((CX[0], YC - 0.7), "x2 each", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[0], YC - 1.2), "step", pos="below", size="footnotesize", color="mutedtext")

    # Box 2: the question.
    c.text((CX[1], YC + HH - 0.45), "the question", pos="below", size="footnotesize")
    bacterium(c, CX[1] - 0.7, YC + 0.9, s=0.3)
    earth(c, CX[1] + 0.6, YC + 0.9, s=0.4)
    c.text((CX[1], YC - 0.5), "one cell to", pos="below", size="footnotesize")
    c.text((CX[1], YC - 1.0), "the Earth", pos="below", size="footnotesize", color="mutedtext")

    # Box 3: the sum.
    c.text((CX[2], YC + HH - 0.45), "the sum", pos="below", size="footnotesize")
    c.text((CX[2], YC + 0.5), "132 doublings", pos="below", size="footnotesize")
    c.text((CX[2], YC - 0.1), "= about", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[2], YC - 0.6), "44 hours", pos="below", size="footnotesize")

    # Box 4: the limit.
    cx = CX[3]
    x0, x1 = cx - 1.1, cx + 1.1
    yb, yt = YC + 0.2, YC + 1.6
    cap = yt - 0.15
    c.segment((x0, cap), (x1, cap), color="muted", width=0.7, dash="dashed")
    pts = []
    for i in range(0, 41):
        t = i / 40.0
        v = 1.0 / (1.0 + math.exp(-10.0 * (t - 0.5)))
        pts.append((x0 + (x1 - x0) * t, yb + (cap - yb) * v))
    c.path(pts, color="ink", width=1.1)
    c.text((CX[3], YC + HH - 0.45), "the limit", pos="below", size="footnotesize")
    c.text((CX[3], YC - 0.7), "a flask stops at", pos="below", size="footnotesize")
    c.text((CX[3], YC - 1.2), "about 40 doublings", pos="below", size="footnotesize", color="mutedtext")
