"""F1, Chapter 9, fig:nested-forks. Overlapping rounds of copying on the E. coli loop. Each round takes about 40
minutes, but a new round starts every division time, so the loop carries nested forks from more than one round at
once. This is how a cell divides faster than it can copy its DNA start to finish. After Cooper and Helmstetter.
"""

import math

from _f1_09 import CODE, w  # noqa: F401
from bhb.figlib import figure


R = 0.44            # inches, the loop
Y = 1.12


def at(x, r, deg):
    """The point at the angle deg from the top of a loop, to the right for a positive angle."""
    return (x + r * math.sin(math.radians(deg)), Y + r * math.cos(math.radians(deg)))


def bubble(c, x, r, span, gap, width):
    """The copied part of a strand at the radius r: two strands side by side, that meet at the two forks."""
    for side in (-1, 1):
        pts = []
        for k in range(61):
            d = -span + 2 * span * k / 60
            pts.append(at(x, r(d) + side * gap * min(1.0, (span - abs(d)) / 14), d))
        c.path(pts, color="ink", width=width)


def heading(c, x, r, span):
    """The two arrows that show where the forks at the angle span are going."""
    for side in (-1, 1):
        c.path([at(x, r, side * (span - 8 + 3 * k)) for k in range(9)], color="muted", width=0.8, arrow="->")


@figure("f1-09-nested-forks", size=(w(0.75), 1.85), aspect="equal",
        alt="Three circles in a row, each the loop of E. coli DNA, showing rounds of copying that overlap. The"
            " left circle has one pair of forks newly started at the origin at the top, and between them the"
            " copied DNA is drawn as two strands side by side. The middle circle, twenty minutes later, has that"
            " first pair of forks halfway round, and a new pair of forks newly started at each of the two new"
            " origins, one on each copy, so the loop now carries forks from two rounds nested inside each other."
            " The right circle shows the first round meeting at the bottom as a second round continues. Arrows"
            " mark the direction each fork travels. The picture shows a cell starts a new round of copying"
            " before the last one finishes.")
def nested_forks(c):
    # the unit of the canvas is one inch
    for x, first, second, words in ((0.66, 24, 0, ("start",)), (1.97, 90, 24, ("20 min:", "two rounds")),
                                    (3.28, 158, 88, ("40 min:", "first round meets"))):
        c.path([at(x, R, first + k * (360 - 2 * first) / 60) for k in range(61)], color="muted", width=0.9)
        if not second:
            bubble(c, x, lambda d: R, first, 0.06, 1.1)
            for r in (R - 0.06, R + 0.06):
                c.point(at(x, r, 0), r=1.5)
        else:
            for side in (-1, 1):                # each of the two copies carries a round of its own
                def strand(d, side=side, first=first):
                    return R + side * 0.07 * min(1.0, (first - abs(d)) / 14)

                for s in (-1, 1):
                    c.path([at(x, strand(d), s * d) for d in [second + (first - second) * k / 40 for k in range(41)]],
                           color="ink", width=1.1)
                bubble(c, x, strand, second, 0.03, 1.1)
                for e in (-0.03, 0.03):
                    c.point(at(x, R + side * 0.07 + e, 0), r=1.2)
                heading(c, x, R + side * 0.17, second)
        heading(c, x, R + 0.15, first)
        for k, line in enumerate(words):
            c.text((x, 0.32 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize")
