"""F9, Chapter 14, fig:f9-14-date-strip. Four clues that date one letter of Darwin."""

import datetime

from _f9_14 import CODE, box, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAYS = [(y, NAMES[datetime.date(y, 1, 29).weekday()]) for y in (1825, 1826, 1827)]
assert [d for _, d in DAYS] == ["Saturday", "Sunday", "Monday"]


@figure("f9-14-date-strip", size=(w(1), 3.5), panels=4, cols=2, aspect="equal",
        alt="Four panels in order. Panel a: a round postmark, JAN 30 1826. Panel b: the weekday of 29 January in "
            "1825, 1826 and 1827: Saturday, Sunday in colour, Monday. Panel c: three books with the year 1826. "
            "Panel d: a time line with a dot at 29 January, the friend is very ill, and a dot at 1 February, he "
            "dies.")
def date_strip(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 7.8, 0, 4.4)
    a.circle((3.9, 2.2), 1.95, color="ink", width=2.2)
    a.circle((3.9, 2.2), 1.68, color="ink", width=0.9)
    words(a, 3.9, 2.2, ["JAN", "30", "1826"], step=0.72, color="ink", size="small")
    a.caption = "The postmark"
    for k, (year, day) in enumerate(DAYS):
        y, hit = 3.55 - 1.35 * k, year == 1826
        rect(b, 0.7, y - 0.55, 7.1, y + 0.55, fill=tint("accent", 0.8) if hit else "white", color="accent" if hit else "muted", width=1.4 if hit else 0.9)
        words(b, 2.1, y, [str(year)], color="ink")
        words(b, 5.0, y, [day], color="ink")
    b.caption = "The weekday of 29 January"
    for k in range(3):
        x = 2.0 + 1.35 * k
        rect(c, x, 0.7, x + 1.15, 4.0, fill=tint("muted", 0.72))
        c.segment((x + 0.2, 3.55), (x + 0.95, 3.55), color="ink", width=1.2)
        c.segment((x + 0.2, 3.35), (x + 0.95, 3.35), color="ink", width=1.2)
        words(c, x + 0.57, 1.25, ["1826"], color="ink")
    c.segment((1.2, 0.7), (6.8, 0.7), color="ink", width=1.6)
    c.caption = "The novel that he names"
    d.segment((0.5, 2.2), (7.3, 2.2), color="ink", width=1.2)
    for k in range(5):
        d.segment((1.3 + 1.3 * k, 2.2), (1.3 + 1.3 * k, 2.02), color="ink", width=1.0)
    for x, day, what in ((1.95, "29 January", "very ill"), (5.85, "1 February", "he dies")):
        d.circle((x, 2.2), 0.15, color="ink", width=0.8, fill="accent")
        words(d, x, 3.05, [day], color="ink")
        words(d, x, 1.4, [what])
    d.caption = "The friend"
