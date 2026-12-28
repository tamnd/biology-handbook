"""F1, Chapter 1, fig:chapter-map. The path of the chapter: from the tour of sizes, through powers of ten and the
size of a cell, to reading a size off a picture, the whole ladder together, and the wrong ideas to watch for.
"""

from _f1_01 import w
from _f1_map import path_map, warning
from bhb.figlib import figure


def rungs(c, x, y):
    for dx in (-0.09, 0.09):
        c.segment((dx, -0.19), (dx, 0.19), width=1.0)
    for dy in (-0.12, 0.0, 0.12):
        c.segment((-0.09, dy), (0.09, dy), width=0.8)


def times_ten(c, x, y):
    c.text((x, y), r"\times 10", size="footnotesize")


def cell_icon(c, x, y):
    c.circle((x, y), 0.2)
    c.circle((x + 0.07, y - 0.04), 0.08)


def ruler(c, x, y, s=0.22):
    c.rounded_rect(x - s * 1.5, y - s * 0.5, x + s * 1.5, y + s * 0.5, 0.03)
    for k in range(-1, 2):
        c.segment((x + k * s, y + s * 0.5), (x + k * s, y + s * 0.1), width=0.8)


def wide_rungs(c, x, y):
    for dx in (-0.13, 0.13):
        c.segment((dx, -0.33), (dx, 0.33), width=1.0)
    for k in range(7):
        c.segment((-0.13, -0.27 + 0.09 * k), (0.13, -0.27 + 0.09 * k), width=0.8)


STOPS = [
    (rungs, ["The tour", "of sizes"]),
    (times_ten, ["Powers", "of ten"]),
    (cell_icon, ["How big is", "a cell?"]),
    (ruler, ["Read a size", "off a picture"]),
    (wide_rungs, ["Sizes across", "scales"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-01-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, the tour of sizes, a little ladder. Two, powers of ten, the mark times ten. Three, how"
            " big is a cell, a round cell with a nucleus. Four, read a size off a picture, a short ruler. Five,"
            " sizes across scales, a tall ladder. Six, wrong ideas to watch for, a warning triangle. The first"
            " four build the method; the last two put the whole ladder together and clear up the common"
            " mistakes.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.42)
