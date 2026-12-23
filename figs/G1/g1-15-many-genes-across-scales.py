"""G1, Chapter 15, fig:many-genes-across-scales. One quantitative trait seen at four scales, bottom to top: the
additive allele that adds a small step, the single gene that still segregates one to two to one, the organism whose
phenotype is the sum, and the population whose many sums give a smooth curve. The unit stays discrete throughout.
"""

import math

from _g1_01 import plant, tag
from _g1_15 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint

FILL = tint("ink", 0.35)


def allele_icon(c, y):
    tag(c, 2.0, y, s=0.26)
    c.segment((3.0, y - 0.3), (3.6, y - 0.3), color="ink", width=1.2)
    c.segment((3.6, y - 0.3), (3.6, y + 0.1), color="ink", width=1.2)
    c.segment((3.6, y + 0.1), (4.2, y + 0.1), color="ink", width=1.2)
    c.arrow((4.2, y + 0.1), (4.2, y + 0.45), color="muted", width=0.9)


def gene_icon(c, y):
    for k, h in zip(range(3), [0.4, 0.8, 0.4]):
        bar(c, 2.2 + 0.7 * k, y - 0.5, y - 0.5 + h, 0.42, fill=FILL, edge="ink")
    c.text((3.6, y - 0.75), "1 : 2 : 1", pos="below", size="footnotesize", color="mutedtext", math=False)


def organism_icon(c, y):
    plant(c, 2.6, y - 0.6, colour="ink", filled=True, h=1.2)
    c.segment((3.4, y - 0.6), (3.4, y + 0.9), color="muted", width=0.8)
    c.segment((3.3, y - 0.6), (3.5, y - 0.6), color="muted", width=0.8)
    c.segment((3.3, y + 0.9), (3.5, y + 0.9), color="muted", width=0.8)
    c.text((3.7, y + 0.15), "height", pos="right", size="footnotesize", color="mutedtext")


def population_icon(c, y):
    pts = [(1.4 + 3.0 * i / 60, y - 0.5 + 1.1 * math.exp(-0.5 * ((i / 60 - 0.5) * 5) ** 2)) for i in range(61)]
    c.spline(pts, color="ink", width=1.3)
    c.segment((1.3, y - 0.5), (4.5, y - 0.5), color="muted", width=0.8)


LEVELS = [
    (1.2, allele_icon, "the allele", "one allele adds a small amount"),
    (3.2, gene_icon, "one gene", "each gene still obeys Mendel"),
    (5.4, organism_icon, "the organism", "the phenotype is the sum"),
    (7.6, population_icon, "the population", "many genotypes and conditions give a curve"),
]


@figure("g1-15-many-genes-across-scales", size=(w(1), 3.6), aspect="auto",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the allele, shows a small tag and a"
            " short upward step, labelled one allele adds a small amount. The next level, one gene, shows three bars in"
            " the ratio one to two to one, labelled each gene still obeys Mendel. The next level, the organism, shows a"
            " single plant with its height marked by a bracket, labelled the phenotype is the sum. The top level, the"
            " population, shows a smooth bell-shaped curve, labelled many genotypes and conditions give a curve. A"
            " brace on the right says the same discrete unit at every level.")
def many_genes_across_scales(c):
    for y, icon, name, note in LEVELS:
        c.text((0.2, y + 0.1), name, pos="right", size="footnotesize")
        icon(c, y)
        c.text((6.0, y + 0.1), note, pos="right", size="footnotesize", color="mutedtext")
    c.text((11.4, 4.4), "the same discrete unit", pos="center", size="footnotesize", color="mutedtext")
    c.text((11.4, 4.05), "at every level", pos="center", size="footnotesize", color="mutedtext")
    c.segment((10.2, 0.7), (10.2, 8.1), color="muted", width=0.9)
    c.segment((10.2, 0.7), (10.0, 0.7), color="muted", width=0.9)
    c.segment((10.2, 8.1), (10.0, 8.1), color="muted", width=0.9)
