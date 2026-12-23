"""G1, Chapter 8, fig:crossing-over. A crossover between two linked genes. With no crossover the parental
combinations pass whole; a crossover between the genes swaps the lower allele and makes two recombinants.
"""

from _g1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure


def dot(c, x, y, filled, r=0.07):
    c.circle((x, y), r, color="ink", width=0.8, fill="ink" if filled else "white")


def gamete(c, x, y, top, bot):
    """A small gamete chromosome carrying two alleles, each (letter, filled)."""
    tl, tf = top
    bl, bf = bot
    c.rounded_rect(x - 0.09, y - 0.46, x + 0.09, y + 0.46, 0.09, color="ink", width=0.9)
    dot(c, x, y + 0.24, tf, r=0.06)
    dot(c, x, y - 0.24, bf, r=0.06)
    c.text((x, y + 0.68), tl + bl, pos="above", size="footnotesize")


def parent_pair(c, x, y, crossed):
    """The homologous pair of a dihybrid in coupling. If crossed, an X marks a crossover between the two genes."""
    c.rounded_rect(x - 0.3 - 0.09, y - 0.46, x - 0.3 + 0.09, y + 0.46, 0.09, color="ink", width=1.0)
    c.rounded_rect(x + 0.3 - 0.09, y - 0.46, x + 0.3 + 0.09, y + 0.46, 0.09, color="accent", width=1.0)
    # upper alleles P and p
    dot(c, x - 0.3, y + 0.24, True)
    dot(c, x + 0.3, y + 0.24, False)
    c.text((x - 0.52, y + 0.24), "P", pos="left", size="footnotesize")
    c.text((x + 0.52, y + 0.24), "p", pos="right", size="footnotesize")
    # lower alleles L and l
    dot(c, x - 0.3, y - 0.24, True)
    dot(c, x + 0.3, y - 0.24, False)
    c.text((x - 0.52, y - 0.24), "L", pos="left", size="footnotesize")
    c.text((x + 0.52, y - 0.24), "l", pos="right", size="footnotesize")
    if crossed:
        c.segment((x - 0.3, y + 0.02), (x + 0.3, y - 0.14), color="muted", width=1.1)
        c.segment((x + 0.3, y + 0.02), (x - 0.3, y - 0.14), color="muted", width=1.1)


@figure("g1-08-crossing-over", size=(w(1), 3.6), aspect="auto",
        alt="Two rows showing meiosis of a dihybrid in coupling. The top row, headed no crossover, shows a pair of"
            " homologous chromosomes: one carries P above L as filled dots, the other carries p above l as open"
            " dots. An arrow leads to two gametes, P L and p l, labelled parental. The bottom row, headed crossover"
            " between the genes, shows the same pair but now crossed in an X between the colour dot and the pollen"
            " dot. An arrow leads to four gametes: P L and p l labelled parental, and P l and p L labelled"
            " recombinant. A note reads: the exchange swaps the lower allele.")
def crossing_over(c):
    # top row: no crossover
    c.text((1.9, 3.55), "no crossover", pos="center", size="footnotesize", color="mutedtext")
    parent_pair(c, 1.9, 2.6, crossed=False)
    c.arrow((3.0, 2.6), (4.2, 2.6), color="ink", width=1.0)
    gamete(c, 5.1, 2.6, ("P", True), ("L", True))
    gamete(c, 6.1, 2.6, ("p", False), ("l", False))
    c.text((5.6, 1.75), "parental", pos="center", size="footnotesize")

    # bottom row: crossover between the genes
    c.text((1.9, 0.9), "crossover between the genes", pos="center", size="footnotesize", color="mutedtext")
    parent_pair(c, 1.9, 0.0, crossed=True)
    c.arrow((3.0, 0.0), (4.2, 0.0), color="ink", width=1.0)
    gamete(c, 5.1, 0.0, ("P", True), ("L", True))
    gamete(c, 6.1, 0.0, ("p", False), ("l", False))
    gamete(c, 7.5, 0.0, ("P", True), ("l", False))
    gamete(c, 8.5, 0.0, ("p", False), ("L", True))
    c.text((5.6, -0.85), "parental", pos="center", size="footnotesize")
    c.text((8.0, -0.85), "recombinant", pos="center", size="footnotesize", color="accent")

    c.text((5.0, -1.7), "the exchange swaps the lower allele", pos="center",
           size="footnotesize", color="mutedtext")
