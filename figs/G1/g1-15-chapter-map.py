"""G1, Chapter 15, fig:chapter-map. The path of the chapter: six stops, from the smooth curve that needs explaining,
through the wheat cross and the counting rule, to the conditions of life, the norm of reaction, and threshold traits.
Not to scale.
"""

import math

from _g1_15 import CODE, gauss, shade, wheat_ear, w  # noqa: F401
from bhb.figlib import figure


def mini_bell(c, cx, base, half=0.46, peak=0.6, color="ink", shade_from=None):
    pts = [(cx - half + 2 * half * i / 40, base + peak * math.exp(-0.5 * ((i / 40 - 0.5) * 5) ** 2))
           for i in range(41)]
    c.spline(pts, color=color, width=1.1)
    c.segment((cx - half - 0.05, base), (cx + half + 0.05, base), color="muted", width=0.8)


def smooth_range(c, x, y):
    mini_bell(c, x, y - 0.3)


def wheat_pair(c, x, y):
    wheat_ear(c, x - 0.34, y - 0.5, 1.0, s=0.5)
    wheat_ear(c, x, y - 0.5, 0.5, s=0.5)
    wheat_ear(c, x + 0.34, y - 0.5, 0.0, s=0.5)


def three_charts(c, x, y):
    for dx, hs in ((-0.4, [0.2, 0.36, 0.2]), (0.0, [0.14, 0.26, 0.34, 0.26, 0.14]),
                   (0.42, [0.1, 0.18, 0.26, 0.3, 0.26, 0.18, 0.1])):
        n = len(hs)
        for k, h in enumerate(hs):
            bx = x + dx - 0.03 * (n - 1) + 0.06 * k
            c.segment((bx, y - 0.35), (bx, y - 0.35 + h), color="ink", width=1.3)


def blur_to_curve(c, x, y):
    for k, h in enumerate([0.14, 0.26, 0.34, 0.26, 0.14]):
        bx = x - 0.34 + 0.09 * k
        c.segment((bx, y - 0.35), (bx, y - 0.35 + h), color="muted", width=1.2)
    c.arrow((x - 0.02, y - 0.1), (x + 0.18, y - 0.1), color="muted", width=0.8)
    mini_bell(c, x + 0.42, y - 0.35, half=0.3, peak=0.45)


def crossing_lines(c, x, y):
    c.segment((x - 0.4, y + 0.18), (x + 0.4, y - 0.3), color="ink", width=1.1)
    c.segment((x - 0.4, y - 0.3), (x + 0.4, y + 0.1), color="accent", width=1.1)


def threshold_icon(c, x, y):
    mini_bell(c, x - 0.05, y - 0.3, half=0.46, peak=0.55)
    c.segment((x + 0.24, y - 0.33), (x + 0.24, y + 0.4), color="accent", width=1.0, dash="dashed")


STOPS = [
    (1.0, smooth_range, ["A smooth", "range"]),
    (3.0, wheat_pair, ["Nilsson-Ehle's", "wheat"]),
    (5.0, three_charts, ["Counting the", "classes"]),
    (7.0, blur_to_curve, ["Adding the", "environment"]),
    (9.0, crossing_lines, ["The norm of", "reaction"]),
    (11.0, threshold_icon, ["Threshold", "traits"]),
]


@figure("g1-15-chapter-map", size=(w(0.9), 2.6), aspect="auto",
        alt="A path with six stops, left to right, each with a small icon. A smooth range: a bell-shaped hill of a"
            " measured trait. Nilsson-Ehle's wheat: a dark ear and a white ear giving a graded row. Counting the"
            " classes: a bar chart of three, five and seven bars. Adding the environment: sharp bars blurring into a"
            " smooth curve. The norm of reaction: three lines of height against altitude that cross. Threshold traits:"
            " a bell curve cut by a vertical line, with the part past the line shaded.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 1.25)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
