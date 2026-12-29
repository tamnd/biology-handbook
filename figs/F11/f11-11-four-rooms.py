"""F11, Chapter 11, fig:four-rooms. Four levels of protection as an idea: no plan of a room, no measure, no number."""

from _f11_11 import CODE, box, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

ROWS = [
    ("who may", "enter", [("whoever", "knows", "the rules"), ("those who", "work there"), ("names", "on a list"),
                          ("a few,", "in pairs")]),
    ("what is", "kept in", [("spills",), ("splashes", "too"), ("air too",), ("everything",)]),
    ("the air", "", [("like any", "room"), ("like any", "room"), ("must not", "drift out"), ("held and", "cleaned")]),
    ("the waste", "", [("collected",), ("treated",), ("treated", "inside"), ("nothing", "leaves", "untreated")]),
]
YS = [1.98, 1.42, 0.9, 0.32]
CUTS = [2.3, 1.65, 1.17, 0.64]


@figure("f11-11-four-rooms", size=(w(1), 3.35), aspect="equal",
        alt="Four plain frames in a row, with walls that get thicker. Under each, four lines. Who may enter: whoever "
            "knows the rules; those who work there; names on a list; a few, in pairs. What is kept in: spills; "
            "splashes too; air too; everything. Air: like any room; like any room; must not drift out; held and "
            "cleaned. Waste: collected; treated; treated inside; nothing leaves untreated. A line reads: an idea, not "
            "a plan.")
def rooms(c):
    mid(c, 3.05, 3.3, "an idea, not a plan")
    for k in range(4):
        x, wall = 1.33 + 1.13 * k, 0.03 + 0.045 * k
        box(c, x - 0.34, 2.43, x + 0.34, 3.13, fill=tint("series4", 0.35))
        box(c, x - 0.34 + wall, 2.43 + wall, x + 0.34 - wall, 3.13 - wall, fill="white", width=0.8)
        c.circle((x, 2.78), 0.06, color="ink", width=1.0, fill=tint("ink", 0.6))
    for y, cut, (a, b, cells) in zip(YS, CUTS, ROWS, strict=True):
        c.segment((0.0, cut), (5.27, cut), color="muted", width=0.6)
        words(c, 0.0, y + (0.0825 if b else 0), (a, b) if b else a)
        for k, cell in enumerate(cells):
            mid(c, 1.33 + 1.13 * k, y, cell)
