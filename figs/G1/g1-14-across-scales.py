"""G1, Chapter 14, fig:across-scales. One allele read at four scales: a place on a chromosome, the two alleles a
person carries, a family that shows how the allele passes, and a population in which carriers are common while the
affected are rare. A pedigree is the tool of the family scale.
"""

from _g1_14 import CODE, female, male, mate, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-14-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels drawn from bottom to top. The lowest level, the molecule and cell, is a single"
            " chromosome drawn as a rod with a small marked dot on it, labelled an allele at a place on a"
            " chromosome. The next level, the person, is one circle with the genotype capital A small a beside it,"
            " labelled a person carries two alleles. The next level, the family, is a small pedigree of two parents"
            " and an affected child, labelled a pedigree shows how the allele passes. The top level, the"
            " population, is a row of eight symbols of which two carry a carrier dot and one is filled, labelled"
            " carriers are common and the affected are rare. A note on the right says the same allele is read at"
            " every level.")
def across_scales(c):
    xi, xt = 2.6, 3.4
    # level 1: an allele on a chromosome
    y = 0.8
    c.rounded_rect(xi - 0.1, y - 0.45, xi + 0.1, y + 0.45, 0.1, color="ink", width=1.0, fill=tint("ink", 0.72))
    c.circle((xi, y + 0.12), 0.08, color="ink", width=0.8, fill="accent")
    c.text((xt + 0.4, y), "an allele at a place on a chromosome", pos="right", size="footnotesize")
    # level 2: a person with two alleles
    y = 2.35
    female(c, xi, y, carrier=True, s=0.9)
    c.text((xi + 0.5, y), "Aa", pos="right", size="footnotesize", math=True)
    c.text((xt + 0.4, y), "a person carries two alleles", pos="right", size="footnotesize")
    # level 3: a family
    y = 4.9
    male(c, xi - 0.55, y, s=0.75)
    female(c, xi + 0.55, y, s=0.75)
    mate(c, xi - 0.55, xi + 0.55, y, s=0.75)
    c.segment((xi, y), (xi, y - 0.9), color="ink", width=0.9)
    male(c, xi, y - 1.15, affected=True, s=0.75)
    c.text((xt + 0.4, y - 0.5), "a pedigree shows how it passes", pos="right", size="footnotesize")
    # level 4: a population
    y = 6.4
    kinds = ["m", "f", "fc", "m", "mc", "f", "ma", "f"]
    for i, k in enumerate(kinds):
        x = 1.1 + i * 0.44
        if k[0] == "m":
            male(c, x, y, affected=(k == "ma"), carrier=(k == "mc"), s=0.42)
        else:
            female(c, x, y, affected=(k == "fa"), carrier=(k == "fc"), s=0.42)
    c.text((xt + 1.0, y), "carriers common, affected rare", pos="right", size="footnotesize")

    c.text((10.0, 3.9), "one allele,", pos="center", size="footnotesize", color="mutedtext")
    c.text((10.0, 3.55), "read at", pos="center", size="footnotesize", color="mutedtext")
    c.text((10.0, 3.2), "every level", pos="center", size="footnotesize", color="mutedtext")
