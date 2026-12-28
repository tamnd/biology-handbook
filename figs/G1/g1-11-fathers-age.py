"""G1, Chapter 11, fig:fathers-age. New point mutations in a child against the father's age, after Kong and
colleagues [@kong2012]. The line rises by about two mutations for each extra year, with dots scattered about it.
The exact axis values illustrate the linear fit.
"""

from _g1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure


OX, OY = 1.2, 0.9
AGE0, AGE1 = 15, 45
XSPAN = 8.6
YPERCOUNT = 0.044      # y per mutation


def px(age):
    return OX + (age - AGE0) / (AGE1 - AGE0) * XSPAN


def py(count):
    return OY + count * YPERCOUNT


def count_of(age):
    return 2 * age          # about two per year, 40 at age 20 and 80 at age 40


DOTS = [(18, 42), (21, 38), (24, 52), (27, 50), (30, 66), (33, 60), (36, 78), (39, 70), (42, 88),
        (20, 34), (29, 54), (38, 82)]


@figure("g1-11-fathers-age", size=(w(0.85), 3.0), aspect="auto",
        alt="A line chart. The horizontal axis is the father's age in years, from 15 to 45. The vertical axis"
            " is the number of new point mutations in the child, from 0 to about 80. A straight line rises from"
            " lower left to upper right, with a slope of about two mutations for each year of age. Several dots"
            " scatter close around the line. Two ages are marked with dashed guides: at age 20 the line is at"
            " about 40 mutations, and at age 40 it is at about 80, twice as many. A label above the line reads"
            " about two more each year. A note reads the mother's age does not change the count.")
def fathers_age(c):
    # axes
    c.segment((OX, OY), (px(AGE1) + 0.3, OY), color="ink", width=1.0, arrow="->")
    c.segment((OX, OY), (OX, py(90) + 0.2), color="ink", width=1.0, arrow="->")
    c.text((px(30), OY - 0.45), "father's age (years)", pos="below", size="footnotesize", color="mutedtext")
    c.text((OX, py(90) + 0.2), "new mutations in the child", pos="above", size="footnotesize", color="mutedtext")
    for age in (15, 25, 35, 45):
        c.tick((px(age), OY), (0, 1))
        c.text((px(age), OY), str(age), pos="below", size="footnotesize", color="mutedtext", math=False)
    for cnt in (40, 80):
        c.tick((OX, py(cnt)), (1, 0))
        c.text((OX - 0.1, py(cnt)), str(cnt), pos="left", size="footnotesize", color="mutedtext", math=False)

    # the fitted line
    c.segment((px(17), py(count_of(17))), (px(43), py(count_of(43))), color="ink", width=1.3)

    # scatter
    for age, cnt in DOTS:
        c.point((px(age), py(cnt)), color="accent", r=1.8)

    # guides at 20 and 40
    for age in (20, 40):
        c.segment((px(age), OY), (px(age), py(count_of(age))), color="muted", width=0.8, dash="dashed")
        c.segment((OX, py(count_of(age))), (px(age), py(count_of(age))), color="muted", width=0.8, dash="dashed")

    c.text((px(22.2), py(71)), "about two more each year", pos="center", size="footnotesize")
    c.text((px(30), py(23)), "the mother's age does", pos="center", size="footnotesize", color="mutedtext")
    c.text((px(30), py(16)), "not change the count", pos="center", size="footnotesize", color="mutedtext")
