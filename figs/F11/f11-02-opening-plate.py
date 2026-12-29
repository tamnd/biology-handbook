"""F11, Chapter 2, fig:opening-plate. The table of the committee in Seattle from above: seven chairs, five sheets, and
two places in the next room [@alexander1962]. The room is our drawing."""

from _f11_02 import CODE, WOOD, WOOD_EDGE, bed_top, box, chair_top, machine_top, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

TOP = [(1.3, ("lawyer",)), (2.2, ("minister",)), (3.1, ("banker",))]
BOTTOM = [(1.3, ("housewife",)), (2.2, ("state", "official")), (3.1, ("labour", "leader"))]


@figure("f11-02-opening-plate", size=(w(1), 3.1), aspect="equal",
        alt="A long table seen from above with seven chairs around it. Each chair has a label: lawyer, minister, banker, "
            "housewife, state official, labour leader, surgeon. Five plain sheets lie on the table, numbered 1 to 5. To "
            "the right, behind a wall, stand two empty beds, each with a machine beside it. An arrow from the table to "
            "the beds reads: two places. A line of text below the table reads: five people, no names.")
def opening_plate(c):
    for x, name in TOP:
        chair_top(c, x, 2.42, "down")
        mid(c, x, 2.78, name)
    for x, name in BOTTOM:
        chair_top(c, x, 1.04, "up")
        mid(c, x, 0.68 - 0.08 * (len(name) - 1), name)
    chair_top(c, 0.52, 1.73, "right")
    mid(c, 0.42, 1.37, "surgeon")
    c.rounded_rect(0.8, 1.27, 3.6, 2.19, 0.08, color="ink", width=1.2, fill=WOOD_EDGE)
    c.rounded_rect(0.85, 1.32, 3.55, 2.14, 0.06, color="muted", width=0.6, fill=WOOD)
    for k in range(5):
        x = 1.18 + 0.51 * k
        box(c, x - 0.17, 1.5, x + 0.17, 1.96, fill="white", width=0.8)
        mid(c, x, 1.84, str(k + 1))
        for j in range(3):
            c.segment((x - 0.11, 1.72 - 0.07 * j), (x + 0.11, 1.72 - 0.07 * j), color="muted", width=0.6)
    for y0, y1 in ((0.1, 1.5), (1.96, 3.0)):
        box(c, 3.84, y0, 3.94, y1, fill=tint("ink", 0.55), width=0.8)
    c.segment((3.66, 1.73), (4.16, 1.73), color="ink", width=1.6, arrow="->")
    mid(c, 4.62, 1.73, "two places")
    for y, m in ((2.38, 2.8), (0.98, 0.56)):
        bed_top(c, 4.66, y, 1.2)
        machine_top(c, 4.42, m, 1.0)
        for d in (0, 0.08):
            c.segment((4.36 + d, m + (-0.12 if m > y else 0.12)), (4.36 + d, y + (0.24 if m > y else -0.24)), color="muted",
                      width=1.0)
    words(c, 4.62, 2.8, "machine")
    mid(c, 2.2, 0.17, "five people, no names")
