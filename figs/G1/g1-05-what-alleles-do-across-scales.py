"""G1, Chapter 5, fig:what-alleles-do-across-scales. What one allele does, seen at four scales from the molecule up to

the population. The allele makes a protein, the protein sets a mark on the cell, the mark gives the organism its
look, and the mix of alleles gives the population its groups. The allele is the same at every level.
"""

from _g1_05 import CODE, PINK, blood_cell, petal_flower, tag, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-05-what-alleles-do-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the molecule, shows a small tag and"
            " a small protein shape, labelled a protein the allele makes. The next level, the cell, shows a red blood"
            " cell carrying an antigen, labelled the mark on the cell. The next level, the organism, shows a pink"
            " snapdragon, labelled the phenotype you see. The top level, the population, shows a row of blood cells of"
            " several groups, labelled the mix of alleles. A brace on the right says the allele is the same at every"
            " level.")
def what_alleles_do_across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.22), title, pos="right", size="footnotesize")
        c.text((x, y - 0.22), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the molecule, a protein the allele makes
    tag(c, 1.7, 0.9, s=0.2)
    c.circle((2.45, 0.9), 0.16, color="ink", width=1.0, fill="accent")
    c.arrow((1.95, 0.9), (2.25, 0.9), color="muted", width=0.8)
    label(3.1, 0.9, "the molecule", "a protein the allele makes")

    # level 2: the cell, the mark the protein sets
    blood_cell(c, 2.0, 2.7, r=0.4, a=True)
    label(3.1, 2.7, "the cell", "the mark it sets on the cell")

    # level 3: the organism, the phenotype
    petal_flower(c, 2.0, 4.5, r=0.4, fill=PINK)
    label(3.1, 4.5, "the organism", "the phenotype you see")

    # level 4: the population, the mix of alleles
    cells = [dict(a=True), dict(b=True), dict(a=True, b=True), dict(), dict(a=True)]
    for k, anti in enumerate(cells):
        blood_cell(c, 1.3 + 0.75 * k, 6.4, r=0.3, **anti)
    label(5.3, 6.4, "the population", "the mix of alleles and groups")

    c.brace((8.9, 0.4), (8.9, 6.9), "the allele is the same at every level", math=False)
