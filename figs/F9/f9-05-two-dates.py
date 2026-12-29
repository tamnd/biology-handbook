"""F9, Chapter 5, fig:f9-05-two-dates. When did Wallace's essay reach Darwin? (Davies 2012; Smith 2013)."""

from datetime import date

from _f9_05 import CODE, w  # noqa: F401
from bhb.figlib import figure

START, U = date(1858, 2, 1), 14.6 / 181     # units of the drawing for one day
MONTHS = ["February", "March", "April", "May", "June", "July"]


def at(month, day):
    return 0.6 + U * (date(1858, month, day) - START).days


def bar(c, a, b, y, color, dash="solid", fill="white"):
    c.polygon([(a, y - 0.26), (b, y - 0.26), (b, y + 0.26), (a, y + 0.26)], fill=fill, color=color, width=1.1,
              dash=dash)


@figure("f9-05-two-dates", size=(w(1), 2.3), aspect="equal",
        alt="A time line from February to July 1858. The upper dashed bar runs from 9 March to 3 June, 86 days, after"
            " Davies. The lower dashed bar runs from about 5 April to 18 June, 74 days, after van Wyhe and Rookmaaker."
            " Dots mark Darwin's note of 18 June and the reading of 1 July. The essay is a bar in February, because it"
            " has a month and no day.")
def two_dates(c):
    c.view(0, 15.87, -1.6, 5.3)
    c.segment((at(2, 1), 0), (at(7, 31), 0), color="muted", width=1.2)
    for k, name in enumerate(MONTHS):
        a, b = at(k + 2, 1), at(k + 3, 1) if k < 5 else at(7, 31)
        c.segment((a, -0.15), (a, 0.15), color="muted", width=1.0)
        c.text(((a + b) / 2, -0.55), "\\strut " + name, pos="center", size="footnotesize", color="mutedtext")
    c.segment((at(7, 31), -0.15), (at(7, 31), 0.15), color="muted", width=1.0)
    c.text((at(2, 1), -1.2), "\\strut 1858", pos="right", size="footnotesize", color="mutedtext")
    bar(c, at(2, 1), at(3, 1), 0.75, "ink", fill="light")
    c.text(((at(2, 1) + at(3, 1)) / 2, 1.4), "\\strut the essay", pos="center", size="footnotesize", color="ink")
    for (a, b, y, words_) in (((3, 9), (6, 3), 3.75, "Davies: 86 days"),
                              ((4, 5), (6, 18), 2.0, "van Wyhe and Rookmaaker: 74 days")):
        bar(c, at(*a), at(*b), y, "accent", dash="dashed")
        c.text(((at(*a) + at(*b)) / 2, y + 0.65), "\\strut " + words_, pos="center", size="footnotesize", color="ink")
    for (m, d, y, text, pos) in ((3, 9, 3.75, "9 March", "left"), (6, 3, 3.75, "3 June", "right"),
                                 (4, 5, 2.0, "about 5 April", "left"), (6, 18, 2.0, "18 June", "right")):
        c.text((at(m, d) + (0.1 if pos == "right" else -0.1), y), "\\strut " + text, pos=pos, size="footnotesize",
               color="accent")
    for m, d in ((6, 18), (7, 1)):
        c.point((at(m, d), 0), color="ink", r=3.2)
    c.segment((at(6, 18), 0.12), (at(6, 18), 0.5), color="ink", width=0.7)
    c.text((at(6, 18) + 0.1, 0.8), "\\strut Darwin's note", pos="left", size="footnotesize", color="ink")
    c.segment((at(7, 1), 0.12), (at(7, 1), 0.5), color="ink", width=0.7)
    c.text((at(7, 1) - 0.1, 0.8), "\\strut the reading", pos="right", size="footnotesize", color="ink")
