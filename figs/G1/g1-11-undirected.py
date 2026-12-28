"""G1, Chapter 11, fig:undirected. The two stories of the fluctuation test as dishes of resistant colonies: if the
virus caused resistance, every dish is alike; if a chance mutation came first, the dishes are wildly uneven, with
rare jackpots. The real counts looked like the uneven row [@luria1943].
"""

import math

from _g1_11 import CODE, dish, w  # noqa: F401
from bhb.figlib import figure


def ring(n, r, phase=0.0):
    return [(r * math.cos(2 * math.pi * i / n + phase), r * math.sin(2 * math.pi * i / n + phase))
            for i in range(n)]


TOP = [ring(3, 0.14, 0.3), ring(4, 0.16, 0.1), ring(3, 0.15, 0.8), ring(4, 0.16, 0.5), ring(3, 0.14, 0.2)]

# bottom: empty, few, few, jackpot (filled cluster), medium
JACK = [(0.075 * math.sqrt(i + 0.5) * math.cos(2.4 * i), 0.075 * math.sqrt(i + 0.5) * math.sin(2.4 * i))
        for i in range(40)]
BOT = [[], ring(2, 0.12, 0.4), ring(3, 0.14, 0.9), JACK, ring(5, 0.17, 0.2)]


@figure("g1-11-undirected", size=(w(0.95), 3.0), aspect="equal",
        alt="Two rows of culture dishes, five dishes in each row, each dish showing resistant colonies as dots. The"
            " top row is labelled if the virus caused resistance: every dish has about the same small number of dots,"
            " three or four, all alike. The bottom row is labelled if mutation came first, by chance: the dishes are"
            " wildly uneven, one has no dots, two have a few, one has a huge cluster of dots marked jackpot in the"
            " accent colour, and one has a medium number. A note on the right reads the real counts looked like the"
            " bottom row, so the change came before the virus.")
def undirected(c):
    r = 0.55
    xs = [1.2, 3.0, 4.8, 6.6, 8.4]
    ytop, ybot = 4.4, 1.6
    c.text((0.3, ytop + 0.95), "if the virus caused resistance: dishes alike", pos="right", size="footnotesize")
    for x, dots in zip(xs, TOP):
        dish(c, x, ytop, r, dots, colour="ink", dotcol="ink")
    c.text((0.3, ybot + 0.95), "if mutation came first: dishes uneven, with jackpots", pos="right",
           size="footnotesize")
    for i, (x, dots) in enumerate(zip(xs, BOT)):
        dc = "accent" if i == 3 else "ink"
        dish(c, x, ybot, r, dots, colour="ink", dotcol=dc)
    c.text((xs[3], ybot - r - 0.1), "jackpot", pos="below", size="footnotesize", color="accent")
    c.text((xs[0], ybot - r - 0.1), "none", pos="below", size="footnotesize", color="mutedtext")
    c.text((9.1, ybot + 0.4), "the real counts", pos="right", size="footnotesize", color="mutedtext")
    c.text((9.1, ybot), "looked like the", pos="right", size="footnotesize", color="mutedtext")
    c.text((9.1, ybot - 0.4), "bottom row", pos="right", size="footnotesize", color="mutedtext")
