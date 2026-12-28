"""F4, Chapter 12, fig:chapter-map. The path of the chapter: a count becomes a share, a tally meets an expected
ratio, two groupings go in a table, the table is tested, and small counts get a warning.
"""

from _f4_12 import CODE, w  # noqa: F401
from _f4_page import chapter_map as draw_map
from bhb.figlib import figure

SIZE = (w(0.9), 1.36)


def tally_icon(c, x, y):
    for dx in (-0.12, -0.04, 0.04, 0.12):
        c.segment((x + dx, y - 0.13), (x + dx, y + 0.13), width=0.9)
    c.segment((x - 0.18, y - 0.09), (x + 0.18, y + 0.09), width=0.9)


def bars_icon(c, x, y):
    c.rounded_rect(x - 0.15, y - 0.14, x - 0.02, y + 0.15, 0.01, width=0.9)
    c.rounded_rect(x + 0.02, y - 0.14, x + 0.15, y + 0.03, 0.01, width=0.9)


def grid(c, x, y, half):
    c.rounded_rect(x - half, y - half, x + half, y + half, 0.01, width=0.9)
    c.segment((x, y - half), (x, y + half), width=0.8)
    c.segment((x - half, y), (x + half, y), width=0.8)


def table_icon(c, x, y):
    grid(c, x, y, 0.15)


def test_icon(c, x, y):
    grid(c, x - 0.1, y, 0.09)
    c.text((x + 0.1, y), r"$\chi^2$", color="accent")


def small_icon(c, x, y):
    grid(c, x, y, 0.15)
    c.point((x - 0.075, y - 0.075), r=1.7, color="accent")


STOPS = [
    (tally_icon, ["A count is not", "a measurement"]),
    (bars_icon, ["Against an", "expected share"]),
    (table_icon, ["The contingency", "table"]),
    (test_icon, ["The chi-square", "test of a table"]),
    (small_icon, ["When counts", "are small"]),
]


@figure("f4-12-chapter-map", size=SIZE,
        alt="A path with five stops, left to right, each with a number and a small icon. One, a count is not a"
            " measurement, a group of tally marks. Two, against an expected share, two bars of unequal height. Three,"
            " the contingency table, a two by two grid. Four, the chi-square test of a table, a grid with the symbol"
            " chi squared beside it. Five, when the counts are small, a grid with one tiny count flagged. The first"
            " stop gives the summary, the middle stops build the test, and the last warns against small counts.")
def chapter_map(c):
    draw_map(c, *SIZE, STOPS)
