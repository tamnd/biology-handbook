"""G1, Chapter 3, fig:chapter-map. The path of the chapter: seven stops, from the two rules of chance to a reflection
on what a test of fit can honestly claim. The last stop stands apart. Not to scale.
"""

import math

from _g1_03 import CODE, bar, seed, w  # noqa: F401
from bhb.figlib import figure, tint


def two_rules(c, x, y):
    c.segment((x - 0.3, y - 0.25), (x, y + 0.05), color="ink", width=1.0)
    c.segment((x + 0.3, y - 0.25), (x, y + 0.05), color="ink", width=1.0)
    c.text((x - 0.28, y + 0.2), "x", pos="center", size="footnotesize", color="mutedtext")
    c.text((x + 0.28, y + 0.2), "+", pos="center", size="footnotesize", color="mutedtext")


def expected(c, x, y):
    c.text((x, y + 0.08), "3:1", pos="center", size="footnotesize")
    c.arrow((x - 0.3, y - 0.28), (x + 0.3, y - 0.28), color="muted", width=0.8)
    c.text((x, y - 0.42), "count", pos="below", size="footnotesize", color="mutedtext")


def family(c, x, y):
    for i, dx in enumerate((-0.48, -0.16, 0.16, 0.48)):
        seed(c, x + dx, y, r=0.14, filled=(i == 1))


def balance(c, x, y):
    c.segment((x - 0.35, y + 0.05), (x + 0.35, y + 0.05), color="ink", width=1.0)
    c.segment((x, y + 0.05), (x, y - 0.25), color="ink", width=1.0)
    c.polygon([(x - 0.18, y - 0.25), (x + 0.18, y - 0.25), (x, y - 0.02)], fill=tint("ink", 0.2), color="ink",
              width=0.8)
    c.circle((x - 0.35, y - 0.12), 0.1, color="ink", width=0.8)
    c.circle((x + 0.35, y + 0.18), 0.1, color="ink", width=0.8)


def curve_cut(c, x, y):
    pts = [(x - 0.35 + 0.7 * t / 20, y - 0.25 + 0.5 * (1 - t / 20) ** 2) for t in range(21)]
    c.spline(pts, color="ink", width=1.0)
    c.segment((x + 0.12, y - 0.3), (x + 0.12, y + 0.2), color="accent", width=1.0, dash="dashed")


def left_tail(c, x, y):
    pts = [(x - 0.35 + 0.7 * t / 20, y - 0.28 + 0.5 * math.exp(-((t / 20 - 0.5) * 3) ** 2))
           for t in range(21)]
    c.spline(pts, color="ink", width=1.0)
    c.segment((x - 0.3, y - 0.3), (x - 0.3, y + 0.05), color="accent", width=1.0, dash="dashed")


def question(c, x, y):
    c.text((x, y), "?", pos="center", size="normalsize")


STOPS = [
    (1.0, two_rules, ["Two rules", "of chance"]),
    (3.0, expected, ["Expected", "numbers"]),
    (5.0, family, ["Counting", "a family"]),
    (7.0, balance, ["When a", "count fits", "a ratio"]),
    (9.0, curve_cut, ["Degrees of", "freedom"]),
    (11.0, left_tail, ["Fisher's", "claim"]),
    (13.0, question, ["What a", "test", "can claim"]),
]


@figure("g1-03-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with seven stops, left to right, each with a small icon. Two rules of chance: two branches joined,"
            " one multiplied and one added. Expected numbers: a ratio three to one turning into a count. Counting a"
            " family: a row of four seeds, some filled. When does a count fit: a balance weighing a count against a"
            " ratio. Degrees of freedom and a critical value: a curve with a line cutting its tail. Fisher's claim: a"
            " fit so close it looks suspicious. The last stop stands apart and asks what the test shows.")
def chapter_map(c):
    c.path([(0.4, 0), (13.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 1.15)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.46 * k), line, pos="below", size="footnotesize")
    c.brace((13.9, -1.75), (12.1, -1.75), "stands apart", math=False)
