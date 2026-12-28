"""G1, Chapter 10, fig:four-products. One diploid cell gives four products by meiosis, a tetrad; in Neurospora one
more mitosis makes eight spores, an octad. All of them stay together in one ascus, so none is lost.
"""

from _g1_10 import CODE, w  # noqa: F401
from bhb.figlib import figure


def cell(c, x, y, r, allele=None):
    c.circle((x, y), r, color="ink", width=1.0, fill="white")
    if allele is not None:
        fill = "accent" if allele == "A" else "white"
        c.circle((x, y), 0.12, color="ink", width=0.8, fill=fill)


@figure("g1-10-four-products", size=(w(1), 3.0), aspect="equal",
        alt="A branching lineage in four columns, left to right, joined by short lines. The first column has"
            " one large cell holding a pair of chromosomes, one with a dark allele and one with a pale allele,"
            " labelled one diploid cell. The second column has two cells, one with the dark allele and one with"
            " the pale allele, labelled meiosis I. The third column has four cells, two with a dark allele and"
            " two with a pale allele, labelled meiosis II, a tetrad of four products. The fourth column has"
            " eight cells, four dark and four pale, labelled one mitosis, an octad of eight spores. A brace on"
            " the right joins the eight cells under the words all held in one ascus.")
def four_products(c):
    x0, x1, x2, x3 = 1.0, 3.3, 5.5, 7.6
    # column 0: the diploid cell with a pair of homologues
    c.circle((x0, 4.0), 0.5, color="ink", width=1.0, fill="white")
    c.segment((x0 - 0.16, 3.7), (x0 - 0.16, 4.3), color="ink", width=1.1)
    c.segment((x0 + 0.16, 3.7), (x0 + 0.16, 4.3), color="ink", width=1.1)
    c.circle((x0 - 0.16, 4.18), 0.09, color="ink", width=0.8, fill="accent")
    c.circle((x0 + 0.16, 4.18), 0.09, color="ink", width=0.8, fill="white")
    # column 1: two cells
    y1 = [5.0, 3.0]
    for y, a in zip(y1, ["A", "a"]):
        c.segment((x0 + 0.55, 4.0), (x1 - 0.42, y), color="muted", width=0.8)
        cell(c, x1, y, 0.42, a)
    # column 2: four cells, the tetrad
    y2 = [5.6, 4.6, 3.4, 2.4]
    al2 = ["A", "A", "a", "a"]
    for ys, (y, a) in zip([y1[0], y1[0], y1[1], y1[1]], zip(y2, al2)):
        c.segment((x1 + 0.46, ys), (x2 - 0.36, y), color="muted", width=0.8)
        cell(c, x2, y, 0.36, a)
    # column 3: eight cells, the octad
    y3 = [6.0, 5.4, 4.8, 4.2, 3.4, 2.8, 2.2, 1.6]
    al3 = list("AAAAaaaa")
    srcs = [y2[0], y2[0], y2[1], y2[1], y2[2], y2[2], y2[3], y2[3]]
    for ys, y, a in zip(srcs, y3, al3):
        c.segment((x2 + 0.4, ys), (x3 - 0.3, y), color="muted", width=0.8)
        cell(c, x3, y, 0.3, a)
    c.brace((x3 + 0.5, 6.2), (x3 + 0.5, 1.4), "all held in one ascus", math=False)
    # column labels
    c.text((x0, 0.8), "one diploid cell", pos="center", size="footnotesize")
    c.text((x1, 0.8), "meiosis I", pos="center", size="footnotesize")
    c.text((x2, 0.8), "meiosis II:", pos="center", size="footnotesize")
    c.text((x2, 0.42), "a tetrad of four", pos="center", size="footnotesize", color="mutedtext")
    c.text((x3, 0.8), "one mitosis:", pos="center", size="footnotesize")
    c.text((x3, 0.42), "an octad of eight", pos="center", size="footnotesize", color="mutedtext")
