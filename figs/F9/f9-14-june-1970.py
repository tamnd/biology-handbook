"""F9, Chapter 14, fig:f9-14-june-1970. Two groups, two meetings, one arrival and one day of print, to scale."""

import datetime

from _f9_14 import CODE, box, scale, w, words  # noqa: F401
from bhb.figlib import figure


def day(m, d):
    return (datetime.date(1970, m, d) - datetime.date(1970, 5, 20)).days


at = scale(0.8, 15.1, 0, day(6, 30))
AXIS = 3.35
assert day(6, 27) - day(6, 15) == 12


@figure("f9-14-june-1970", size=(w(1), 2.6), aspect="equal",
        alt="A time line to scale from 20 May to 30 June 1970. Bar, 22 to 29 May: Houston, Temin speaks. Bar, 4 "
            "to 9 June: Cold Spring Harbor, Baltimore speaks. Dot, 15 June: Temin's paper reaches the journal. "
            "Dot in colour, 27 June, 12 days later: both papers are printed.")
def june(c):
    c.view(0, 15.87, 0, 7.8)
    c.segment((at(0), AXIS), (at(day(6, 30)), AXIS), color="ink", width=1.2)
    for m, d, name in ((5, 20, "20 May"), (5, 30, "30 May"), (6, 10, "10 June"), (6, 20, "20 June"), (6, 30, "30 June")):
        x = at(day(m, d))
        c.segment((x, AXIS), (x, AXIS - 0.2), color="ink", width=1.0)
        words(c, x, AXIS - 0.6, [name])
    for d0, d1, x, lines in ((day(5, 22), day(5, 29), 2.15, ["Houston:", "Temin speaks"]),
                             (day(6, 4), day(6, 9), 6.4, ["Cold Spring Harbor:", "Baltimore speaks"])):
        c.segment((at(d0), AXIS), (at(d1), AXIS), color="ink", width=6.0)
        c.segment(((at(d0) + at(d1)) / 2, AXIS + 0.1), (x, 5.35), color="muted", width=0.9)
        box(c, x, 6.0, 2.95 if x < 5 else 4.0, 1.3, lines, color="ink")
    for d, x, lines, col in ((day(6, 15), 10.35, ["Temin's paper", "at the journal"], "ink"), (day(6, 27), 14.05, ["both papers", "are printed"], "accent")):
        c.segment((at(d), AXIS), (x, 5.35), color="muted", width=0.9)
        box(c, x, 6.0, 3.0, 1.3, lines, color=col)
        c.circle((at(d), AXIS), 0.16, color="ink", width=0.8, fill=col)
    a, b = at(day(6, 15)), at(day(6, 27))
    c.segment((a, 1.55), (b, 1.55), color="accent", width=1.4)
    for x in (a, b):
        c.segment((x, 1.35), (x, 1.75), color="accent", width=1.4)
    words(c, (a + b) / 2, 0.95, ["12 days"], color="ink")
