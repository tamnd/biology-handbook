"""F11, Chapter 5, fig:cousins. One person takes a test, and the dots show how much it tells about each relative."""

import math

from _f11_05 import CODE, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

R = 0.25
ROWS = (3.29, 2.36, 1.43, 0.5)       # the four generations, from the top


def cloud(n: int, square: bool) -> list[tuple[float, float]]:
    """The places of n dots inside a circle or a square of half width R."""
    if n == 32:                       # rows of a full circle
        rows = (4, 6, 6, 6, 6, 4)
        return [((i - (m - 1) / 2) * 0.069, (2.5 - j) * 0.069) for j, m in enumerate(rows) for i in range(m)]
    side = math.ceil(math.sqrt(n))
    down = math.ceil(n / side)
    return [((i % side - (min(side, n - side * (i // side)) - 1) / 2) * 0.085, ((down - 1) / 2 - i // side) * 0.085)
            for i in range(n)]


def person(c, x, y, sex, n=0, bold=False):
    line = 2.2 if bold else 1.1
    if sex == "m":
        r = 0.9 * R
        c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, color="ink", width=line,
               fill="white")
    else:
        c.circle((x, y), R, color="ink", width=line, fill="white")
    for dx, dy in cloud(n, sex == "m") if n else ():
        c.circle((x + dx, y + dy), 0.026, n=24, color="series1", width=0.3, fill="series1")


def family(c, xm, y, child_y, xs):
    """The line of descent from the middle of a couple to the children."""
    bus = child_y + 0.34
    c.segment((xm, y), (xm, bus), color="ink", width=1.0)
    c.segment((min([xm, *xs]), bus), (max([xm, *xs]), bus), color="ink", width=1.0)
    for x in xs:
        c.segment((x, bus), (x, child_y), color="ink", width=1.0)


@figure("f11-05-cousins", size=(w(1), 3.5), aspect="equal",
        alt="A family tree of four generations. At the bottom left stands a circle with the word you and 32 "
            "dots. Beside it is a sister with 16 dots, and above them the father and the mother with 16 each."
            " The aunt has 8 dots, and her child, the first cousin, 4. Above, two grandparents have 8 each, "
            "and the grandmother's brother, the great-uncle, 4. At the top two great-grandparents have 4 "
            "each. The great-uncle's child, the mother's cousin, has 2, and his grandchild, the second "
            "cousin, 1.")
def cousins(c):
    y1, y2, y3, y4 = ROWS
    for a, b, y in ((2.55, 3.25, y1), (1.2, 1.9, y2), (3.9, 4.6, y2), (0.45, 1.15, y3), (1.95, 2.65, y3), (4.25, 4.95, y3)):
        c.segment((a, y), (b, y), color="ink", width=1.0)
    family(c, 2.9, y1, y2, (1.9, 3.9))
    family(c, 1.55, y2, y3, (1.15, 1.95))
    family(c, 4.25, y2, y3, (4.25,))
    family(c, 0.8, y3, y4, (0.45, 1.15))
    family(c, 2.3, y3, y4, (2.3,))
    family(c, 4.6, y3, y4, (4.6,))
    for x, y, sex, n in ((2.55, y1, "m", 4), (3.25, y1, "f", 4), (1.2, y2, "m", 8), (1.9, y2, "f", 8), (3.9, y2, "m", 4),
                         (4.6, y2, "f", 0), (0.45, y3, "m", 16), (1.15, y3, "f", 16), (1.95, y3, "f", 8), (2.65, y3, "m", 0),
                         (4.25, y3, "m", 2), (4.95, y3, "f", 0), (1.15, y4, "f", 16), (2.3, y4, "m", 4), (4.6, y4, "f", 1)):
        person(c, x, y, sex, n)
    person(c, 0.45, y4, "f", 32, bold=True)
    words(c, 3.58, y1 + 0.08, ("great-grandparents,", "4 each"))
    words(c, 0.88, y2 + 0.08, ("grandparents,", "8 each"), pos="left")
    words(c, 3.6, y2 - 0.1, "great-uncle, 4", pos="left")
    words(c, 3.95, y3 + 0.08, ("mother's", "cousin, 2"), pos="left")
    for x, y, name in ((0.45, y3, "father, 16"), (1.15, y3, "mother, 16"), (1.95, y3, "aunt, 8"), (0.45, y4, "you, 32"),
                       (1.15, y4, "sister, 16"), (2.3, y4, "first cousin, 4"), (4.6, y4, "second cousin, 1")):
        mid(c, x, y - 0.36, name)
