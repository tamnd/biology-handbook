"""F1, Chapter 7, fig:chapter-map. The path of the chapter: the square and the cube, the surface-to-volume ratio,
feeding by diffusion, the ways a body wins surface back, the idea across scales, and the wrong ideas to watch for.
"""

from _f1_07 import cube, w
from _f1_map import path_map, warning
from bhb.figlib import figure


def square_and_cube(c, x, y, s=0.2):
    c.polygon([(x - 0.26, y - 0.1), (x - 0.08, y - 0.1), (x - 0.08, y + 0.08), (x - 0.26, y + 0.08)],
              color="ink", width=0.7, fill="white")
    cube(c, (x + 0.02, y - 0.1), 0.16, faces={"front"}, width=0.5)


def ratio_falls(c, x, y, s=0.2):
    cube(c, (x - 0.24, y - 0.08), 0.16, faces={"front", "top"}, width=0.5)
    c.segment((x - 0.02, y + 0.12), (x + 0.26, y - 0.12), color="accent", width=1.0, arrow="->")


def diffusion(c, x, y, s=0.2):
    for cx, r in ((x - 0.21, 0.09), (x + 0.1, 0.19)):       # a small cell and a large one, the same reach in both
        c.circle((cx, y), r, color="ink", width=0.8)
        c.point((cx, y), color="ink", r=1.0)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c.arrow((cx + r * dx, y + r * dy), (cx + (r - 0.07) * dx, y + (r - 0.07) * dy), color="accent", width=0.4)


def fold_branch(c, x, y, s=0.2):
    c.polyline([(x - 0.3, y - 0.12), (x - 0.25, y + 0.1), (x - 0.2, y - 0.12), (x - 0.15, y + 0.1),
                (x - 0.1, y - 0.12)], color="ink", width=0.7)                                       # the folded sheet
    c.segment((x + 0.05, y - 0.14), (x + 0.05, y), color="ink", width=0.7)                           # the tree
    for dx in (-0.08, 0.08):
        c.segment((x + 0.05, y), (x + 0.05 + dx, y + 0.13), color="ink", width=0.6)
    c.spline([(x + 0.23, y - 0.17), (x + 0.265, y), (x + 0.23, y + 0.17), (x + 0.195, y)], color="ink", width=0.7,
             closed=True)                                                                           # the thin leaf


def ladder(c, x, y, s=0.18):
    c.segment((x - 0.12, y - 0.2), (x - 0.12, y + 0.2), color="ink", width=0.8)
    c.segment((x + 0.12, y - 0.2), (x + 0.12, y + 0.2), color="ink", width=0.8)
    for k in range(4):
        yy = y - 0.15 + k * 0.1
        c.segment((x - 0.12, yy), (x + 0.12, yy), color="ink", width=0.6)


STOPS = [
    (square_and_cube, ["The square", "and the cube"]),
    (ratio_falls, ["Surface over", "volume"]),
    (diffusion, ["Feeding by", "diffusion"]),
    (fold_branch, ["Fold, branch", "and flatten"]),
    (ladder, ["Across", "scales"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-07-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, the square and the cube, a flat square beside a solid cube. Two, surface over volume, a"
            " cube with its skin shaded and a falling line. Three, feeding by diffusion, a small cell with"
            " arrows reaching the centre and a large one where they fall short. Four, fold, branch and flatten,"
            " a folded sheet, a branching tree and a thin leaf. Five, across scales, a ladder from a bacterium"
            " to a whale. Six, wrong ideas to watch for, a warning triangle. The first two build the tool, the"
            " third turns the ratio into a time, the fourth reads off the answers of the body, and the last two"
            " place it and clear up mistakes.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.4)
