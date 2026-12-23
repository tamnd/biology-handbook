"""G1, Chapter 8, fig:rf-vs-distance. Recombination frequency against true map distance. For short gaps the
frequency equals the distance; for long gaps double crossovers hide recombination and the curve flattens toward the
ceiling of 50 per cent.
"""

import math

from _g1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure


XMAX = 90.0
YMAX = 50.0
XS = 0.082
YS = 0.072


def px(d):
    return 1.0 + d * XS


def py(r):
    return 0.5 + r * YS


def rf(d):
    """A mapping function that is near the identity for small d and approaches 50 per cent for large d."""
    return 50.0 * (1.0 - math.exp(-0.02 * d))


@figure("g1-08-rf-vs-distance", size=(w(0.95), 2.9), aspect="auto",
        alt="A curve on a pair of axes. The horizontal axis is the true map distance between two genes, from 0 to 90"
            " map units. The vertical axis is the recombination frequency in per cent, from 0 to 50. A dashed"
            " straight line rises from the origin at 45 degrees, labelled short gaps: frequency equals distance. A"
            " solid curve follows the dashed line closely near the origin, then bends away and flattens, approaching"
            " a horizontal dashed line at 50 per cent without touching it. The horizontal line is labelled ceiling,"
            " 50 per cent. A note near the flat part reads: double crossovers hide recombination over long gaps. A"
            " note near the origin reads: distances add here.")
def rf_vs_distance(c):
    # axes
    c.segment((px(0), py(0)), (px(XMAX) + 0.3, py(0)), color="ink", width=1.0, arrow="->")
    c.segment((px(0), py(0)), (px(0), py(YMAX) + 0.3), color="ink", width=1.0, arrow="->")
    c.text((px(XMAX) + 0.3, py(0)), "true map distance (units)", pos="below", size="footnotesize", color="mutedtext")
    c.text((px(0), py(YMAX) + 0.3), "recombination frequency (per cent)", pos="above",
           size="footnotesize", color="mutedtext")
    for d in (0, 30, 60, 90):
        c.tick((px(d), py(0)), (0, 1))
        c.text((px(d), py(0)), str(d), pos="below", size="footnotesize", color="mutedtext")
    for r in (0, 25, 50):
        c.tick((px(0), py(r)), (1, 0))
        c.text((px(0) - 0.1, py(r)), str(r), pos="left", size="footnotesize", color="mutedtext")

    # ceiling line at 50
    c.segment((px(0), py(50)), (px(XMAX) + 0.2, py(50)), color="ink", width=0.9, dash="dashed")
    c.text((px(72), py(50) + 0.05), "ceiling, 50 per cent", pos="above", size="footnotesize", color="mutedtext")

    # dashed y = x line, frequency equals distance
    c.segment((px(0), py(0)), (px(50), py(50)), color="muted", width=1.0, dash="dashed")
    c.text((px(26), py(34)), "short gaps:", pos="center", size="footnotesize", color="mutedtext")
    c.text((px(30), py(28)), "frequency equals distance", pos="center", size="footnotesize", color="mutedtext")

    # the curve
    pts = [(px(d), py(rf(d))) for d in [i * 1.5 for i in range(int(XMAX / 1.5) + 1)]]
    c.spline(pts, color="ink", width=1.3)

    c.text((px(60), py(38)), "double crossovers hide", pos="center", size="footnotesize")
    c.text((px(62), py(32)), "recombination over long gaps", pos="center", size="footnotesize")
    c.text((px(12), py(6)), "distances add here", pos="right", size="footnotesize", color="mutedtext")
