"""F4, Chapter 6, fig:chapter-map. The path of the chapter: plot before you test, show every point, find the middle
and the spread, read the box plot, and see why a bar can hide the shape.
"""

from _f4_06 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def eye_icon(c, x, y):
    c.spline([(x - 0.22, y), (x, y + 0.14), (x + 0.22, y), (x, y - 0.14), (x - 0.22, y)], width=0.9, closed=True)
    c.circle((x, y), 0.06, width=0.9)


def points_icon(c, x, y):
    for dx, dy in [(-0.14, -0.1), (-0.05, 0.08), (0.04, -0.06), (0.14, 0.1), (0.1, -0.12)]:
        c.point((x + dx, y + dy), r=1.1)


def spread_icon(c, x, y):
    c.segment((x - 0.2, y), (x + 0.2, y), width=0.9)
    c.segment((x, y - 0.12), (x, y + 0.12), width=1.2)


def box_icon(c, x, y):
    c.rounded_rect(x - 0.16, y - 0.12, x + 0.16, y + 0.12, 0.03, width=0.9)
    c.segment((x - 0.02, y - 0.12), (x - 0.02, y + 0.12), width=1.2)
    c.segment((x - 0.16, y), (x - 0.3, y), width=0.8)
    c.segment((x + 0.16, y), (x + 0.3, y), width=0.8)


def bar_icon(c, x, y):
    c.rounded_rect(x - 0.12, y - 0.16, x + 0.12, y + 0.12, 0.03, width=0.9)
    c.segment((x, y + 0.12), (x, y + 0.26), color="accent", width=1.0)
    c.segment((x - 0.2, y + 0.2), (x + 0.2, y + 0.2), color="accent", width=1.0)


STOPS = [
    (1.0, eye_icon, "1", ["Plot before", "you test"]),
    (3.0, points_icon, "2", ["Show every", "point"]),
    (5.0, spread_icon, "3", ["The middle", "and the spread"]),
    (7.0, box_icon, "4", ["Read the", "box plot"]),
    (9.0, bar_icon, "5", ["When a bar", "hides the shape"]),
]


@figure("f4-06-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, plot before you test,"
            " an eye. Two, show every point, a scatter of dots. Three, the middle and the spread, a bar with a tick"
            " through its centre. Four, read the box plot, a small box with a line inside and whiskers. Five, when a"
            " bar hides the shape, a bar with an error bar on top. The first stops build the habit of looking, the"
            " middle ones give the numbers behind a plot, and the last warns against the bar.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
