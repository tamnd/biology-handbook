"""F6, Chapter 13, fig:f6-13-time-parts (04-measure-before-you-change.md). The parts of the time of a program.

The times come from the printed run and the benchmark of examples/F6/c13parts."""

from _f6_13 import head, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.46
PARTS = [("read the files", "series4"), ("join the lines", "series1"), ("make the table", "series2"), ("look up", "series3")]
BEFORE, AFTER = (6, 286, 52, 29), (6, 2, 52, 29)
X0, MS = 0.22, 4.76 / 400


@figure("f6-13-time-parts", size=(W, H), aspect="equal",
        alt="Two bars of time in milliseconds. Before: read 6, join 286, table 52, look up 29, together 374. After the "
            "repair: read 6, join 2, table 52, look up 29, together 90. The scale goes from 0 to 400.")
def time_parts(c):
    c.view(0, W, 0, H)
    for (name, color), x in zip(PARTS, (0.22, 1.48, 2.76, 4.14)):
        rect(c, x, 2.24, 0.14, 0.14, fill=tint(color, 0.55), color="ink", width=0.7)
        say(c, x + 0.19, 2.31, name, pos="right")
    for title, parts, total, y in (("before", BEFORE, 374, 1.36), ("after the repair", AFTER, 90, 0.52)):
        x = X0
        for (_, color), ms in zip(PARTS, parts):
            wide = ms * MS
            rect(c, x, y, wide, 0.32, fill=tint(color, 0.55), color="ink", width=0.8)
            if ms > 20:
                say(c, x + wide / 2, y + 0.16, str(ms))
            x += wide
        say(c, x + 0.08, y + 0.16, f"{total} ms", pos="right")
        head(c, X0 + 0.34, y + 0.50, title, pos="right")
        marks = ((3, 0.036, 6),) if total == 374 else ((3, -0.03, 6), (7, 0.18, 2))      # the two parts too narrow for a number
        for middle, to, ms in marks:
            c.segment((X0 + middle * MS, y + 0.32), (X0 + to, y + 0.40), color="muted", width=0.6)
            say(c, X0 + to, y + 0.50, str(ms))
    c.arrow((X0, 0.42), (W - 0.02, 0.42), width=0.8)
    for t in range(0, 401, 100):
        c.segment((X0 + t * MS, 0.37), (X0 + t * MS, 0.42), width=0.8)
        say(c, X0 + t * MS, 0.26, str(t))
    say(c, W / 2, 0.08, "time in ms")
