"""F4, Chapter 11, fig:summary. The chapter on one picture: the t is the gap between two means over the spread within
them, read against the t curve, and pairing collapses two spread columns into one tight column of differences.
"""

from _f4_11 import CODE, t_pdf, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of the t test. At the top left a large fraction: the top labelled signal, the gap between two"
       " means, drawn as two short lines a gap apart; the bottom labelled noise, the spread within the groups, drawn"
       " as a band; and an equals sign leading to a pure number t. To the right of the fraction a small t curve with"
       " its fatter tails marked, the place you read t against. Along the bottom a strip shows the paired idea: two"
       " columns joined pair by pair collapse into one tight column of differences above a zero line. A banner reads"
       " gap over spread, read against the t curve.")


PAIRS = ((0.52, 0.74), (0.83, 1.09), (1.12, 1.35), (0.68, 0.92))   # heights in inches: the control, the treated
ZERO = 0.6


@figure("f4-11-summary", size=(w(0.9), 3.3), alt=ALT)
def summary(c):
    c.view(0, 4.64, 0, 3.18)                       # inches at print size
    c.text((2.32, 3.06), "gap over spread, read against the t curve")

    # the fraction: signal over noise = t
    c.text((0.6, 2.6), "signal", pos="left", color="mutedtext")
    c.segment((0.75, 2.5), (1.3, 2.5), color="muted", width=1.4)       # the two means, a gap apart
    c.segment((1.2, 2.7), (1.75, 2.7), width=1.4)
    c.path([(1.25, 2.5), (1.25, 2.7)], color="accent", width=0.9, arrow="<->")
    c.segment((0.7, 2.3), (1.8, 2.3), width=1.2)                       # the fraction bar
    c.text((0.6, 2.0), "noise", pos="left", color="mutedtext")
    c.polygon([(0.85, 1.94), (1.65, 1.94), (1.65, 2.06), (0.85, 2.06)], color="muted", width=0.8,
              fill=tint("muted", 0.7))                                 # the spread band
    c.label((1.9, 2.3), r"=\ t", pos="right", size="normalsize")

    # the t curve to the right, the place you read t against: two degrees of freedom, t from -4 to 4
    def at(t):
        return 3.4 + 0.2 * t, 1.93 + 2.2 * t_pdf(t, 2)

    c.segment((2.55, 1.93), (4.25, 1.93), color="muted", width=0.7)
    c.path([at(k / 10) for k in range(-40, 41)], width=1.3)
    c.path([(4.05, 2.3), (at(3)[0], at(3)[1] + 0.03)], color="mutedtext", width=0.8, arrow="->")
    c.text((4.05, 2.3), "fatter tails", pos="above", color="mutedtext")
    c.text((3.4, 1.78), "the t curve", color="mutedtext")

    # the paired idea along the bottom: the differences are the rises of the lines, at the same scale
    for k, (yc, yt) in enumerate(PAIRS):
        c.segment((0.95, yc), (1.6, yt), color="muted", width=0.6)
        c.point((0.95, yc), color="muted", r=1.8)
        c.point((1.6, yt), color="ink", r=1.8)
        c.point((3.4 + 0.07 * (k - 1.5), ZERO + yt - yc), color="accent", r=1.8)
    c.path([(2.05, 0.85), (2.6, 0.85)], color="muted", width=1.1, arrow="->")
    c.segment((2.9, ZERO), (3.9, ZERO), color="muted", width=0.9, dash="dashed")
    c.text((3.9, ZERO), "zero", pos="right", color="mutedtext")
    c.text((1.28, 0.2), "two groups, paired", color="mutedtext")
    c.text((3.4, 0.2), "differences", color="mutedtext")
