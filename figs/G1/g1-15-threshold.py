"""G1, Chapter 15, fig:threshold. A threshold trait: a smooth bell curve of liability across the population, with the
trait showing only in the shaded tail past a threshold. The relatives of an affected individual have a curve shifted
to the right, so more of their tail lies past the threshold.
"""

import math

from _g1_15 import CODE, gauss, w  # noqa: F401
from bhb.figlib import figure, tint

BASE = 0.9
THRESH = 7.4
X0, X1 = 1.2, 10.4
PEAK = 3.6


def curve(mean, sd):
    return [(x, BASE + y) for x, y in gauss(X0, X1, mean, sd, PEAK, n=100)]


@figure("g1-15-threshold", size=(w(0.95), 3.2), aspect="auto",
        alt="A chart with two bell-shaped curves and a vertical dashed line labelled threshold near the right. The"
            " solid curve, labelled the whole population, has only a small part of its right-hand tail past the"
            " threshold, and that part is shaded and labelled show the trait; the large unshaded part to the left is"
            " labelled do not show. A second, paler curve, labelled relatives of an affected individual, has the same"
            " shape but is shifted to the right, so a much larger part of its tail lies past the threshold. The side"
            " axis is the number of individuals and the bottom axis is the liability, from low to high. A note reads a"
            " higher mean liability puts more of the tail past the threshold.")
def threshold(c):
    pop = curve(4.3, 1.25)
    rel = curve(6.0, 1.25)

    # shade the tail of the population curve past the threshold
    tail = [(x, y) for x, y in pop if x >= THRESH]
    if tail:
        poly = [(THRESH, BASE)] + tail + [(tail[-1][0], BASE)]
        c.polygon(poly, fill=tint("accent", 0.45), color=tint("accent", 0.45), width=0.5)

    c.spline(rel, color="muted", width=1.2)
    c.spline(pop, color="ink", width=1.4)

    # axes
    c.segment((X0, BASE), (X1, BASE), color="ink", width=1.0)
    c.segment((X0, BASE), (X0, BASE + PEAK + 0.9), color="ink", width=1.0)
    c.text((X0 + 0.1, BASE + PEAK + 1.1), "number of individuals", pos="right", size="footnotesize", color="mutedtext")
    c.text((X0, BASE - 0.15), "low", pos="below", size="footnotesize", color="mutedtext")
    c.text((X1, BASE - 0.15), "high", pos="below", size="footnotesize", color="mutedtext")
    c.text(((X0 + X1) / 2, BASE - 0.6), "liability", pos="below", size="footnotesize", color="mutedtext")

    # threshold line
    c.segment((THRESH, BASE), (THRESH, BASE + PEAK + 0.5), color="accent", width=1.0, dash="dashed")
    c.text((THRESH, BASE + PEAK + 0.7), "threshold", pos="above", size="footnotesize", color="accent")

    # labels
    c.text((4.3, BASE + PEAK + 0.25), "the whole population", pos="above", size="footnotesize")
    c.text((8.95, BASE + 2.6), "relatives of an", pos="center", size="footnotesize", color="mutedtext")
    c.text((8.95, BASE + 2.2), "affected individual", pos="center", size="footnotesize", color="mutedtext")
    c.text((5.15, BASE + 0.4), "do not show", pos="center", size="footnotesize", color="mutedtext")
    c.text((8.75, BASE + 1.0), "show the trait", pos="right", size="footnotesize", color="accent")
    c.segment((8.7, BASE + 0.9), (7.65, BASE + 0.05), color="accent", width=0.6)
    c.text(((X0 + X1) / 2, BASE - 1.1), "a higher mean liability puts more of the tail past the threshold",
           pos="below", size="footnotesize", color="mutedtext")
