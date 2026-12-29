"""F11, Chapter 3, fig:minutes-or-days. The times of 13 March 2006 in the report, and the change that it asked for."""

from _f11_03 import CODE, box, lens, mid, walker, w  # noqa: F401
from bhb.figlib import figure, tint

X0, PER = 0.4, 0.0375       # inches at 08:00, inches for a minute
TIMES = (0, 20, 30, 40, 50, 60)


@figure("f11-03-minutes-or-days", size=(w(1), 3.05), aspect="equal",
        alt="Two time lines. The upper one shows 13 March 2006 from 8 to 10 o'clock: six small persons stand at 08:00, "
            "08:20, 08:30, 08:40, 08:50 and 09:00. A band marks the time from 08:50 to 09:30, when the first sign could "
            "show in the first person. The lower line shows one person, a wide gap with a lens and the words look, then "
            "decide, and then the other five.")
def clock(c):
    y = 1.86
    a, b = X0 + 50 * PER, X0 + 90 * PER
    box(c, a, y, b, y + 0.62, fill=tint("ink", 0.88), color=tint("ink", 0.88), width=0.3)
    mid(c, a, y + 0.88, ("the first sign could show", "in the first person"), pos="right")
    c.segment((a, y + 0.56), (a, y + 0.95), color="ink", width=1.2, dash="dashed")
    mid(c, 0.02, y + 1.0, "13 March 2006", pos="right", color="muted")
    c.segment((X0 - 0.15, y), (X0 + 126 * PER, y), color="ink", width=1.4, arrow="->")
    for m, name in ((0, "8 o'clock"), (60, "9 o'clock"), (120, "10 o'clock")):
        c.segment((X0 + m * PER, y - 0.05), (X0 + m * PER, y + 0.05), color="ink", width=1.4)
        mid(c, X0 + m * PER, y - 0.17, name)
    for m in TIMES:
        walker(c, X0 + m * PER, y + 0.03, 0.72)
    y = 0.22
    mid(c, 0.02, y + 0.92, "what the report asked for", pos="right", color="muted")
    c.segment((X0 - 0.15, y), (X0 + 126 * PER, y), color="ink", width=1.4, arrow="->")
    walker(c, X0, y + 0.03, 0.72)
    c.segment((X0 + 0.25, y + 0.25), (2.95, y + 0.25), color="muted", width=1.0, arrow="->")
    lens(c, 1.0, y + 0.42, 0.14, 0.15, fill="white")
    mid(c, 1.35, y + 0.42, "look, then decide", pos="right")
    for k in range(5):
        walker(c, 3.2 + 0.4 * k, y + 0.03, 0.72)
