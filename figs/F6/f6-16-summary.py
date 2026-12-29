"""F6, Chapter 16, fig:f6-16-summary (summary.md). What goes into the parcel, and what the stranger gets out of it."""

from _f6_16 import GLASS, bars, commit, lock, say, screen, sheet, sparrow, tick, w
from bhb.figlib import figure

W, H = w(1), 3.3
SIX = [161, 139, 217, 121, 71, 134]


@figure("f6-16-summary", size=(W, H), aspect="equal",
        alt="A sparrow and a computer with a picture of bars stand on the left. A parcel in the middle holds a sheet of "
            "code, a table, a row of versions, a lock and a licence. On the right another computer shows the same bars, "
            "with a tick.")
def summary(c):
    c.view(0, W, 0, H)
    sparrow(c, 0.62, 2.30, 0.62)
    a, b, l, h = screen(c, 0.62, 0.96, 1.08)
    bars(c, a + 0.12, b + 0.10, l - a - 0.24, 0.40, SIX)
    say(c, 0.62, 0.62, "your computer")
    c.arrow((1.24, 1.62), (1.54, 1.62), width=1.5)
    c.rounded_rect(1.60, 0.66, 3.70, 2.72, 0.08, fill=GLASS, color="ink", width=1.4)
    # what the parcel holds
    sheet(c, 1.78, 1.86, 0.44, 0.62, lines=4)
    say(c, 2.00, 1.68, "code")
    x, y = 2.42, 2.40
    for i in range(5):
        c.segment((x, y - 0.12 * i), (x + 0.45, y - 0.12 * i), color="ink" if i in (0, 4) else "muted", width=0.9)
    for i in range(4):
        c.segment((x + 0.15 * i, y), (x + 0.15 * i, y - 0.48), color="ink" if i in (0, 3) else "muted", width=0.9)
    say(c, 2.65, 1.68, "data")
    lock(c, 3.13, 1.90, 0.36)
    say(c, 3.31, 1.68, "seals")
    c.segment((1.80, 1.20), (2.44, 1.20), color="ink", width=1.5)
    for i, kind in enumerate(("", "bad", "good")):
        commit(c, 1.86 + 0.27 * i, 1.20, 0.09, kind)
    say(c, 2.13, 0.86, "versions")
    sheet(c, 2.98, 1.04, 0.40, 0.46, lines=2)
    say(c, 3.18, 0.86, "licences")
    c.arrow((3.76, 1.62), (4.06, 1.62), width=1.5)
    a, b, l, h = screen(c, 4.66, 0.96, 1.08)
    bars(c, a + 0.12, b + 0.10, l - a - 0.24, 0.40, SIX)
    say(c, 4.66, 0.62, "a stranger's")
    tick(c, 4.66, 2.28, 0.44, width=3.0)
    say(c, 4.66, 2.64, "the same picture")
