"""F1, Chapter 4, fig:chapter-map. The path of the chapter: gather a handful of numbers, meet the twenty, use a
benchmark, give each its condition, place the set across the scales, and clear up the wrong ideas.
"""

from _f1_04 import w
from _f1_map import path_map, warning
from bhb.figlib import figure


def card(c, x, y, s=0.2):
    c.rounded_rect(x - s * 1.3, y - s, x + s * 1.3, y + s, 0.04, width=1.0)
    for k in range(2):
        c.segment((x - s * 0.9, y - s * 0.3 + k * s * 0.6), (x + s * 0.9, y - s * 0.3 + k * s * 0.6), width=0.6)


def list_icon(c, x, y, s=0.17):
    for k in range(3):
        yy = y + s * 0.9 - k * s * 0.9
        c.point((x - s * 1.5, yy), r=1.0)
        c.segment((x - s * 1.0, yy), (x + s * 1.4, yy), width=0.8)


def check_cross(c, x, y):
    c.polyline([(-0.32, 0.0), (-0.24, -0.09), (-0.08, 0.13)], width=1.2)
    for s in (-1, 1):
        c.segment((0.1, -0.1 * s), (0.3, 0.1 * s), width=1.2)


def thermo(c, x, y):
    c.circle((0.0, -0.2), 0.09, color="accent", width=1.0, fill="white")
    c.rounded_rect(-0.05, -0.13, 0.05, 0.3, 0.05, width=1.0, fill="white")
    c.segment((0.0, -0.16), (0.0, 0.08), color="accent", width=1.6)
    c.circle((0.0, -0.2), 0.05, color="accent", width=1.6)
    for dy in (0.02, 0.1, 0.18):
        c.segment((0.09, dy), (0.15, dy), width=0.6)


def bands(c, x, y):
    c.rounded_rect(-0.22, -0.28, 0.22, 0.28, 0.02, width=1.0)
    for dy in (-0.14, 0.0, 0.14):
        c.segment((-0.22, dy), (0.22, dy), width=0.8)


STOPS = [
    (card, ["A handful", "of numbers"]),
    (list_icon, ["The twenty", "to know"]),
    (check_cross, ["How to use", "a benchmark"]),
    (thermo, ["Every number,", "a condition"]),
    (bands, ["Across", "scales"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-04-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, a handful of numbers, a small card. Two, the twenty to know, a list. Three, how to use"
            " a benchmark, a tick and a cross for checking. Four, every number has a condition, a thermometer."
            " Five, across scales, a ladder of four bands. Six, wrong ideas to watch for, a warning triangle."
            " The first two gather the set; the middle two use it and condition it; the last two place it and"
            " clear up mistakes.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.42)
