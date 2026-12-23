"""G1, Chapter 11, fig:across-scales. One mutation seen at four scales from the molecule up to the population: a
letter changes, the gene gains a new allele (forward more easily than reverse), the organism may show a new
phenotype, and the population gains variation. The change is the same event at every level.
"""

from _g1_11 import CODE, dna_row, primrose, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-11-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the molecule, shows a short DNA"
            " ladder with one rung a different colour, labelled one letter changes. The next level, the gene, shows a"
            " bar for a gene with a mark on it and two arrows, a long one labelled forward and a short one labelled"
            " reverse, pointing to a new allele. The next level, the organism, shows a plant that differs from its"
            " neighbours, labelled a new phenotype. The top level, the population, shows a row of organisms with a few"
            " marked, labelled the store of variation. A brace on the right says the same change, read at four"
            " scales.")
def across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.24), title, pos="right", size="footnotesize")
        c.text((x, y - 0.24), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the molecule, one letter changes
    dna_row(c, 1.3, 0.9, ["A", "C", "G", "T"], changed=2)
    label(3.4, 0.9, "the molecule", "one letter changes")

    # level 2: the gene gains a new allele
    c.polygon([(1.1, 2.55), (2.6, 2.55), (2.6, 2.85), (1.1, 2.85)], fill="white", color="ink", width=1.0)
    c.segment((2.1, 2.55), (2.1, 2.85), color="accent", width=1.4)
    c.arrow((2.8, 2.7), (3.3, 2.7), color="ink", width=1.0)
    c.arrow((3.3, 2.5), (2.8, 2.5), color="muted", width=0.8)
    c.text((2.9, 2.95), "forward", pos="right", size="footnotesize", color="mutedtext")
    c.text((2.9, 2.28), "reverse", pos="right", size="footnotesize", color="mutedtext")
    label(4.6, 2.7, "the gene", "a new allele")

    # level 3: the organism shows a new phenotype
    primrose(c, 1.5, 4.0, s=0.9, colour="muted")
    primrose(c, 2.3, 4.0, s=1.1, colour="accent", big=True)
    label(3.4, 4.5, "the organism", "a new phenotype")

    # level 4: the population gains variation
    marked = [False, False, True, False, True, False]
    for k, m in enumerate(marked):
        primrose(c, 1.2 + 0.6 * k, 6.1, s=0.55, colour="accent" if m else "muted", big=m)
    label(5.3, 6.5, "the population", "the store of variation")

    c.brace((8.9, 0.4), (8.9, 6.9), "the same change, read at four scales", math=False)
