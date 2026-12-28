"""G1, Chapter 7, fig:intragenic-recombination. Recombination between two mutant sites in one gene. The two parent

genomes carry two mutations at two places in the one gene. A crossover between the places makes a wild-type genome,
whole at both places, and a double-mutant genome. Plated on K-12(lambda), only the wild-type recombinant grows, so a
count of its plaques measures how far apart the two sites lie.
"""

from _g1_07 import CODE, dish, site_bar, tick_mark, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-07-intragenic-recombination", size=(w(0.86), 3.5), aspect="equal",
        alt="At the top, two long bars for the two parent genomes, one above the other, each showing the one"
            " gene as a region with two marked sites inside it, site one nearer the left and site two nearer the"
            " right. The upper bar has a cross at site one and a whole site two; the lower bar has a whole site"
            " one and a cross at site two. An X between the bars, drawn between the two sites, marks a"
            " crossover. An arrow leads down to the two products. The first product is a single bar with a cross"
            " at both sites, labelled double mutant. The second product is a single bar with both sites whole,"
            " labelled wild type, with a tick. An arrow from it leads down to a small dish of strain K-12 with"
            " lambda that shows one plaque, labelled only the wild-type recombinant grows here.")
def intragenic_recombination(c):
    # parent genomes
    site_bar(c, 1.4, 7.4, 6.6, sites=[6.0], crosses=[3.0])
    site_bar(c, 1.4, 7.4, 5.8, sites=[3.0], crosses=[6.0])
    # crossover between the two sites
    c.segment((4.2, 6.05), (4.8, 6.35), color="ink", width=1.1)
    c.segment((4.2, 6.35), (4.8, 6.05), color="ink", width=1.1)
    c.text((7.7, 6.2), "crossover", pos="right", size="footnotesize", color="mutedtext")

    c.arrow((4.5, 5.45), (4.5, 4.75), color="muted", width=0.9)

    # product 1: the double mutant
    site_bar(c, 1.4, 7.4, 4.35, crosses=[3.0, 6.0])
    c.text((7.7, 4.35), "double mutant", pos="right", size="footnotesize", color="mutedtext")

    # product 2: the wild-type recombinant
    site_bar(c, 1.4, 7.4, 3.6, sites=[3.0, 6.0])
    tick_mark(c, 7.85, 3.6, s=0.18, color="ink")
    c.text((8.15, 3.6), "wild type", pos="right", size="footnotesize")

    # selection on K-12(lambda)
    c.arrow((2.6, 3.35), (2.6, 2.7), color="muted", width=0.9)
    dish(c, 2.6, 1.75, 0.85, plaques=[(0.1, 0.1, 0.27)])
    c.text((3.8, 1.92), "only the wild-type", pos="right", size="footnotesize", color="mutedtext")
    c.text((3.8, 1.58), "recombinant grows here", pos="right", size="footnotesize", color="mutedtext")
