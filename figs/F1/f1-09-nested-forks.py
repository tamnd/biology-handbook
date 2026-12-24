"""F1, Chapter 9, fig:nested-forks. Overlapping rounds of copying on the E. coli loop. Each round takes about 40

minutes, but a new round starts every division time, so the loop carries nested forks from more than one round at
once. This is how a cell divides faster than it can copy its DNA start to finish. After Cooper and Helmstetter.
"""

import math

from _f1_09 import CODE, w  # noqa: F401
from bhb.figlib import figure

R = 1.5
CY = 6.2
CXS = [2.2, 5.5, 8.8]


def arc(cx, cy, r, a0_deg, a1_deg, n=24):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0_deg + (a1_deg - a0_deg) * i / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


@figure("f1-09-nested-forks", size=(w(0.75), 2.6), aspect="equal",
        alt="Three circles in a row, each the loop of E. coli DNA, showing rounds of copying that overlap. The left"
            " circle has one pair of forks newly started at the origin at the top, copying a short way down each side."
            " The middle circle, twenty minutes later, has that first pair of forks halfway round, and a new pair of"
            " forks newly started at each of the two new origins inside, so the loop now carries forks from two rounds"
            " nested inside each other. The right circle shows the first round meeting at the bottom as a second round"
            " continues. Arrows mark the direction each fork travels. The picture shows a cell starts a new round of"
            " copying before the last one finishes.")
def nested_forks(c):
    labels = ["start", "20 min: two rounds", "40 min: round meets"]
    spans = [25, 90, 160]      # how many degrees each side has been copied, left circle to right
    for cx, span, lab in zip(CXS, spans, labels):
        # the loop
        c.circle((cx, CY), R, color="muted", width=1.0, fill="white")
        c.point((cx, CY + R), color="ink", r=2.0)       # the origin at the top
        # the copied portion, an arc down each side from the top
        c.path(arc(cx, CY, R, 90, 90 + span), color="ink", width=1.8)
        c.path(arc(cx, CY, R, 90, 90 - span), color="ink", width=1.8)
        # a fork marker and a direction arrow at each advancing end
        for sgn in (1, -1):
            a = math.radians(90 + sgn * span)
            fx, fy = cx + R * math.cos(a), CY + R * math.sin(a)
            c.point((fx, fy), color="ink", r=1.8)
            if span < 150:
                b = math.radians(90 + sgn * (span - 14))
                c.segment((cx + R * math.cos(b), CY + R * math.sin(b)), (fx, fy), color="ink",
                          width=1.0, arrow="->")
        c.text((cx, CY - R - 0.5), lab, pos="below", size="footnotesize")

    # the middle and right circles carry a new, inner round nested inside the first
    for cx, inner_span in ((CXS[1], 25), (CXS[2], 70)):
        r2 = R * 0.52
        cy2 = CY + 0.1
        c.circle((cx, cy2), r2, color="muted", width=0.7, dash="dashed")
        c.point((cx, cy2 + r2), color="ink", r=1.5)
        c.path(arc(cx, cy2, r2, 90, 90 + inner_span), color="ink", width=1.3)
        c.path(arc(cx, cy2, r2, 90, 90 - inner_span), color="ink", width=1.3)
