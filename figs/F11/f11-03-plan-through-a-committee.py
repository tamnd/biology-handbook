"""F11, Chapter 3, fig:plan-through-a-committee. The way of the invented plan Lamps by the marsh, in five panels."""

from _f11_03 import CODE, box, calendar, lens, mid, page, tick, w  # noqa: F401
from _f11_table import LOOKS, arms, empty_chair, hx, person, table
from bhb.figlib import figure, tint

WIDTHS = [0.92, 1.42, 1.03, 0.95, 0.94]
HEADS = [("it arrives",), ("it is read",), ("it is", "questioned"), ("it comes back", "changed"), ("it is", "watched")]
Y0, Y1 = 1.05, 2.25


@figure("f11-03-plan-through-a-committee", size=(w(1), 2.3), aspect="equal",
        alt="A strip of five panels. One, it arrives: a folder beside a calendar. Two, it is read: three people at a table "
            "and one empty chair. Three, it is questioned: a sheet with three marks, children, saliva, village. Four, it "
            "comes back changed: a second sheet with three ticks. Five, it is watched: a lamp beside reed, and a lens over "
            "a calendar. An arrow leads from panel four back to panel two: again, if needed.")
def plan(c):
    x, edges = 0.015, []
    for k, width in enumerate(WIDTHS):
        box(c, x, Y0, x + width, Y1, fill="white")
        mid(c, x + width / 2, Y0 - 0.12 - (0 if len(HEADS[k]) == 1 else 0.083), HEADS[k])
        edges.append((x, x + width))
        x += width
    # one: a folder and a calendar
    a = edges[0][0]
    c.path([(a + 0.1, 1.17), (a + 0.62, 1.17), (a + 0.62, 1.58), (a + 0.36, 1.58), (a + 0.31, 1.65), (a + 0.1, 1.65)],
           closed=True, color="ink", width=1.0, fill=hx("EADFBF"))
    page(c, a + 0.16, 1.2, a + 0.56, 1.52, (0.08, 0.16, 0.24))
    calendar(c, a + 0.47, 1.78, 0.38)
    # two: three people and an empty chair
    a, s, y = edges[1][0], 0.46, 1.16
    xs = [a + 0.2 + 0.345 * k for k in range(4)]
    for k in range(3):
        person(c, xs[k], y, s, hands=False, **LOOKS[k])
    empty_chair(c, xs[3], y, s)
    table(c, a + 0.04, a + 1.06, y, s)
    for k in range(3):
        arms(c, xs[k], y, s, LOOKS[k]["skin"], LOOKS[k]["cloth"])
    # three: a sheet with three marks
    a, b = edges[2]
    page(c, a + 0.06, 1.15, b - 0.06, 2.15)
    for k, name in enumerate(("children?", "saliva?", "village?")):
        h = 1.93 - 0.29 * k
        c.segment((a + 0.12, h), (a + 0.12, h - 0.001), color="ink", width=0.1)
        box(c, a + 0.12, h - 0.06, a + 0.17, h + 0.06, fill="ink", width=0.5)
        mid(c, a + 0.24, h, name, pos="right")
    # four: a second sheet with three ticks
    a, b = edges[3]
    page(c, a + 0.12, 1.25, b - 0.22, 2.17)
    page(c, a + 0.24, 1.14, b - 0.1, 2.05)
    for k in range(3):
        h = 1.86 - 0.27 * k
        tick(c, a + 0.37, h, 0.065)
        c.segment((a + 0.5, h), (b - 0.17, h), color="muted", width=0.9)
    # five: a lamp beside reed, a lens over a calendar
    a, b = edges[4]
    c.segment((a + 0.2, 1.14), (a + 0.2, 2.0), color="ink", width=2.0)
    c.path([(a + 0.2, 2.0), (a + 0.36, 2.06), (a + 0.42, 1.97), (a + 0.3, 1.94)], closed=True, color="ink", width=1.0,
           fill=hx("F6D97A"))
    for i, (d, h) in enumerate(((0.32, 0.38), (0.39, 0.5), (0.46, 0.33))):
        c.spline([(a + d, 1.14), (a + d, 1.14 + 0.6 * h), (a + d + 0.03, 1.14 + h)], color="series3", width=1.6)
    calendar(c, a + 0.52, 1.5, 0.34)
    lens(c, a + 0.68, 1.64, 0.13, 0.13)
    c.segment((a + 0.06, 1.14), (b - 0.06, 1.14), color="muted", width=1.0)
    # the way back
    p, q = sum(edges[3]) / 2, sum(edges[1]) / 2
    c.path([(p, 0.52), (p, 0.2), (q, 0.2)], color="ink", width=1.3)
    c.segment((q, 0.2), (q, 0.8), color="ink", width=1.3, arrow="->")
    mid(c, (p + q) / 2 - 0.05, 0.32, "again, if needed")
