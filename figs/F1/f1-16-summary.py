"""F1, Chapter 16, fig:summary. The chapter in one picture: one idea, provenance, carried from the trail back to a

number's source, through the four parts a number carries and the two warning numbers, to the lesson of the volume,
that a number is worth the trail back to the measurement that made it.
"""

from _f1_16 import CODE, document, magnifier, w  # noqa: F401
from bhb.figlib import figure, tint

CX = [1.9, 5.5, 9.1, 12.7]
HW, HH = 1.6, 2.4
YC = 3.2


def _box(c, cx):
    c.rounded_rect(cx - HW, YC - HH, cx + HW, YC + HH, 0.25, color="ink", width=1.0, fill="white")


@figure("f1-16-summary", size=(w(1), 2.5), aspect="auto",
        alt="Four boxes left to right joined by arrows. The first, the trail, shows a magnifying glass and an"
            " arrow from a table back to a paper and reads trace a number to its primary source. The second, the"
            " parts, shows a card with four rows and reads method, organism, condition, range. The third, the"
            " warnings, shows two faded numbers and reads the ten to one claim and the amoeba genome lost their"
            " source. The fourth, the lesson, reads a number is worth the trail back to the measurement. One idea,"
            " provenance, from the trail back to the lesson of the volume.")
def summary(c):
    for cx in CX:
        _box(c, cx)
    for a, b in zip(CX[:-1], CX[1:]):
        c.path([(a + HW + 0.05, YC), (b - HW - 0.05, YC)], color="ink", width=1.0, arrow="->")

    # Box 1: the trail back.
    c.text((CX[0], YC + HH - 0.45), "the trail", pos="below", size="footnotesize")
    document(c, CX[0] + 0.55, YC + 0.5, s=0.8, fill=tint("ink", 0.9))
    magnifier(c, CX[0] - 0.5, YC + 0.8, s=0.9)
    c.path([(CX[0] + 0.5, YC - 0.1), (CX[0] - 0.4, YC - 0.1)], color="ink", width=0.9, arrow="->")
    c.text((CX[0], YC - 1.25), "trace to the", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[0], YC - 1.7), "primary source", pos="below", size="footnotesize", color="mutedtext")

    # Box 2: the parts.
    c.text((CX[1], YC + HH - 0.45), "the parts", pos="below", size="footnotesize")
    c.rounded_rect(CX[1] - 0.95, YC - 0.5, CX[1] + 0.95, YC + 1.1, 0.06, color="ink", width=0.8,
                   fill=tint("ink", 0.95))
    for k in range(4):
        yy = YC + 0.8 - 0.4 * k
        c.segment((CX[1] - 0.75, yy), (CX[1] + 0.75, yy), color="muted", width=0.6)
    c.text((CX[1], YC - 1.25), "method, organism,", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[1], YC - 1.7), "condition, range", pos="below", size="footnotesize", color="mutedtext")

    # Box 3: the warnings.
    c.text((CX[2], YC + HH - 0.45), "the warnings", pos="below", size="footnotesize")
    c.text((CX[2], YC + 0.75), "ten to one", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[2], YC + 0.2), "the amoeba", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[2], YC - 0.3), "genome", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[2], YC - 1.25), "lost their", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[2], YC - 1.7), "source", pos="below", size="footnotesize", color="mutedtext")

    # Box 4: the lesson.
    c.text((CX[3], YC + HH - 0.45), "the lesson", pos="below", size="footnotesize")
    c.text((CX[3], YC + 0.5), "a number is", pos="below", size="footnotesize")
    c.text((CX[3], YC), "worth the", pos="below", size="footnotesize")
    c.text((CX[3], YC - 0.5), "trail back", pos="below", size="footnotesize", color="mutedtext")
