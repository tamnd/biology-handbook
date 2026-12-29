"""F11, Chapter 14, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_14 import CODE, box, bracket, crossing, hand, mid, parcel, screen, sheet, w  # noqa: F401
from _f11_table import empty_chair
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("life in", "a mirror"), ("the", "warning"), ("an order", "of DNA"), ("a model", "for all"), ("early", "or late"),
         ("who is in", "the room")]
STEP = 0.885


@figure("f11-14-chapter-map", size=(w(1), 2.75), aspect="equal",
        alt="At the head a bar of five fields: thinking, people, other living things, safety and misuse, acting. The "
            "fourth is full, and a small mark below it reads: you are here. Below runs a path with six stops, each "
            "with a small drawing. Life in a mirror: two hands. The warning: a sheet with names. An order of DNA: a "
            "parcel. A model for all: a screen. Early or late: two lines that cross. The room: an empty chair. A "
            "bracket under the first four stops reads: three new powers. A bracket under the last two reads: what "
            "joins them.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        box(c, x, 2.38, x + width, 2.68, fill=tint("ink", 0.75) if k == 3 else "white")
        mid(c, x + width / 2, 2.53, name)
        if k == 3:
            m = x + width / 2
            c.path([(m - 0.09, 2.24), (m, 2.34), (m + 0.09, 2.24)], closed=True, color="ink", width=0.8, fill="ink")
            mid(c, m, 2.13, "you are here")
        x += width
    xs = [0.43 + STEP * k for k in range(6)]
    y = 1.57
    c.segment((xs[0], 1.12), (xs[5], 1.12), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.12), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.12, str(k + 1))
        mid(c, x, 0.8, STOPS[k])
    hand(c, xs[0] - 0.19, y + 0.05, 0.34, side=1, width=0.9)
    hand(c, xs[0] + 0.19, y + 0.05, 0.34, side=-1, width=0.9)
    c.segment((xs[0], y - 0.22), (xs[0], y + 0.28), color="muted", width=0.8, dash="dashed")
    sheet(c, xs[1], y + 0.02, 0.36, 0.46, rows=6, names=True)
    parcel(c, xs[2], y - 0.02)
    screen(c, xs[3], y)
    crossing(c, xs[4], y)
    empty_chair(c, xs[5], y - 0.26, 0.38)
    for x0, x1, name in ((xs[0], xs[3], "three new powers"), (xs[4], xs[5], "what joins them")):
        bracket(c, x0 - 0.34, x1 + 0.34, 0.42)
        mid(c, (x0 + x1) / 2, 0.24, name)
