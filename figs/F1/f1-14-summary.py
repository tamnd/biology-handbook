"""F1, Chapter 14, fig:summary. The chapter in one picture: one measure, carbon, carried from the whole living

world through the three great blocks and the contest of people against the wild to the lesson of the chapter.
"""

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

CX = [1.9, 5.5, 9.1, 12.7]
HW, HH = 1.6, 2.4
YC = 3.2


def _box(c, cx):
    c.rounded_rect(cx - HW, YC - HH, cx + HW, YC + HH, 0.25, color="ink", width=1.0, fill="white")


@figure("f1-14-summary", size=(w(1), 2.5), aspect="auto",
        alt="Four boxes left to right joined by arrows. The first, the unit, reads weigh life in carbon, 550"
            " gigatonnes in all. The second, the blocks, shows a large block, a smaller block and a tiny sliver and"
            " reads plants four fifths, microbes most of the rest, animals a sliver. The third, the contest, shows"
            " three bars and reads people outweigh wild mammals ten to one, livestock more. The fourth, the lesson,"
            " reads the weight of life is not where the eye looks. One measure, carbon, from the whole living world"
            " to the contest of people against the wild.")
def summary(c):
    for cx in CX:
        _box(c, cx)
    for a, b in zip(CX[:-1], CX[1:]):
        c.path([(a + HW + 0.05, YC), (b - HW - 0.05, YC)], color="ink", width=1.0, arrow="->")

    # Box 1: the unit.
    c.text((CX[0], YC + HH - 0.45), "the unit", pos="below", size="footnotesize")
    c.text((CX[0], YC + 0.4), "carbon,", pos="below", size="footnotesize")
    c.text((CX[0], YC - 0.1), "550 Gt C", pos="below", size="footnotesize")
    c.text((CX[0], YC - 0.7), "in all life", pos="below", size="footnotesize", color="mutedtext")

    # Box 2: the blocks.
    c.text((CX[1], YC + HH - 0.45), "the blocks", pos="below", size="footnotesize")
    c.rounded_rect(CX[1] - 1.1, YC - 0.6, CX[1] + 0.2, YC + 1.0, 0.05, color="ink", width=0.8,
                   fill=tint("ink", 0.8))
    c.rounded_rect(CX[1] + 0.2, YC - 0.6, CX[1] + 0.8, YC + 1.0, 0.04, color="ink", width=0.8,
                   fill=tint("ink", 0.9))
    c.rounded_rect(CX[1] + 0.8, YC - 0.6, CX[1] + 1.1, YC + 1.0, 0.03, color="ink", width=0.8,
                   fill=tint("ink", 0.2))
    c.text((CX[1], YC - 1.15), "plants, microbes,", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[1], YC - 1.6), "a sliver of animals", pos="below", size="footnotesize", color="mutedtext")

    # Box 3: the contest.
    c.text((CX[2], YC + HH - 0.45), "the contest", pos="below", size="footnotesize")
    for i, (frac, k) in enumerate([(1.0, 0.78), (0.6, 0.5), (0.08, 0.15)]):
        bx = CX[2] - 1.0
        by = YC + 0.9 - i * 0.6
        c.rounded_rect(bx, by - 0.2, bx + 2.0 * frac, by + 0.2, 0.05, color="ink", width=0.8, fill=tint("ink", k))
    c.text((CX[2], YC - 1.15), "people beat wild", pos="below", size="footnotesize", color="mutedtext")
    c.text((CX[2], YC - 1.6), "mammals ten to one", pos="below", size="footnotesize", color="mutedtext")

    # Box 4: the lesson.
    c.text((CX[3], YC + HH - 0.45), "the lesson", pos="below", size="footnotesize")
    c.text((CX[3], YC + 0.4), "the weight", pos="below", size="footnotesize")
    c.text((CX[3], YC - 0.1), "is not where", pos="below", size="footnotesize")
    c.text((CX[3], YC - 0.6), "the eye looks", pos="below", size="footnotesize", color="mutedtext")
