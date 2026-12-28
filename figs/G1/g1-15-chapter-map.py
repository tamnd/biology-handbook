"""G1, Chapter 15, fig:chapter-map. The path of the chapter: six stops, from the smooth curve that needs explaining,
through the wheat cross and the counting rule, to the conditions of life, the norm of reaction, and threshold traits.
Not to scale.
"""

import math

from _g1_15 import CODE, gauss, shade, wheat_ear, w  # noqa: F401
from bhb.figlib import figure, tint


def mini_bell(c, cx, base, half=0.62, peak=0.95, color="ink", shade_from=None):
    pts = [(cx - half + 2 * half * i / 40, base + peak * math.exp(-0.5 * ((i / 40 - 0.5) * 5) ** 2))
           for i in range(41)]
    c.spline(pts, color=color, width=1.1)
    c.segment((cx - half - 0.05, base), (cx + half + 0.05, base), color="muted", width=0.8)


def smooth_range(c, x, y):
    mini_bell(c, x, y - 0.45)


def wheat_pair(c, x, y):
    wheat_ear(c, x - 0.42, y - 0.5, 1.0, s=0.72)
    wheat_ear(c, x, y - 0.5, 0.5, s=0.72)
    wheat_ear(c, x + 0.42, y - 0.5, 0.0, s=0.72)


def three_charts(c, x, y):
    for dx, hs in ((-0.62, [0.35, 0.7, 0.35]), (-0.15, [0.12, 0.47, 0.7, 0.47, 0.12]),
                   (0.5, [0.05, 0.21, 0.53, 0.7, 0.53, 0.21, 0.05])):
        n = len(hs)
        for k, h in enumerate(hs):
            bx = x + dx - 0.04 * (n - 1) + 0.08 * k
            c.segment((bx, y - 0.35), (bx, y - 0.35 + h), color="ink", width=1.3)


def blur_to_curve(c, x, y):
    for k, h in enumerate([0.12, 0.47, 0.7, 0.47, 0.12]):
        bx = x - 0.75 + 0.09 * k
        c.segment((bx, y - 0.35), (bx, y - 0.35 + h), color="muted", width=1.2)
    c.arrow((x - 0.28, y - 0.05), (x + 0.0, y - 0.05), color="muted", width=0.8)
    mini_bell(c, x + 0.42, y - 0.35, half=0.42, peak=0.7)


def crossing_lines(c, x, y):
    """Three lines of height against altitude that cross."""
    c.path([(x - 0.6, y + 0.45), (x, y - 0.02), (x + 0.6, y - 0.4)], color="accent", width=1.1)
    c.path([(x - 0.6, y + 0.12), (x, y - 0.27), (x + 0.6, y - 0.17)], color="muted", width=1.1)
    c.path([(x - 0.6, y - 0.32), (x, y - 0.15), (x + 0.6, y + 0.15)], color="ink", width=1.1)


def threshold_icon(c, x, y):
    cx, base = x - 0.05, y - 0.4
    tail = [(cx + 0.3 + 0.32 * i / 12, base + 0.85 * math.exp(-0.5 * ((0.3 + 0.32 * i / 12) / 1.24 * 5) ** 2))
            for i in range(13)]
    c.polygon([(cx + 0.3, base)] + tail + [(cx + 0.62, base)], fill=tint("accent", 0.45), color="none", width=0)
    mini_bell(c, x - 0.05, y - 0.4, half=0.62, peak=0.85)
    c.segment((x + 0.25, y - 0.4), (x + 0.25, y + 0.6), color="accent", width=1.0, dash="dashed")


STOPS = [
    (1.0, smooth_range, ["A smooth", "range"]),
    (3.0, wheat_pair, ["Nilsson-Ehle's", "wheat"]),
    (5.0, three_charts, ["Counting the", "classes"]),
    (7.0, blur_to_curve, ["Adding the", "environment"]),
    (9.0, crossing_lines, ["The norm of", "reaction"]),
    (11.0, threshold_icon, ["Threshold", "traits"]),
]


@figure("g1-15-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon. A smooth range: a bell-shaped hill of a"
            " measured trait. Nilsson-Ehle's wheat: a dark ear and a white ear giving a graded row. Counting the"
            " classes: a bar chart of three, five and seven bars. Adding the environment: sharp bars blurring into a"
            " smooth curve. The norm of reaction: three lines of height against altitude that cross. Threshold traits:"
            " a bell curve cut by a vertical line, with the part past the line shaded.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.85)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.42 * k), line, pos="below", size="footnotesize")
