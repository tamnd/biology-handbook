"""E1, Chapter 11, fig:e1-11-turkey-rule (03-when-helping-spreads.md). The young of male turkeys by role, and the rule
rb > c as a line. Numbers of Krakauer (2005)."""

from _e1_11 import CODE, FAINT, GREY, bars, frame, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-11-turkey-rule", size=(w(1), 7.3 / 2.54), aspect="equal",
        alt="Two panels. Panel a: a bar chart of the mean number of young for each male: dominant male 7.0, single male"
            " 0.9, helper 0. Panel b: a square graph with the cost divided by the benefit from 0 to 1 on the horizontal"
            " axis and relatedness from 0 to 1 on the vertical axis. A diagonal line runs from corner to corner. The"
            " area above it is shaded and marked helping spreads; the area below is marked helping is lost. A dot for"
            " the turkeys stands at 0.15 and 0.42, above the line.")
def turkey_rule(c):
    b, cost, r = 7.0 - 0.9, 0.9, 0.42
    assert round(49 / 7, 1) == 7.0 and round(13 / 14, 1) == 0.9 and round(cost / b, 2) == 0.15
    assert round(r * b - cost, 1) == 1.7
    sheet(c, 13.4, 7.3)
    words(c, 0.0, 6.95, "(a) young for each male", pos="right")
    bars(c, (0.6, 1.1, 5.9, 5.9), 8, 2, [(7.0, "7.0", "dominant", GREY), (0.9, "0.9", "single", GREY),
                                        (0, "0", "helper", GREY)])
    words(c, 7.0, 6.95, "(b) the rule as a line", pos="right")
    at = (8.1, 1.1, 12.9, 5.9)
    c.polygon([(at[0], at[1]), (at[2], at[3]), (at[0], at[3])], fill=FAINT, color=None)
    f = frame(c, (0, 1), (0, 1), at, [0, 0.25, 0.5, 0.75, 1], [0, 0.25, 0.5, 0.75, 1])
    c.segment(f(0, 0), f(1, 1), width=1.5)
    words(c, *f(0.36, 0.86), "helping spreads")
    words(c, *f(0.67, 0.2), "helping is lost")
    c.point(f(cost / b, r), color="accent", r=3.0)
    words(c, *f(cost / b, r + 0.1), "turkeys", color="accent")
    c.label((at[0] - 0.1, at[3] + 0.42), "r", pos="center")
    c.label(((at[0] + at[2]) / 2, 0.25), "c/b", pos="center")
