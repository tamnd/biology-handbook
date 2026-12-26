"""F4, Chapter 11, fig:summary. The chapter on one picture: the t is the gap between two means over the spread within
them, read against the t curve, and pairing collapses two spread columns into one tight column of differences.
"""

from _f4_11 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single picture of the t test. In the centre a large fraction: the top labelled signal, the gap between two"
       " means, drawn as two short lines a gap apart; the bottom labelled noise, the spread within the groups, drawn"
       " as a band; and an equals sign leading to a pure number t. To the right of the fraction a small t curve with"
       " its fatter tails marked, the place you read t against. Along the bottom a strip shows the paired idea: two"
       " columns joined pair by pair collapse into one tight column of differences above a zero line. A banner reads"
       " gap over spread, read against the t curve.")


@figure("f4-11-summary", size=(w(0.9), 3.4), aspect="auto", alt=ALT)
def summary(c):
    c.text((5.0, 6.7), "gap over spread, read against the t curve", pos="center", size="footnotesize")

    # the fraction: signal over noise = t
    c.segment((1.4, 5.2), (2.1, 5.2), width=1.2)                       # the two means, a gap apart
    c.segment((2.5, 4.8), (3.2, 4.8), width=1.2)
    c.text((0.6, 5.0), "signal", pos="center", size="scriptsize", color="mutedtext")
    c.segment((1.1, 4.3), (3.4, 4.3), width=1.3)                       # the fraction bar
    c.segment((1.7, 3.7), (2.8, 3.7), color="muted", width=3.2)        # the spread band
    c.text((0.6, 3.7), "noise", pos="center", size="scriptsize", color="mutedtext")
    c.label((3.9, 4.3), r"=\ t", pos="right", size="normalsize")

    # the t curve to the right, the place you read t against
    c.spline([(5.6, 3.9), (6.0, 4.1), (6.5, 5.0), (7.0, 4.1), (7.4, 3.9)], width=1.2)
    c.path([(7.7, 4.3), (7.2, 3.95)], color="mutedtext", width=0.8, arrow="->")
    c.text((7.9, 4.5), "fatter tails", pos="center", size="scriptsize", color="mutedtext")
    c.text((6.5, 3.5), "the t curve", pos="center", size="scriptsize", color="mutedtext")

    # the paired idea along the bottom
    for yc, yt in [(1.2, 1.5), (1.7, 1.9), (2.1, 2.4), (0.9, 1.1)]:
        c.segment((1.2, yc), (2.0, yt), color="light", width=0.7)
        c.point((1.2, yc), color="muted", r=1.3)
        c.point((2.0, yt), color="ink", r=1.3)
    c.text((1.6, 0.4), "two groups, paired", pos="center", size="scriptsize", color="mutedtext")

    c.path([(2.9, 1.5), (3.9, 1.5)], color="muted", width=1.0, arrow="->")

    zero = 0.8
    c.segment((4.3, zero), (5.9, zero), color="muted", width=0.8, dash="dotted")
    c.text((5.9, zero), "zero", pos="right", size="scriptsize", color="mutedtext")
    for k, dy in enumerate([1.5, 1.7, 1.6, 1.8]):
        c.point((5.0 + (k - 1.5) * 0.08, dy), color="ink", r=1.5)
    c.text((5.0, 0.4), "differences", pos="center", size="scriptsize", color="mutedtext")
