"""F1, Chapter 7, fig:summary. The chapter in one picture. Volume grows as the cube of length while surface grows as
the square, so the surface-to-volume ratio falls as one over the length, by about a million from a bacterium to a
body. A body too large to feed a kept shape changes shape instead: it folds, branches, flattens or divides.
"""

from _f1_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def gut_icon(c, x, y):
    c.segment((x - 0.3, y - 0.18), (x + 0.3, y - 0.18), color="ink", width=0.8)
    for i in range(4):
        xx = x - 0.26 + i * 0.17
        c.rounded_rect(xx, y - 0.18, xx + 0.1, y + 0.22, 0.04, color="muted", width=0.6, fill=tint("accent", 0.85))


def lung_icon(c, x, y):
    c.segment((x, y - 0.2), (x, y), color="ink", width=0.8)
    c.segment((x, y), (x - 0.2, y + 0.2), color="ink", width=0.7)
    c.segment((x, y), (x + 0.2, y + 0.2), color="ink", width=0.7)
    c.circle((x - 0.2, y + 0.28), 0.09, color="muted", width=0.6, fill=tint("accent", 0.85))
    c.circle((x + 0.2, y + 0.28), 0.09, color="muted", width=0.6, fill=tint("accent", 0.85))


def leaf_icon(c, x, y):
    c.rounded_rect(x - 0.3, y - 0.05, x + 0.3, y + 0.12, 0.06, color="muted", width=0.7, fill=tint("accent", 0.85))


def cell_icon(c, x, y):
    c.circle((x, y), 0.26, color="ink", width=0.8, fill=tint("ink", 0.97))
    for dx, dy in [(-0.1, 0.08), (0.1, 0.05), (0.0, -0.1), (0.12, -0.1)]:
        c.circle((x + dx, y + dy), 0.05, color="muted", width=0.5, fill=tint("accent", 0.85))


@figure("f1-07-summary", size=(w(0.75), 3.4), aspect="equal",
        alt="The chapter in one picture. At the top, the rule: surface grows as length squared, volume as length"
            " cubed, so the surface-to-volume ratio falls as one over the length. Below it a line falls from left to"
            " right, from a bacterium with much skin for its bulk to a whole person with little, a fall of about a"
            " million. At the bottom a row of four escapes: a folded gut, a branched lung, a flat leaf and a cell full"
            " of small mitochondria, under the words change the shape and the surface need not fall.")
def summary(c):
    # the rule, at the top
    c.rounded_rect(0.3, 6.1, 6.9, 7.0, 0.18, color="ink", width=1.1, fill=tint("accent", 0.9))
    c.label((3.6, 6.55), r"S \propto L^2,\ \ V \propto L^3,\ \ S/V \propto 1/L", pos="center", size="small",
            color="ink")

    # the falling line
    c.segment((1.2, 5.4), (6.2, 3.9), color="accent", width=1.5)
    c.point((1.2, 5.4), color="ink", r=2.4)
    c.point((6.2, 3.9), color="ink", r=2.4)
    c.text((1.2, 5.7), "bacterium", pos="center", size="footnotesize", color="ink")
    c.text((1.2, 5.0), "much skin", pos="center", size="footnotesize", color="mutedtext")
    c.text((6.3, 4.32), "a person", pos="center", size="footnotesize", color="ink")
    c.text((6.2, 3.5), "little skin", pos="center", size="footnotesize", color="mutedtext")
    c.label((3.9, 5.0), r"\times\,\mathrm{a\ million}", pos="center", size="footnotesize", color="accent")

    # the four escapes, at the bottom
    gut_icon(c, 1.2, 2.0)
    lung_icon(c, 2.9, 2.0)
    leaf_icon(c, 4.6, 2.0)
    cell_icon(c, 6.2, 2.0)
    c.text((1.2, 1.4), "fold", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.9, 1.4), "branch", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.6, 1.4), "flatten", pos="center", size="footnotesize", color="mutedtext")
    c.text((6.2, 1.4), "divide", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.6, 0.7), "change the shape, and the surface need not fall", pos="center", size="footnotesize",
           color="ink")
