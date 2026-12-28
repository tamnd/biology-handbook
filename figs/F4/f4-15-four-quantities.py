"""F4, Chapter 15, fig:four-quantities. The four linked quantities of a study: the effect size, the sample size, the
significance level and the power. They sit in a ring, joined, because fixing any three sets the fourth.
"""

from _f4_15 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Four rounded boxes set at the points of a diamond, joined by lines into a ring. The top box reads power, the"
       " chance of a catch. The right box reads sample size, how many units. The bottom box reads significance level,"
       " the false-alarm rate. The left box reads effect size, the signal in units of spread. In the middle of the"
       " ring a note reads fix any three and the fourth is set.")

CX, CY = 4.9, 2.9
BOXES = [
    (CX, CY + 1.9, "power", "the chance of a catch"),
    (CX + 3.2, CY, "sample size", "how many units"),
    (CX, CY - 1.9, "significance level", "the false-alarm rate"),
    (CX - 3.2, CY, "effect size", "the signal over the spread"),
]
HW, HH = 1.5, 0.52


def box_edge(i):
    x, y = BOXES[i][0], BOXES[i][1]
    return x, y


@figure("f4-15-four-quantities", size=(w(0.91), 3.3), aspect="auto", alt=ALT)
def four_quantities(c):
    # the ring joining neighbours
    for i in range(4):
        x0, y0 = box_edge(i)
        x1, y1 = box_edge((i + 1) % 4)
        c.segment((x0, y0), (x1, y1), color="muted", width=1.0)

    c.text((CX, CY + 0.28), "fix any three", pos="center", size="scriptsize", color="mutedtext")
    c.text((CX, CY - 0.18), "and the fourth is set", pos="center", size="scriptsize", color="mutedtext")

    for x, y, title, sub in BOXES:
        c.rounded_rect(x - HW, y - HH, x + HW, y + HH, 0.08, color="mutedtext", width=1.0,
                       fill=tint("accent", 0.9))
        c.text((x, y + 0.16), title, pos="center", size="footnotesize")
        c.text((x, y - 0.24), sub, pos="center", size="scriptsize", color="mutedtext")
