"""F4, Chapter 6, fig:chapter-map. The path of the chapter: plot before you test, show every point, find the middle
and the spread, read the box plot, and see why a bar can hide the shape.
"""

from _f4_04 import path_map
from _f4_06 import w
from bhb.figlib import figure


def eye_icon(c, x, y):
    c.arc((x, y - 0.32), 0.52, 38, 142, width=1.0)                              # the upper lid
    c.arc((x, y + 0.32), 0.52, 218, 322, width=1.0)                             # the lower lid
    c.circle((x, y), 0.14, width=1.0)
    c.point((x, y), r=1.6)


def points_icon(c, x, y):
    for dx, dy in [(-0.3, -0.22), (-0.16, 0.08), (0.0, -0.06), (0.1, 0.26), (0.24, 0.04), (0.32, 0.3), (-0.02, -0.32)]:
        c.point((x + dx, y + dy), r=1.4)


def spread_icon(c, x, y):
    c.segment((x - 0.4, y), (x + 0.4, y), width=1.0)
    for dx in (-0.4, 0.4):
        c.segment((x + dx, y - 0.08), (x + dx, y + 0.08), width=1.0)            # the two ends
    c.segment((x, y - 0.22), (x, y + 0.22), width=1.6)                          # the middle


def box_icon(c, x, y):
    c.polygon([(x - 0.24, y - 0.2), (x + 0.24, y - 0.2), (x + 0.24, y + 0.2), (x - 0.24, y + 0.2)], width=1.0)
    c.segment((x - 0.04, y - 0.2), (x - 0.04, y + 0.2), width=1.6)
    for side in (-1, 1):
        c.segment((x + side * 0.24, y), (x + side * 0.46, y), width=0.9)
        c.segment((x + side * 0.46, y - 0.08), (x + side * 0.46, y + 0.08), width=0.9)


def bar_icon(c, x, y):
    c.polygon([(x - 0.17, y - 0.4), (x + 0.17, y - 0.4), (x + 0.17, y + 0.14), (x - 0.17, y + 0.14)], width=1.0)
    c.segment((x, y - 0.06), (x, y + 0.36), color="accent", width=1.2)
    for dy in (-0.06, 0.36):
        c.segment((x - 0.09, y + dy), (x + 0.09, y + dy), color="accent", width=1.2)


STOPS = [
    (1.0, eye_icon, "1", ["Plot before", "you test"]),
    (3.0, points_icon, "2", ["Show every", "point"]),
    (5.0, spread_icon, "3", ["The middle", "and the spread"]),
    (7.0, box_icon, "4", ["Read the", "box plot"]),
    (9.0, bar_icon, "5", ["When a bar", "hides the shape"]),
]


@figure("f4-06-chapter-map", size=(w(0.9), 1.6), aspect="equal",
        alt="A path with five stops, left to right, each with a number and a small icon. One, plot before you test,"
            " an eye. Two, show every point, a scatter of dots. Three, the middle and the spread, a bar with a tick"
            " through its centre. Four, read the box plot, a small box with a line inside and whiskers. Five, when a"
            " bar hides the shape, a bar with an error bar on top. The first stops build the habit of looking, the"
            " middle ones give the numbers behind a plot, and the last warns against the bar.")
def chapter_map(c):
    path_map(c, STOPS)
