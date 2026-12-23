"""G1, Chapter 15, fig:summary. The chapter's turn in two panels: the wrong idea that a smooth curve means blending,
against the real idea that a smooth curve is many discrete genes summed into classes and then smeared by the
conditions of life.
"""

import math

from _g1_15 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint

FILL = tint("ink", 0.35)


def cross_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


def bell(c, cx, base, half, peak, color="ink"):
    pts = [(cx - half + 2 * half * i / 50, base + peak * math.exp(-0.5 * ((i / 50 - 0.5) * 5) ** 2))
           for i in range(51)]
    c.spline(pts, color=color, width=1.3)


@figure("g1-15-summary", size=(w(0.95), 3.0), aspect="auto",
        alt="Two panels. The left panel, headed a smooth curve means blending and marked with a cross, shows one"
            " smooth bell-shaped hill with a question mark over it. The right panel, headed discrete genes, summed and"
            " smeared, and marked with a tick, shows three steps: several short bars for additive alleles, an arrow to"
            " five taller bars for the classes, and an arrow to a smooth curve for the measured trait. A line below"
            " reads: many discrete genes, plus the conditions, make a smooth curve.")
def summary(c):
    c.segment((6.0, 0.6), (6.0, 6.8), color="light", width=0.8)

    # left panel: the wrong idea
    cross_mark(c, 0.8, 6.4)
    c.text((1.3, 6.4), "a smooth curve means blending", pos="right", size="footnotesize")
    bell(c, 2.9, 2.6, 1.6, 2.4)
    c.segment((1.1, 2.6), (4.7, 2.6), color="muted", width=0.9)
    c.text((2.9, 4.6), "?", pos="center", size="large", math=False)

    # right panel: the real idea
    tick_mark(c, 6.8, 6.4)
    c.text((7.3, 6.4), "discrete genes, summed and smeared", pos="right", size="footnotesize")

    for k, h in zip(range(4), [0.4, 0.5, 0.4, 0.45]):
        bar(c, 6.9 + 0.35 * k, 2.6, 2.6 + h, 0.24, fill=FILL, edge="ink")
    c.text((7.4, 1.9), "additive alleles", pos="below", size="footnotesize", color="mutedtext")

    c.arrow((8.6, 2.9), (9.1, 2.9), color="muted", width=0.9)

    for k, v in zip(range(5), [1, 4, 6, 4, 1]):
        bar(c, 9.5 + 0.33 * k, 2.6, 2.6 + 0.28 * v, 0.24, fill=FILL, edge="ink")
    c.text((10.2, 1.9), "the classes", pos="below", size="footnotesize", color="mutedtext")

    c.arrow((11.5, 2.9), (12.0, 2.9), color="muted", width=0.9)
    bell(c, 13.0, 2.6, 0.9, 1.9)
    c.text((13.0, 1.9), "measured trait", pos="below", size="footnotesize", color="mutedtext")

    c.text((9.6, 0.4), "many discrete genes, plus the conditions, make a smooth curve", pos="center",
           size="footnotesize", color="mutedtext")
