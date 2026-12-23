"""G1, Chapter 11, fig:muller-dose. The dose-response line for X-rays: the mutation rate rises in proportion to the
dose, meets the rate axis above zero at the spontaneous rate, and has no flat stretch, so there is no threshold
[@muller1927]. The axis numbers are a worked illustration of the shape.
"""

from _g1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure


OX, OY = 1.1, 0.9          # axis origin
DX = 2.1                   # x per unit dose
SPONT = 1.0                # rate-axis height of the spontaneous intercept, above the origin
SLOPE = 0.85               # rate-axis height added per unit dose


def px(d):
    return OX + d * DX


def py(h):
    return OY + h


@figure("g1-11-muller-dose", size=(w(0.85), 2.9), aspect="auto",
        alt="A line chart. The horizontal axis is the dose of X-rays, from zero to the right, with no numbers but an"
            " arrow and the word dose. The vertical axis is the mutation rate, with an arrow and the words mutation"
            " rate. A straight line rises from the lower left to the upper right. It does not start at zero on the"
            " vertical axis: it starts a little above zero, at a short tick marked spontaneous rate, which is where the"
            " line meets the axis at zero dose. Three dots sit on the line at doses marked one, two and three units, at"
            " heights roughly one, two and three steps above the spontaneous start, showing that double the dose gives"
            " double the induced rate. A dashed guide shows the line passing straight through, with no flat stretch"
            " near the origin, and a label reads no threshold: even a small dose adds some mutations.")
def muller_dose(c):
    # axes
    c.segment((OX, OY), (px(3.6), OY), color="ink", width=1.0, arrow="->")
    c.segment((OX, OY), (OX, py(SPONT + 3 * SLOPE + 0.6)), color="ink", width=1.0, arrow="->")
    c.text((px(3.6), OY), "dose", pos="below", size="footnotesize", color="mutedtext")
    c.text((OX, py(SPONT + 3 * SLOPE + 0.6)), "mutation rate", pos="above", size="footnotesize", color="mutedtext")

    # the straight dose-response line, from the spontaneous intercept up
    c.segment((px(0), py(SPONT)), (px(3.3), py(SPONT + 3.3 * SLOPE)), color="ink", width=1.3)

    # spontaneous intercept tick and label
    c.tick((OX, py(SPONT)), (1, 0))
    c.text((OX - 0.1, py(SPONT)), "spontaneous rate", pos="left", size="footnotesize", color="mutedtext")

    # dots at doses 1, 2, 3
    for d in (1, 2, 3):
        c.point((px(d), py(SPONT + d * SLOPE)), color="accent", r=2.4)
        c.tick((px(d), OY), (0, 1))
        c.text((px(d), OY), str(d), pos="below", size="footnotesize", color="mutedtext", math=False)

    # no-threshold guide near the origin
    c.segment((px(0), py(SPONT)), (px(0), OY), color="muted", width=0.8, dash="dashed")
    c.text((px(1.5), py(SPONT + 1.5 * SLOPE) + 0.5), "no threshold: any dose adds some",
           pos="above", size="footnotesize", color="accent")
