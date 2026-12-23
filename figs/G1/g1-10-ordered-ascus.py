"""G1, Chapter 10, fig:ordered-ascus. The plan's picture 9. An ordered ascus of Neurospora read two ways. With no
crossover between the gene and its centromere the two alleles separate at the first division and the spores lie in
two blocks of four, 4:4: first-division segregation. With a crossover between the gene and the centromere the alleles
separate only at the second division and the spores lie in alternating pairs, 2:2:2:2: second-division segregation.
"""

from _g1_10 import CODE, chromatids, spore, w  # noqa: F401
from bhb.figlib import figure


def row_ascus(c, x0, y, order, r=0.2, gap=0.52, pair_gap=0.18):
    """A horizontal ascus: spores left to right, grouped in four pairs."""
    xs = []
    x = x0
    for i in range(len(order)):
        xs.append(x)
        x += gap
        if i % 2 == 1 and i != len(order) - 1:
            x += pair_gap
    left, right = xs[0] - r - 0.14, xs[-1] + r + 0.14
    c.rounded_rect(left, y - r - 0.14, right, y + r + 0.14, r + 0.14, color="muted", width=1.0)
    for xi, a in zip(xs, order):
        spore(c, xi, y, a, r=r)
    return xs


@figure("g1-10-ordered-ascus", size=(w(1), 3.4), aspect="equal",
        alt="Two rows, each reading left to right. The top row is headed no crossover between the gene and the"
            " centromere. It shows a pair of homologues as sister chromatids, the dark allele on one homologue and"
            " the pale allele on the other near the far end from the centromere dot; an arrow leads to a horizontal"
            " ascus whose eight spores lie as four dark then four pale, labelled 4:4, first-division segregation. The"
            " bottom row is headed a crossover between the gene and the centromere, marked by a small cross on the"
            " inner chromatids; its arrow leads to an ascus whose eight spores lie as two dark, two pale, two dark,"
            " two pale, labelled 2:2:2:2, second-division segregation. A note reads: the order of the spores shows"
            " when the alleles separated.")
def ordered_ascus(c):
    ya, yb = 4.6, 1.5
    # top row: no crossover, first-division segregation
    c.text((2.0, 5.7), "no crossover between gene and centromere", pos="center", size="footnotesize")
    chromatids(c, 1.3, ya, "A", crossed=False, s=0.9)
    c.arrow((2.5, ya), (3.4, ya), color="muted", width=0.9)
    row_ascus(c, 4.0, ya, "AAAAaaaa")
    c.text((8.7, ya + 0.3), "4 : 4", pos="center", size="footnotesize")
    c.text((8.7, ya - 0.25), "first-division", pos="center", size="footnotesize", color="mutedtext")
    c.text((8.7, ya - 0.6), "segregation", pos="center", size="footnotesize", color="mutedtext")
    # bottom row: a crossover, second-division segregation
    c.text((2.0, 2.65), "a crossover between gene and centromere", pos="center", size="footnotesize")
    chromatids(c, 1.3, yb, "A", crossed=True, s=0.9)
    c.arrow((2.5, yb), (3.4, yb), color="muted", width=0.9)
    row_ascus(c, 4.0, yb, "AAaaAAaa")
    c.text((8.7, yb + 0.3), "2 : 2 : 2 : 2", pos="center", size="footnotesize")
    c.text((8.7, yb - 0.25), "second-division", pos="center", size="footnotesize", color="mutedtext")
    c.text((8.7, yb - 0.6), "segregation", pos="center", size="footnotesize", color="mutedtext")
    c.text((5.3, 0.1), "the order of the spores shows when the alleles separated",
           pos="center", size="footnotesize", color="mutedtext")
