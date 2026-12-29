"""F6, Chapter 7, fig:f6-07-seedlings. Three plants, the table that a person writes, and the tidy table."""

from _f6_07 import cells, code, head, seedling, w
from bhb.figlib import figure

W, H = w(1), 3.0
HEIGHTS = {"A": ("12", "31", "58"), "B": ("9", "27", ""), "C": ("14", "35", "66")}


@figure("f6-07-seedlings", size=(W, H), aspect="equal",
        alt="Three bean seedlings A, B and C stand in pots, B without its tip. A wide table holds their heights "
            "on days 3, 6 and 9, with one empty cell for B. An arrow leads to a long table with nine rows of "
            "plant, day and height, from A 3 12 to C 9 66.")
def seedlings(c):
    c.view(0, W, 0, H)
    for x, name, mm in ((0.30, "A", 58), (0.84, "B", 33), (1.38, "C", 66)):
        seedling(c, x, 1.18, mm / 60, pot=0.38, tip=name != "B")
        code(c, x, 0.68, name)
    wide = [["plant", "3", "6", "9"], *[[p, *v] for p, v in HEIGHTS.items()]]
    cells(c, 1.80, 1.98, [0.50, 0.32, 0.32, 0.32], 0.25, wide, tinted=((2, 3),), red=((1, 1), (1, 2), (1, 3)), headmono=True)
    head(c, 2.53, 2.16, "wide")
    c.arrow((3.34, 1.48), (3.68, 1.48), width=1.4)
    long = [["plant", "day", "height"], *[[p, d, h] for p, v in HEIGHTS.items() for d, h in zip(("3", "6", "9"), v)]]
    assert len(long) == 10
    cells(c, 3.76, 2.66, [0.50, 0.42, 0.58], 0.25, long, tinted=((6, 2),), red=((1, 2), (2, 2), (3, 2)), headmono=True)
    head(c, 4.51, 2.84, "long")
