"""F1, Chapter 15, fig:summary. The chapter in one picture: the log-log tool, the three-quarter law, the open

debate over the slope, and the shared pace of life, from the way we read a straight line on paper to the beats of
a life.
"""

from _f1_15 import CODE, w  # noqa: F401
from bhb.figlib import figure

CX = [1.9, 5.5, 9.1, 12.7]
HW, HH = 1.6, 2.4
YC = 3.2


def _box(c, cx):
    c.rounded_rect(cx - HW, YC - HH, cx + HW, YC + HH, 0.25, color="ink", width=1.0, fill="white")


@figure("f1-15-summary", size=(w(1), 2.5), aspect="auto",
        alt="Four boxes left to right joined by arrows. The first, the tool, shows a straight rising line on grid"
            " paper and reads a power law is a straight line on log-log paper, its slope is the exponent. The second,"
            " the law, shows a line of gentle slope and reads resting power rises as mass to the three quarters, so"
            " power per kilogram falls. The third, the debate, shows two lines fanning apart and reads is the slope"
            " three quarters or two thirds, the question is still open. The fourth, the pace, shows a small fast"
            " pulse and a large slow pulse and reads small life runs fast, large life runs slow, the beats of a life"
            " come out about the same.")
def summary(c):
    for cx in CX:
        _box(c, cx)
    for a, b in zip(CX[:-1], CX[1:]):
        c.path([(a + HW + 0.05, YC), (b - HW - 0.05, YC)], color="ink", width=1.0, arrow="->")

    # Box 1: the tool.
    c.text((CX[0], YC + HH - 0.45), "the tool", pos="below", size="footnotesize")
    c.segment((CX[0] - 0.9, YC - 0.4), (CX[0] + 0.9, YC - 0.4), color="muted", width=0.8)
    c.segment((CX[0] - 0.9, YC - 0.4), (CX[0] - 0.9, YC + 0.9), color="muted", width=0.8)
    c.path([(CX[0] - 0.9, YC - 0.2), (CX[0] + 0.9, YC + 0.8)], color="ink", width=1.0)
    c.text((CX[0], YC - 1.15), "slope is the", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[0], YC - 1.6), "exponent", pos="below", size="footnotesize", color="mutedtext")

    # Box 2: the law.
    c.text((CX[1], YC + HH - 0.45), "the law", pos="below", size="footnotesize")
    c.segment((CX[1] - 0.9, YC - 0.4), (CX[1] + 0.9, YC - 0.4), color="muted", width=0.8)
    c.segment((CX[1] - 0.9, YC - 0.4), (CX[1] - 0.9, YC + 0.9), color="muted", width=0.8)
    c.path([(CX[1] - 0.9, YC - 0.2), (CX[1] + 0.9, YC + 0.55)], color="ink", width=1.0)
    c.text((CX[1], YC - 1.15), "power as mass", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[1], YC - 1.6), "to the 3/4", pos="below", size="footnotesize", color="mutedtext")

    # Box 3: the debate.
    c.text((CX[2], YC + HH - 0.45), "the debate", pos="below", size="footnotesize")
    c.path([(CX[2] - 0.9, YC - 0.2), (CX[2] + 0.9, YC + 0.7)], color="ink", width=1.0)
    c.path([(CX[2] - 0.9, YC - 0.2), (CX[2] + 0.9, YC + 0.3)], color="ink", width=1.0, dash="dashed")
    c.text((CX[2], YC - 1.15), "3/4 or 2/3,", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[2], YC - 1.6), "still open", pos="below", size="footnotesize", color="mutedtext")

    # Box 4: the pace.
    c.text((CX[3], YC + HH - 0.45), "the pace", pos="below", size="footnotesize")
    c.text((CX[3], YC + 0.4), "small fast,", pos="below", size="footnotesize")
    c.text((CX[3], YC - 0.1), "large slow,", pos="below", size="footnotesize")
    c.text((CX[3], YC - 0.7), "same beats", pos="below", size="footnotesize", color="mutedtext")
