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


@figure("g1-15-summary", size=(w(0.95), 3.0), aspect="equal",
        alt="Two panels. The left panel, headed a smooth curve means blending and marked with a cross, shows one"
            " smooth bell-shaped hill with a question mark over it. The right panel, headed discrete genes, summed and"
            " smeared, and marked with a tick, shows three steps: several short bars for additive alleles, an arrow to"
            " five taller bars for the classes, and an arrow to a smooth curve for the measured trait. A line below"
            " reads: many discrete genes, plus the conditions, make a smooth curve.")
def summary(c):
    c.segment((3.7, 0.7), (3.7, 5.2), color="light", width=0.8)

    # left panel: the wrong idea
    cross_mark(c, 0.2, 4.8)
    c.text((0.65, 4.95), "a smooth curve", pos="right", size="footnotesize")
    c.text((0.65, 4.55), "means blending", pos="right", size="footnotesize")
    bell(c, 1.7, 1.7, 1.4, 1.9)
    c.segment((0.2, 1.7), (3.2, 1.7), color="muted", width=0.9)
    c.text((1.7, 2.6), "?", pos="center", size="large", math=False)

    # right panel: the real idea
    tick_mark(c, 4.3, 4.8)
    c.text((4.75, 4.95), "discrete genes,", pos="right", size="footnotesize")
    c.text((4.75, 4.55), "summed and smeared", pos="right", size="footnotesize")

    for k, h in zip(range(4), [0.4, 0.5, 0.4, 0.45]):
        bar(c, 4.35 + 0.33 * k, 1.7, 1.7 + h, 0.24, fill=FILL, edge="ink")
    c.text((4.85, 1.55), "additive", pos="below", size="footnotesize", color="mutedtext")
    c.text((4.85, 1.17), "alleles", pos="below", size="footnotesize", color="mutedtext")

    c.arrow((5.75, 2.1), (6.2, 2.1), color="muted", width=0.9)

    for k, v in zip(range(5), [1, 4, 6, 4, 1]):
        bar(c, 6.64 + 0.33 * k, 1.7, 1.7 + 0.31 * v, 0.24, fill=FILL, edge="ink")
    c.text((7.3, 1.55), "the", pos="below", size="footnotesize", color="mutedtext")
    c.text((7.3, 1.17), "classes", pos="below", size="footnotesize", color="mutedtext")

    c.arrow((8.4, 2.1), (8.85, 2.1), color="muted", width=0.9)
    bell(c, 9.9, 1.7, 0.95, 1.9)
    c.text((9.9, 1.55), "measured", pos="below", size="footnotesize", color="mutedtext")
    c.text((9.9, 1.17), "trait", pos="below", size="footnotesize", color="mutedtext")

    c.text((5.4, 0.35), "many discrete genes, plus the conditions, make a smooth curve", pos="below",
           size="footnotesize", color="mutedtext")
