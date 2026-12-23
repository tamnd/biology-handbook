"""G1, Chapter 8, fig:summary. The chapter in one storyline: genes on one chromosome travel together, a crossover
now and then swaps a piece, and the share of recombinants is a distance that lays the genes on a map.
"""

from _g1_08 import CODE, chromo, w  # noqa: F401
from bhb.figlib import figure


def two_dots(c, x, y, colour):
    c.circle((x, y + 0.3), 0.07, color=colour, width=0.8, fill=colour)
    c.circle((x, y - 0.3), 0.07, color=colour, width=0.8, fill=colour)


@figure("g1-08-summary", size=(w(0.95), 3.2), aspect="auto",
        alt="A single storyline in three joined panels, left to right. The first panel shows a pair of chromosomes"
            " carrying two marked dots each, with the words genes on one chromosome travel together. An arrow leads"
            " to the second panel, where the pair is crossed in an X between the dots, with the words a crossover now"
            " and then swaps a piece, the farther apart the more often. An arrow leads to the third panel, a line"
            " marked with ticks and distances in map units, with the words so the share of recombinants is a"
            " distance, and the genes lie in a map. A line below reads: linkage, crossing over and the map are one"
            " idea.")
def summary(c):
    # panel 1: genes travel together
    chromo(c, 1.4, 4.4, length=1.4, half_width=0.1, colour="ink")
    chromo(c, 1.9, 4.4, length=1.4, half_width=0.1, colour="accent")
    two_dots(c, 1.4, 4.4, "ink")
    two_dots(c, 1.9, 4.4, "accent")
    c.text((1.65, 3.2), "genes on one", pos="center", size="footnotesize")
    c.text((1.65, 2.85), "chromosome travel together", pos="center", size="footnotesize")

    c.arrow((2.9, 4.4), (3.7, 4.4), color="muted", width=1.0)

    # panel 2: a crossover
    chromo(c, 4.6, 4.4, length=1.4, half_width=0.1, colour="ink")
    chromo(c, 5.1, 4.4, length=1.4, half_width=0.1, colour="accent")
    c.circle((4.6, 4.7), 0.07, color="ink", width=0.8, fill="ink")
    c.circle((5.1, 4.7), 0.07, color="accent", width=0.8, fill="accent")
    c.segment((4.6, 4.2), (5.1, 4.0), color="muted", width=1.2)
    c.segment((5.1, 4.2), (4.6, 4.0), color="muted", width=1.2)
    c.text((4.85, 3.2), "a crossover swaps a piece,", pos="center", size="footnotesize")
    c.text((4.85, 2.85), "the farther apart the more often", pos="center", size="footnotesize")

    c.arrow((6.0, 4.4), (6.8, 4.4), color="muted", width=1.0)

    # panel 3: a map
    c.segment((7.2, 4.4), (9.6, 4.4), color="ink", width=1.3)
    for x in (7.2, 7.5, 8.5, 9.6):
        c.segment((x, 4.3), (x, 4.5), color="ink", width=0.9)
        c.point((x, 4.4), color="ink", r=1.6)
    c.text((8.4, 3.2), "the share of recombinants", pos="center", size="footnotesize")
    c.text((8.4, 2.85), "is a distance: a map", pos="center", size="footnotesize")

    c.text((5.0, 1.9), "linkage, crossing over and the map are one idea", pos="center",
           size="footnotesize", color="mutedtext")
