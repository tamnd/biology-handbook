"""G1, Chapter 15, fig:colour-classes. The second-generation classes for one, two and three additive genes: three,
five and seven bars whose heights are the binomial coefficients, with a smooth bell curve laid over the seven bars of
the three-gene case to show the steps closing on a continuous range.
"""

import math

from _g1_15 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint

BASE = 0.8
PEAK = 2.0
FILL = tint("ink", 0.35)
CHARTS = [
    (2.0, "one gene", [1, 2, 1]),
    (6.0, "two genes", [1, 4, 6, 4, 1]),
    (10.2, "three genes", [1, 6, 15, 20, 15, 6, 1]),
]


def draw_chart(c, cx, title, counts, curve=False):
    n = len(counts)
    step = 0.6
    top = max(counts)
    xs = [cx + (k - (n - 1) / 2) * step for k in range(n)]
    for x, v in zip(xs, counts):
        bar(c, x, BASE, BASE + PEAK * v / top, step * 0.82, fill=FILL, edge="ink")
    half = (n - 1) / 2 * step
    c.segment((cx - half - 0.3, BASE), (cx + half + 0.3, BASE), color="ink", width=1.0)
    c.text((cx, 3.3), title, pos="center", size="footnotesize")
    if curve:
        mean, sd = cx, (n - 1) / 2 * step / 2.4
        pts = [(cx - half - 0.1 + (2 * half + 0.2) * i / 60,
                BASE + PEAK * math.exp(-0.5 * (((cx - half - 0.1 + (2 * half + 0.2) * i / 60) - mean) / sd) ** 2))
               for i in range(61)]
        c.spline(pts, color="accent", width=1.4)


@figure("g1-15-colour-classes", size=(w(1), 3.1), aspect="auto",
        alt="Three bar charts in a row, each showing the second-generation classes for a different number of additive"
            " genes. The first, titled one gene, has three bars of heights one, two, one. The second, titled two genes,"
            " has five bars of heights one, four, six, four, one. The third, titled three genes, has seven bars of"
            " heights one, six, fifteen, twenty, fifteen, six, one, and a smooth bell-shaped curve is drawn over them,"
            " closely following the tops of the bars. An arrow along the row and a label read more genes, finer steps,"
            " nearer a smooth curve.")
def colour_classes(c):
    for cx, title, counts in CHARTS:
        draw_chart(c, cx, title, counts, curve=(title == "three genes"))
    c.arrow((0.6, -0.15), (12.6, -0.15), color="muted", width=1.0)
    c.text((6.4, -0.3), "more genes, finer steps, nearer a smooth curve", pos="below",
           size="footnotesize", color="mutedtext")
