"""G1, Chapter 4, fig:across-scales. The one idea, a gene rides on a chromosome, seen at four scales from the single
chromosome up to a whole population. What changes from scale to scale is the method used to read the idea, not the
idea itself.
"""

from _g1_04 import CODE, allele_dot, chromo, fly, female, male, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-04-across-scales", size=(w(1), 3.6), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the molecule and cell, shows one"
            " chromosome drawn as a rod with a small marked dot on it, labelled a gene sits at a place on a"
            " chromosome. The next level, the organism, shows one long pair of chromosomes and one odd pair, a long"
            " and a short, labelled the sex chromosomes among the set. The next level, the cross, shows a red-eyed"
            " female crossed with a white-eyed male and an arrow to offspring, labelled read by counting a cross. The"
            " top level, the population, shows a row of female and male glyphs in roughly equal numbers, labelled the"
            " sex ratio near one to one. A note on the right says the same idea is read at every level.")
def across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.2), title, pos="right", size="footnotesize")
        c.text((x, y - 0.2), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the gene on the chromosome
    chromo(c, 2.0, 0.9, length=0.7, half_width=0.09, colour="ink")
    allele_dot(c, 2.0, 1.0, colour="accent", filled=True)
    label(2.6, 0.9, "the molecule and cell", "a gene sits at a place on a chromosome")

    # level 2: the organism, the set with its odd pair
    chromo(c, 1.7, 2.6, length=0.6, half_width=0.07, colour="ink")
    chromo(c, 1.95, 2.6, length=0.6, half_width=0.07, colour="ink")
    chromo(c, 2.35, 2.6, length=0.6, half_width=0.07, colour="ink")
    chromo(c, 2.6, 2.5, length=0.34, half_width=0.07, colour="ink")
    label(3.1, 2.6, "the organism", "the sex chromosomes among the set")

    # level 3: the cross
    fly(c, 1.6, 4.4, eye="red", s=0.5)
    female(c, 1.6, 3.95, s=0.5)
    c.text((2.1, 4.3), "x", pos="center", size="footnotesize", color="mutedtext")
    fly(c, 2.6, 4.4, eye="white", s=0.5)
    male(c, 2.6, 3.95, s=0.5)
    c.arrow((3.1, 4.3), (3.8, 4.3), color="muted", width=0.9)
    fly(c, 4.3, 4.4, eye="red", s=0.42)
    label(4.9, 4.3, "the cross", "read by counting a cross")

    # level 4: the population, sex ratio near one to one
    glyphs = [female, male, female, male, male, female]
    for i, g in enumerate(glyphs):
        g(c, 1.3 + 0.55 * i, 6.3, s=0.55)
    label(4.9, 6.3, "the population", "the sex ratio near one to one")

    # the unity of the four scales
    c.brace((8.0, 0.5), (8.0, 6.8), "the same idea is read at every level", math=False)
