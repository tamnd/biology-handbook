"""G1, Chapter 11, fig:chapter-map. The path of the chapter: six stops, from what a mutation is and whether it is
aimed, through the two skills of reading a dose line and measuring a rate, to the father's age and the screen.
Not to scale.
"""

import math

from _g1_11 import CODE, dna_row, worm, w  # noqa: F401
from bhb.figlib import figure


def new_allele(c, x, y):
    dna_row(c, x - 0.75, y, ["A", "C", "G", "T"], changed=2)


def no_aim(c, x, y):
    c.arrow((x - 0.35, y + 0.14), (x + 0.35, y + 0.14), color="muted", width=0.9)
    c.segment((x - 0.1, y + 0.26), (x + 0.1, y + 0.02), color="accent", width=1.1)
    c.text((x, y + 0.45), "need", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((x - 0.35, y - 0.14), (x + 0.35, y - 0.14), color="ink", width=0.9)
    c.text((x, y - 0.42), "chance", pos="center", size="footnotesize", color="mutedtext")


def xrays(c, x, y):
    for dy in (0.22, 0.0, -0.22):
        c.arrow((x - 0.5, y + dy), (x - 0.05, y + dy * 0.4), color="accent", width=0.9)
    # a fly: a head, a body and two wings
    for side in (-1, 1):
        c.spline([(x + 0.3, y + 0.08), (x + 0.3 + 0.14 * side, y - 0.05), (x + 0.3 + 0.24 * side, y - 0.28),
                  (x + 0.3 + 0.08 * side, y - 0.2)], color="ink", width=0.8, closed=True, fill="white")
    c.rounded_rect(x + 0.22, y - 0.25, x + 0.38, y + 0.15, 0.08, color="ink", width=0.9, fill="white")
    c.circle((x + 0.3, y + 0.22), 0.09, color="ink", width=0.9, fill="white")


def a_rate(c, x, y):
    c.text((x, y + 0.22), "1", pos="center", size="footnotesize", math=False)
    c.segment((x - 0.3, y), (x + 0.3, y), color="ink", width=1.0)
    c.text((x, y - 0.22), "100,000", pos="center", size="footnotesize", math=False)


def rising(c, x, y):
    c.segment((x - 0.4, y - 0.3), (x - 0.4, y + 0.35), color="muted", width=0.8)
    c.segment((x - 0.4, y - 0.3), (x + 0.4, y - 0.3), color="muted", width=0.8)
    c.segment((x - 0.4, y - 0.2), (x + 0.4, y + 0.3), color="accent", width=1.2)


def net(c, x, y):
    pts = [(x - 0.35 + 0.7 * i / 6, y - 0.25 + 0.22 * math.sin(i)) for i in range(7)]
    c.spline(pts, color="muted", width=0.9)
    worm(c, x - 0.15, y + 0.15, s=0.5, colour="ink", coiled=True)
    worm(c, x + 0.2, y + 0.12, s=0.5, colour="accent", coiled=True)


STOPS = [
    (1.0, 0.0, new_allele, ["Where new", "alleles", "come from"]),
    (3.0, 0.0, no_aim, ["Mutation", "does", "not aim"]),
    (5.0, 0.0, xrays, ["Muller and", "the X-rays"]),
    (7.0, 0.0, a_rate, ["Measuring", "the rate"]),
    (9.0, 0.0, rising, ["The father's", "age"]),
    (11.0, -0.8, net, ["Screens for", "mutants"]),
]


@figure("g1-11-chapter-map", size=(w(0.9), 2.7), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon and a short label. Where new alleles"
            " come from: a strand of DNA with one letter changed. Mutation does not aim: two arrows, one"
            " labelled need crossed out, one labelled chance kept. Muller and the X-rays: a burst of rays"
            " hitting a fly. Measuring the rate: a small fraction written over a large count. The father's age:"
            " a rising line against a number of years. Screens for mutants: two coiled worms above a wavy line."
            " The last stop sits a little below the line.")
def chapter_map(c):
    c.path([(0.4, 0), (9.4, 0)], color="muted", width=1.2)
    c.path([(9.4, 0), (11.0, -0.8)], color="muted", width=1.2, arrow="->")
    for x, y, icon, title in STOPS:
        c.point((x, y), color="ink", r=2.2)
        icon(c, x, y + 0.85)
        for k, line in enumerate(title):
            c.text((x, y - 0.18 - 0.42 * k), line, pos="below", size="footnotesize")
