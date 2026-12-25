"""F4, Chapter 7, fig:chapter-map. The path of the chapter: from the case for the spread, through the variance and

the standard deviation, to the facts that the spread holds steady and that the coefficient of variation compares it
across scales.
"""

from _f4_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def dots_spread(c, x, y):
    for dx, dy in ((-0.2, -0.1), (-0.08, 0.12), (0.05, -0.05), (0.18, 0.08), (0.0, 0.0)):
        c.point((x + dx, y + dy), color="ink", r=1.6)


def dev_arrow(c, x, y):
    c.segment((x - 0.22, y - 0.18), (x + 0.22, y - 0.18), width=0.9)
    c.point((x - 0.12, y + 0.14), color="ink", r=1.8)
    c.path([(x - 0.12, y + 0.14), (x - 0.12, y - 0.18)], width=0.8, arrow="->")
    c.rounded_rect(x + 0.04, y - 0.18, x + 0.18, y - 0.04, 0.02, width=0.8)


def root_square(c, x, y):
    c.text((x, y), r"$\sqrt{s^2}$", pos="center", size="footnotesize")


def two_widths(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.14, x - 0.02, y + 0.06, 0.02, width=0.8)
    c.rounded_rect(x + 0.02, y - 0.14, x + 0.22, y + 0.18, 0.02, width=0.8)


def mouse_elephant(c, x, y):
    c.circle((x - 0.14, y), 0.07, width=0.8)
    c.circle((x + 0.12, y), 0.14, width=0.8)
    c.text((x, y - 0.26), r"= \%", pos="center", size="scriptsize", color="mutedtext")


STOPS = [
    (1.0, dots_spread, "1", ["Spread is", "the point"]),
    (3.0, dev_arrow, "2", ["Deviation", "and variance"]),
    (5.0, root_square, "3", ["Standard", "deviation"]),
    (7.0, two_widths, "4", ["Spread does", "not shrink"]),
    (9.0, mouse_elephant, "5", ["Comparing", "spreads"]),
]


@figure("f4-07-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, spread is the point, a"
            " row of dots of different heights. Two, the deviation and the variance, an arrow from a dot to a centre"
            " line with a small square on it. Three, the standard deviation, a square root sign over that square."
            " Four, spread does not shrink, two histograms of different width marked same spread. Five, comparing"
            " spreads, a mouse beside an elephant with equal percent tags. The first stop makes the case for the"
            " spread, the next two build the number, and the last two put it to work.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
