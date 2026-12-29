"""F5, Chapter 15, fig:f5-15-chapter-map (index.md). The path of the chapter with its eight stops."""

from _f5_15 import CODE, FIT, path_map, rod, w  # noqa: F401
from bhb.figlib import figure


def channelled(z):
    z.path([(-0.09, 0.24), (-0.09, -0.23), (0.09, -0.23), (0.09, 0.24)], color="muted", width=1.0)
    x, y = z.at((0, -0.21))
    rod(z.c, x, y, y + 0.36 * z.k, 0.07 * z.k, width=0.8)


def scatter(z):
    z.path([(-0.24, 0.0), (0.24, 0.0)], color="muted", width=0.9)
    for x, y in ((-0.2, 0.17), (-0.12, 0.08), (-0.04, 0.06), (0.03, -0.04), (0.11, -0.07), (0.2, -0.18)):
        z.dot((x, y), r=1.4)


def box(z):
    z.path([(-0.2, -0.18), (0.2, -0.18), (0.2, 0.06), (-0.2, 0.06)], closed=True, width=1.0)
    z.path([(-0.23, 0.06), (0.23, 0.06), (0.23, 0.15), (-0.23, 0.15)], closed=True, width=1.0)
    z.path([(0, 0.06), (0, -0.04)], width=1.6)


def seesaw(z):
    z.path([(-0.25, -0.02), (0.23, 0.16)], width=1.4)
    z.path([(0, 0.06), (0.09, -0.18), (-0.09, -0.18)], closed=True, width=0.9)
    z.dot((-0.2, 0.05), r=2.2)


def part(z):
    z.path([(0, -0.23), (0, -0.05), (-0.18, 0.19)], width=1.0, arrow="->")
    z.path([(0, -0.05), (0.18, 0.19)], width=1.0, arrow="->")


def balance(z):
    z.path([(0, 0.17), (0, -0.2)], width=1.0)
    z.path([(-0.1, -0.2), (0.1, -0.2)], width=1.2)
    z.path([(-0.2, 0.12), (0.2, 0.19)], width=1.0)
    for x, y in ((-0.2, 0.12), (0.2, 0.19)):
        z.path([(x, y), (x - 0.07, y - 0.17), (x + 0.07, y - 0.17)], closed=True, width=0.7)


def scales(z):
    for x, r in ((-0.23, 0.035), (-0.1, 0.07), (0.12, 0.13)):
        z.circle((x, 0), r, width=0.9)


def warning(z):
    s = FIT
    z.path([(0, 0.72 * s), (0.7 * s, -0.46 * s), (-0.7 * s, -0.46 * s)], width=1.1, closed=True)
    z.text((0, -0.12 * s), "!")


STOPS = [
    (channelled, ["Rods in", "a channel"]),
    (scatter, ["Residuals with", "a pattern"]),
    (box, ["Data not", "seen before"]),
    (seesaw, ["Sensitive to", "one percent"]),
    (part, ["A rival", "mechanism"]),
    (balance, ["The measurement", "that decides"]),
    (scales, ["Across", "scales"]),
    (warning, ["Wrong", "ideas"]),
]


@figure("f5-15-chapter-map", size=(w(0.9), 2.3),
        alt="A path with eight stops in two rows, each with a small icon: a rod in a channel, dots on a slope about a"
            " line, a closed box, a see-saw, two arrows that part, a balance, three circles, and a warning triangle.")
def chapter_map(c):
    path_map(c, STOPS)
