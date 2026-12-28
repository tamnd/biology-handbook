"""F1, Chapter 2, fig:chapter-map. The path of the chapter: news, unit, powers of ten, real digits, a range, and
measure and report.
"""

from _f1_02 import w
from _f1_map import path_map
from bhb.figlib import figure, tint


def newspaper(c, x, y):
    c.rounded_rect(-0.52, -0.68, 0.52, 0.68, 0.05, width=1.0)
    c.text((0.0, 0.3), "37", size="footnotesize")
    for dy in (-0.08, -0.27, -0.46):
        c.segment((-0.36, dy), (0.36, dy), color="muted", width=0.6)


def tagged_ruler(c, x, y):
    c.rounded_rect(-0.78, -0.05, 0.78, 0.4, 0.04, width=1.0)
    for i in range(1, 8):
        c.segment((-0.78 + 0.195 * i, 0.4), (-0.78 + 0.195 * i, 0.4 - (0.28 if i == 4 else 0.17)), width=0.6)
    c.segment((0.4, -0.05), (0.4, -0.25), color="accent", width=0.7)
    c.rounded_rect(0.1, -0.6, 0.7, -0.25, 0.06, color="accent", width=0.9)


def ladder(c, x, y):
    for dx in (-0.3, 0.3):
        c.segment((dx, -0.72), (dx, 0.72), width=1.0)
    for dy in (-0.45, -0.15, 0.15, 0.45):
        c.segment((-0.3, dy), (0.3, dy), color="muted", width=0.8)


def faded_digit(c, x, y):
    c.text((0.22, 0.0), "37", pos="left", size="footnotesize", gap=0)
    c.text((0.12, 0.0), "2", pos="right", size="footnotesize", gap=0, color=tint("ink", 0.65))


def bracket(c, x, y):
    for s in (-1, 1):
        c.polyline([(0.42 * s, 0.36), (0.6 * s, 0.36), (0.6 * s, -0.36), (0.42 * s, -0.36)], width=1.0)
    c.segment((-0.6, 0.0), (0.6, 0.0), color="muted", width=0.8)
    c.point((0.0, 0.0), color="accent", r=2.2)


def stack(c, x, y):
    c.rounded_rect(-0.62, 0.34, 0.62, 0.6, 0.03, width=0.9)                      # the ruler on top
    for i in range(1, 6):
        c.segment((-0.62 + 0.207 * i, 0.34), (-0.62 + 0.207 * i, 0.46), width=0.5)
    for k in range(6):
        c.segment((-0.55, 0.2 - 0.14 * k), (0.55, 0.2 - 0.14 * k), width=0.8)     # the sheets


STOPS = [
    (newspaper, ["The number", "in the news"]),
    (tagged_ruler, ["A number", "needs a unit"]),
    (ladder, ["The powers", "of ten"]),
    (faded_digit, ["How many", "digits are real"]),
    (bracket, ["A range,", "not a point"]),
    (stack, ["Measure", "and report"]),
]


@figure("f1-02-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a small icon. The"
            " number in the news: a newspaper with a big figure. A number needs a unit: a ruler with a tag. The"
            " powers of ten: a ladder of tens. How many digits are real: a number with its last digit faded. A"
            " range, not a point: a bracket on a line. Measure and report: a stack of paper under a ruler.")
def chapter_map(c):
    path_map(c, STOPS, fit=1.0)
