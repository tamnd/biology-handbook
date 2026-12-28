"""G1, Chapter 3, fig:binomial. The binomial distribution for eight offspring of a three to one cross, p = 1/4. The
mean is two, but a real family of eight is often far from two.
"""

import math

from _g1_03 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint


def binom(n, k, p):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


N, P = 8, 0.25
SCALE = 7.5          # y units per unit probability
BASE = 0.0


@figure("g1-03-binomial", size=(w(0.85), 2.9), aspect="auto",
        alt="A bar chart of the binomial distribution for eight offspring, each wrinkled with chance one"
            " quarter. The horizontal axis is the number of wrinkled offspring, from 0 to 8. The bars rise to a"
            " peak at 2, which reaches about 0.31, with 1 and 3 almost as tall at about 0.27 and 0.21, then fall"
            " away: 0 at about 0.10, 4 at about 0.09, 5 at about 0.02, and 6, 7 and 8 too small to see. A dashed"
            " line marks the mean at 2.")
def binomial(c):
    dx = 1.1
    for k in range(N + 1):
        x = 0.8 + k * dx
        h = binom(N, k, P) * SCALE
        bar(c, x, BASE, BASE + h, 0.7, fill=tint("accent", 0.5), edge="ink")
        c.text((x, BASE - 0.05), str(k), pos="below", size="footnotesize")
        if binom(N, k, P) >= 0.02:
            c.text((x, BASE + h), f"{binom(N, k, P):.2f}", pos="above", size="footnotesize", color="mutedtext")
    # baseline
    c.segment((0.2, BASE), (0.8 + N * dx + 0.4, BASE), color="ink", width=1.0)
    c.text((0.8 + N * dx / 2, BASE - 0.55), "number of wrinkled offspring", pos="below", size="footnotesize",
           color="mutedtext")
    # mean line at k = 2
    xmean = 0.8 + 2 * dx
    htop = BASE + binom(N, 2, P) * SCALE       # the line breaks where the number of the bar stands
    c.segment((xmean, BASE), (xmean, htop), color="ink", width=0.9, dash="dashed")
    c.segment((xmean, htop + 0.4), (xmean, htop + 0.8), color="ink", width=0.9, dash="dashed")
    c.text((xmean, htop + 0.8), "mean 2", pos="above", size="footnotesize", color="mutedtext")
