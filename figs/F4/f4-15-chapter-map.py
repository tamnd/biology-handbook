"""F4, Chapter 15, fig:chapter-map. The path of the chapter: the power of a test, the effect size, the four linked
quantities, the power curve, and a sample-size calculation.
"""

import math

from _f4_15 import CODE, normal_pdf, w  # noqa: F401
from bhb.figlib import figure, tint

G = normal_pdf(0.0, 1.0)


def power_icon(c, x, y):
    # two overlapping bells
    left = [(x - 0.28 + 0.34 * i / 20, y - 0.16 + 0.42 * G(-1.1 + 2.2 * i / 20)) for i in range(21)]
    right = [(x - 0.06 + 0.34 * i / 20, y - 0.16 + 0.42 * G(-1.1 + 2.2 * i / 20)) for i in range(21)]
    c.curve(left, color="muted", width=0.8)
    c.curve(right, color="accent", width=0.9)


def effect_icon(c, x, y):
    c.point((x - 0.16, y + 0.06), r=1.1)
    c.point((x + 0.16, y + 0.06), r=1.1, color="accent")
    c.segment((x - 0.16, y + 0.06), (x + 0.16, y + 0.06), color="muted", width=0.8)
    c.segment((x - 0.2, y - 0.14), (x + 0.2, y - 0.14), color="mutedtext", width=0.8)


def four_icon(c, x, y):
    pts = [(x, y + 0.17), (x + 0.2, y), (x, y - 0.17), (x - 0.2, y)]
    for i in range(4):
        c.segment(pts[i], pts[(i + 1) % 4], color="muted", width=0.8)
        c.point(pts[i], r=1.0, color="accent")


def curve_icon(c, x, y):
    # a curve that climbs at once and then levels off
    pts = [(x - 0.26 + 0.52 * i / 24, y - 0.16 + 0.36 * (1 - math.exp(-i / 8.0))) for i in range(25)]
    c.curve(pts, color="accent", width=0.9)
    c.segment((x - 0.28, y - 0.16), (x + 0.28, y - 0.16), color="muted", width=0.7)


def calc_icon(c, x, y):
    c.segment((x - 0.22, y), (x + 0.22, y), width=1.2)
    c.text((x, y + 0.1), "16", pos="center", size="scriptsize", color="mutedtext")
    c.label((x, y - 0.14), r"\delta^2", pos="center", size="scriptsize", color="accent")


STOPS = [
    (1.0, power_icon, "1", ["Power of", "a test"]),
    (3.0, effect_icon, "2", ["The effect", "size"]),
    (5.0, four_icon, "3", ["The four", "quantities"]),
    (7.0, curve_icon, "4", ["The power", "curve"]),
    (9.0, calc_icon, "5", ["A sample-size", "calculation"]),
]


@figure("f4-15-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, the power of a test,"
            " two overlapping bell curves. Two, the effect size, two points a gap apart above a scale bar. Three, the"
            " four quantities, four dots joined in a ring. Four, the power curve, a rising curve that levels off. Five, a"
            " sample-size calculation, the fraction sixteen over delta squared. The first two stops set up the idea,"
            " the middle joins the quantities, and the last two read and work the numbers.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
