"""F5, Chapter 14, fig:f5-14-likelihood (04-the-likelihood-of-what-you-saw.md). The formula of Poisson read in two
directions: the squares for each count, with the counts of Student (1907), and the likelihood of one square."""

import math

from _f5_14 import CODE, axes, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

SIZE = (w(1), 2.45)
STUDENT = (0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2, 2)      # squares with 0 to 12 cells, of 400
MEAN = 4.68


def chance(x, mu):
    return math.exp(-mu) * mu ** x / math.factorial(x)


@figure("f5-14-likelihood", size=SIZE,
        alt="Panel a: bars for the squares that the model expects for each count from 0 to 12, with dots for the counts"
            " of Student near their tops. Panel b: a smooth hump with its highest point 0.175 at an average of 5.")
def likelihood(c):
    assert sum(STUDENT) == 400 and sum(k * n for k, n in enumerate(STUDENT)) == 1872
    sheet(c, *SIZE)
    words(c, 0.0, 2.2, "(a)", pos="right")
    words(c, 2.72, 2.2, "(b)", pos="right")
    f = axes(c, (-0.7, 12.7), (0, 95), (0.45, 0.48, 2.4, 1.8), [(q, str(q)) for q in (0, 4, 8, 12)],
             [(q, str(q)) for q in (0, 40, 80)], "cells in a square", "squares", drop=0.33)
    for x, n in enumerate(STUDENT):
        y = 400 * chance(x, MEAN)
        c.polygon([f(x - 0.36, 0), f(x + 0.36, 0), f(x + 0.36, y), f(x - 0.36, y)], fill=tint("accent", 0.65),
                  color="accent", width=0.5, layer=FILL)
        c.point(f(x, n), r=1.8)
    g = axes(c, (0, 14), (0, 0.2), (3.25, 0.48, 5.0, 1.8), [(q, str(q)) for q in (0, 5, 10)],
             [(q, str(q)) for q in (0, 0.1, 0.2)], "average of the liquid", "chance of 5 cells", drop=0.33)
    c.path([g(5, 0), g(5, chance(5, 5))], color="muted", width=0.8, dash="dotted")
    c.path([g(14 * i / 140, chance(5, 14 * i / 140)) for i in range(141)], color="accent", width=1.3)
    c.point(g(5, chance(5, 5)), r=2.0)
