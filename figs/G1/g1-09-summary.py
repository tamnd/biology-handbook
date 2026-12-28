"""G1, Chapter 9, fig:summary. The chapter's turn in two panels. On the left, the wrong idea that the recombination

fraction between two far-apart genes is their map distance: the measure saturates at one half and hides the double
crossovers. On the right, the three-point method: eight counts give the order, the two short-interval distances that
add up, the coefficient of coincidence, and a map function to correct a long measure.
"""

from _g1_09 import CODE, WILD, haldane, kosambi, w  # noqa: F401
from bhb.figlib import figure


def cross_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


@figure("g1-09-summary", size=(w(0.95), 3.0), aspect="equal",
        alt="Two panels. The left panel, headed one distance from two genes and marked with a cross, shows a line with"
            " two far-apart genes and a note that the recombination fraction stops at one half and misses double"
            " crossovers. The right panel, headed three genes at once and marked with a tick, shows four results: a"
            " line with a, c, b for the order; 10 plus 20 map units for the two distances that add; c equals 0.6 for"
            " the coincidence; and a small rising curve for the map function. A line below reads short intervals add;"
            " a map function corrects a long one.")
def summary(c):
    c.segment((5.9, 1.9), (5.9, 6.6), color="light", width=0.8)

    # left panel: the wrong idea
    cross_mark(c, 0.9, 6.3)
    c.text((1.3, 6.3), "one distance from two genes", pos="right", size="footnotesize")
    c.segment((1.0, 4.6), (4.6, 4.6), color="ink", width=1.6)
    c.circle((1.0, 4.6), 0.1, color="ink", width=1.0, fill=WILD)
    c.circle((4.6, 4.6), 0.1, color="ink", width=1.0, fill=WILD)
    c.text((2.8, 4.1), "r stops at 0.5", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.8, 3.65), "doubles hidden", pos="center", size="footnotesize", color="mutedtext")

    # right panel: the method
    tick_mark(c, 7.0, 6.3)
    c.text((7.4, 6.3), "three genes at once", pos="right", size="footnotesize")
    # order
    c.segment((7.1, 5.35), (8.9, 5.35), color="ink", width=1.4)
    for x, h in [(7.1, "a"), (8.0, "c"), (8.9, "b")]:
        c.circle((x, 5.35), 0.08, color="ink", width=1.0, fill=WILD)
        c.text((x, 5.2), h, pos="below", size="footnotesize", math=True)
    c.text((9.4, 5.35), "order", pos="right", size="footnotesize", color="mutedtext")
    c.text((7.1, 4.35), "10 + 20 map units", pos="right", size="footnotesize", math=False)
    c.text((7.1, 3.75), "c = 0.6", pos="right", size="footnotesize", math=True)
    pts = [(7.2 + 1.6 * (k / 20.0), 2.35 + 1.4 * kosambi(k / 20.0)) for k in range(21)]
    c.spline(pts, color="accent", width=1.2)
    c.text((9.1, 2.8), "map function", pos="right", size="footnotesize", color="mutedtext")

    c.text((6.0, 1.4), "short intervals add; a map function corrects a long one", pos="center", size="footnotesize")
