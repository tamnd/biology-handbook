"""F4, Chapter 5, fig:chapter-map. The path of the chapter: from what a sample stands for, through the fair draw and

the ways it goes wrong, to why size does not mend bias and how to draw places at random in the field.
"""

from _f4_04 import path_map
from _f4_05 import die, plant, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL


def circle_in_circle(c, x, y):
    c.circle((x, y), 0.44, width=0.9)
    c.circle((x + 0.14, y - 0.1), 0.14, width=0.9, fill=tint("ink", 0.7))


def die_over_list(c, x, y):
    die(c, x, y + 0.24, s=0.19, r=0.7)
    for k in range(3):
        c.segment((x - 0.26, y - 0.1 - k * 0.14), (x + 0.26, y - 0.1 - k * 0.14), color="muted", width=0.9)


def scoop(c, x, y):
    for dx in (-0.28, 0.0, 0.28):
        plant(c, x + dx, y + 0.2, h=0.2, leaf=0.07)                             # the far plants stay
    for dx in (-0.14, 0.02, 0.18):
        plant(c, x + dx, y - 0.32, h=0.26, leaf=0.06)                           # the near ones are in the scoop
    c.path([(x - 0.44, y + 0.0), (x - 0.27, y - 0.14), (x - 0.24, y - 0.38), (x + 0.28, y - 0.38), (x + 0.32, y - 0.14)],
           color="accent", width=1.2)


def two_targets(c, x, y):
    holes = ((-0.07, 0.09), (0.09, 0.05), (-0.09, -0.05), (0.06, -0.1), (0.0, 0.0))   # loose, then tight, both to the right
    for cx, k in ((x - 0.29, 1.0), (x + 0.29, 0.45)):
        for r in (0.26, 0.13):
            c.circle((cx, y), r, color="muted", width=0.7)
        for dx, dy in holes:
            c.point((cx + 0.12 + k * dx, y + k * dy), r=0.8)


def shaded_grid(c, x, y):
    x0, y0, s = x - 0.36, y - 0.36, 0.24
    for col, row in ((0, 1), (2, 0), (1, 2)):
        c.polygon([(x0 + col * s, y0 + row * s), (x0 + (col + 1) * s, y0 + row * s),
                   (x0 + (col + 1) * s, y0 + (row + 1) * s), (x0 + col * s, y0 + (row + 1) * s)],
                  color=None, fill=tint("accent", 0.6), layer=FILL)
    for k in range(4):
        c.segment((x0 + k * s, y0), (x0 + k * s, y0 + 3 * s), color="muted", width=0.7)
        c.segment((x0, y0 + k * s), (x0 + 3 * s, y0 + k * s), color="muted", width=0.7)


STOPS = [
    (1.0, circle_in_circle, "1", ["What a sample", "stands for"]),
    (3.0, die_over_list, "2", ["Every member", "a known chance"]),
    (5.0, scoop, "3", ["How a sample", "goes wrong"]),
    (7.0, two_targets, "4", ["A bigger", "biased sample"]),
    (9.0, shaded_grid, "5", ["Drawing places", "at random"]),
]


@figure("f4-05-chapter-map", size=(w(0.9), 1.6), aspect="equal",
        alt="A path with five stops, left to right, each with a number and a small icon. One, what a sample stands"
            " for, a small circle inside a large one. Two, every member a known chance, a die above a list of names."
            " Three, how a sample goes wrong, a scoop taking only the near plants in a field. Four, a bigger biased"
            " sample, two targets both off centre, one with loose holes and one with tight holes. Five, drawing"
            " places at random, a grid of squares with a few shaded. The first stop says what a sample is for, the next three"
            " build and guard the fair draw, and the last puts it to work.")
def chapter_map(c):
    path_map(c, STOPS)
