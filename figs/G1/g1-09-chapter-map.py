"""G1, Chapter 9, fig:chapter-map. The path of the chapter: five stops, from the trouble with a two-point map to the

map functions of Haldane and Kosambi. Not to scale.
"""

import math

from _g1_09 import CODE, MUT, WILD, w  # noqa: F401
from bhb.figlib import figure


def two_points(c, x, y):
    c.segment((x - 0.35, y), (x + 0.35, y), color="ink", width=1.6)
    c.circle((x - 0.2, y), 0.11, color="ink", width=1.0, fill=MUT)
    c.circle((x + 0.2, y), 0.11, color="ink", width=1.0, fill=MUT)
    c.text((x, y + 0.16), "?", pos="above", size="footnotesize", color="accent", math=False)


def eight_bars(c, x, y):
    hs = [0.4, 0.38, 0.18, 0.17, 0.1, 0.09, 0.04, 0.04]
    for k, h in enumerate(hs):
        bx = x - 0.5 + 0.14 * k
        c.polygon([(bx - 0.05, y - 0.4), (bx + 0.05, y - 0.4), (bx + 0.05, y - 0.4 + 2 * h),
                   (bx - 0.05, y - 0.4 + 2 * h)], fill="accent", color="ink", width=0.5)


def two_intervals(c, x, y):
    c.segment((x - 0.5, y), (x + 0.5, y), color="ink", width=1.4)
    for dx in (-0.5, 0.0, 0.5):
        c.circle((x + dx, y), 0.11, color="ink", width=1.0, fill=WILD)


def ratio_icon(c, x, y):
    c.text((x, y), "c = 0.6", pos="center", size="footnotesize", math=True)


def curve_icon(c, x, y):
    pts = [(x - 0.5 + 0.1 * k, y - 0.4 + 0.8 * math.tanh(2.0 * (0.1 * k))) for k in range(11)]
    c.spline(pts, color="accent", width=1.3)


STOPS = [
    (1.0, two_points, ["The trouble", "with two points"]),
    (3.5, eight_bars, ["Eight classes,", "one order"]),
    (6.0, two_intervals, ["The two map", "distances"]),
    (8.5, ratio_icon, ["Interference and", "coincidence"]),
    (11.0, curve_icon, ["Map functions"]),
]


@figure("g1-09-chapter-map", size=(w(0.9), 2.5), aspect="equal",
        alt="A path with five stops, left to right, each with a small icon. The trouble with two points: a short"
            " chromosome with two genes and a question mark, for the crossovers a two-point map cannot see. Eight"
            " classes, one order: a small bar chart of eight bars that fall from tall to tiny. The two map distances:"
            " a line with three genes marked on it. Interference and coincidence: the label c equals 0.6. Map"
            " functions: a curve that rises and then flattens.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.75)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.42 * k), line, pos="below", size="footnotesize")
