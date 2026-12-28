"""F4, Chapter 7, fig:chapter-map. The path of the chapter: from the case for the spread, through the variance and

the standard deviation, to the facts that the spread holds steady and that the coefficient of variation compares it
across scales.
"""

from _f4_07 import CODE, bars, elephant, mouse, stop_path, w  # noqa: F401
from bhb.figlib import figure, tint


def dots_spread(c, x, y):
    for dx, dy in ((-0.2, -0.04), (-0.12, 0.1), (-0.04, -0.14), (0.04, 0.17), (0.12, -0.02), (0.2, 0.06)):
        c.point((x + dx, y + dy), color="ink", r=1.6)


def dev_arrow(c, x, y):
    c.segment((x - 0.24, y - 0.12), (x + 0.24, y - 0.12), width=0.9)
    c.rounded_rect(x - 0.04, y - 0.12, x + 0.2, y + 0.12, 0.005, color="muted", width=0.8, fill=tint("ink", 0.85))
    c.path([(x - 0.04, y + 0.12), (x - 0.04, y - 0.11)], color="accent", width=1.0, arrow="->")
    c.point((x - 0.04, y + 0.14), color="ink", r=1.8)


def root_square(c, x, y):
    c.path([(x - 0.22, y - 0.01), (x - 0.18, y + 0.03), (x - 0.12, y - 0.14), (x - 0.05, y + 0.17), (x + 0.21, y + 0.17)],
           width=1.0)
    c.rounded_rect(x - 0.05, y - 0.13, x + 0.18, y + 0.1, 0.005, color="muted", width=0.8, fill=tint("ink", 0.85))


def two_widths(c, x, y):
    for y0, heights in ((y + 0.03, [0.05, 0.1, 0.17, 0.08, 0.04]),
                        (y - 0.2, [0.02, 0.04, 0.075, 0.115, 0.145, 0.145, 0.115, 0.075, 0.04, 0.02])):
        bars(c, x - 0.19, y0, heights, 0.38 / len(heights), fill=tint("ink", 0.8), gap=0.003)


def mouse_elephant(c, x, y):
    mouse(c, x - 0.16, y + 0.0, s=0.8)
    elephant(c, x + 0.09, y + 0.07, s=0.75)
    for dx in (-0.14, 0.1):
        c.text((x + dx, y - 0.14), r"\%", pos="center", size="scriptsize", color="accent")


STOPS = [
    (dots_spread, "1", ["Spread is", "the point"]),
    (dev_arrow, "2", ["Deviation", "and variance"]),
    (root_square, "3", ["Standard", "deviation"]),
    (two_widths, "4", ["Spread does", "not shrink"]),
    (mouse_elephant, "5", ["Comparing", "spreads"]),
]


@figure("f4-07-chapter-map", size=(w(0.9), 2.1),
        alt="A path with five stops, left to right, each with a number and a small icon. One, spread is the point, a"
            " row of dots of different heights. Two, the deviation and the variance, an arrow from a dot to a centre"
            " line with a small square on it. Three, the standard deviation, a square root sign over that square."
            " Four, spread does not shrink, a coarse histogram over a fine one of the same width. Five, comparing"
            " spreads, a mouse beside an elephant with equal percent tags. The first stop makes the case for the"
            " spread, the next two build the number, and the last two put it to work.")
def chapter_map(c):
    stop_path(c, STOPS)
