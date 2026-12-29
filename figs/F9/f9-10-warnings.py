"""F9, Chapter 10, fig:warnings. The letters of Peter Buxtun and what followed, from 1966 to 1973 [@tobin2022;
@adhocpanel1973]. Equal steps for equal years; each event stands at its month.
"""

from _f9_10 import CODE, axis, bracket, leader, w, words  # noqa: F401
from bhb.figlib import figure


def at(year, month=1):
    """The place of the middle of a month on the line, in inches."""
    return (year - 1966 + (month - 0.5) / 12) * 0.71


def tick(year):
    return (year - 1966) * 0.71


@figure("f9-10-warnings", size=(w(1), 2.6), aspect="equal",
        alt="A time line from 1966 to 1973 with equal steps for each year. Above the line, five dots: November 1966 "
            "first letter; November 1968 second letter; February 1969 a panel says, go on; July 1972 the newspapers; "
            "November 1972 the end. Below the line two brackets. The first, from November 1966 to July 1972, reads: "
            "letters inside the office. The second, from July 1972 to November 1972, reads: in public, four months.")
def warnings(c):
    axis(c, 0, 5.29, tick, range(1966, 1974), range(1966, 1974))
    for year, month, y, lines, pos in (
            (1966, 11, 0.45, ["November 1966", "first letter"], "right"),
            (1968, 11, 0.95, ["November 1968", "second letter"], "left"),
            (1969, 2, 0.45, ["February 1969", "a panel says: go on"], "right"),
            (1972, 7, 0.95, ["July 1972", "the newspapers"], "left"),
            (1972, 11, 1.45, ["November 1972", "the end"], "left")):
        x = at(year, month)
        leader(c, x, y + 0.05)
        words(c, x + (0.03 if pos == "right" else -0.03), y, lines, pos=pos)
    a, b, e = at(1966, 11), at(1972, 7), at(1972, 11)
    bracket(c, a, b - 0.02, -0.4)
    c.text(((a + b) / 2, -0.54), "letters inside the office", pos="center", size="footnotesize")
    c.path([(b + 0.02, -0.32), (b + 0.02, -0.4), (e, -0.4), (e, -0.32)], color="accent", width=1.4)
    c.segment(((b + e) / 2, -0.4), ((b + e) / 2, -0.75), color="accent", width=0.7)
    c.text((5.2, -0.87), "in public, four months", pos="left", size="footnotesize", color="accent")
