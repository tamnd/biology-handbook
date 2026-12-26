"""F4, Chapter 12, fig:chapter-map. The path of the chapter: a count becomes a share, a tally meets an expected
ratio, two groupings go in a table, the table is tested, and small counts get a warning.
"""

from _f4_12 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def tally_icon(c, x, y):
    for dx in (-0.16, -0.08, 0.0, 0.08):
        c.segment((x + dx, y - 0.12), (x + dx, y + 0.12), width=0.9)
    c.segment((x - 0.2, y + 0.12), (x + 0.12, y - 0.12), width=0.9)


def bars_icon(c, x, y):
    c.rounded_rect(x - 0.2, y - 0.12, x - 0.04, y + 0.14, 0.02, width=0.9)
    c.rounded_rect(x + 0.04, y - 0.12, x + 0.2, y + 0.02, 0.02, width=0.9)


def grid_icon(c, x, y):
    c.rounded_rect(x - 0.18, y - 0.14, x + 0.18, y + 0.14, 0.02, width=0.9)
    c.segment((x, y - 0.14), (x, y + 0.14), width=0.8)
    c.segment((x - 0.18, y), (x + 0.18, y), width=0.8)


def test_icon(c, x, y):
    grid_icon(c, x - 0.06, y)
    c.text((x + 0.24, y), r"$\chi^2$", pos="center", size="scriptsize", color="accent")


def small_icon(c, x, y):
    grid_icon(c, x, y)
    c.point((x - 0.09, y - 0.07), r=1.2, color="accent")


STOPS = [
    (1.0, tally_icon, "1", ["A count is not", "a measurement"]),
    (3.0, bars_icon, "2", ["Against an", "expected share"]),
    (5.0, grid_icon, "3", ["The contingency", "table"]),
    (7.0, test_icon, "4", ["The chi-square", "test of a table"]),
    (9.0, small_icon, "5", ["When the", "counts are small"]),
]


@figure("f4-12-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, a count is not a"
            " measurement, a stack of tally marks. Two, against an expected share, two bars of unequal height with a"
            " gap between them. Three, the contingency table, a two by two grid. Four, the chi-square test of a table,"
            " a grid with a summed gap symbol beside it. Five, when the counts are small, a grid with a tiny count"
            " flagged. The first stop gives the summary, the middle stops build the test, and the last warns against"
            " small counts.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
