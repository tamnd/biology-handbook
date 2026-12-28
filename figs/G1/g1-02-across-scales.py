"""G1, Chapter 2, fig:across-scales. The same factor seen at four scales, from one allele up to a whole population.

What changes from scale to scale is the way the factor is read, not the factor itself.
"""

from _g1_02 import CODE, allele_pair, plant, seed, tag, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-02-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the unit, shows one small tag"
            " marked R, labelled the allele, one factor, studied in the gene volume. The next level, the"
            " organism, shows one pea plant with a pair of tags R r, labelled its genotype. The next level, the"
            " cross, shows two R r parents and an arrow to a tray of four seeds, three round and one wrinkled,"
            " labelled read by counting, three to one. The top level, the population, shows a row of eight"
            " seeds, six round and two wrinkled, labelled read as ratios. A note on the right says the same"
            " factor is seen at every level.")
def across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.2), title, pos="right", size="footnotesize")
        c.text((x, y - 0.2), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the unit, one allele
    tag(c, 2.0, 0.9, "R", s=0.2)
    label(3.0, 0.9, "the unit", "the allele, one factor (gene volume)")

    # level 2: the organism and its genotype
    plant(c, 2.0, 2.0, h=0.8, colour="ink")
    allele_pair(c, 2.0, 3.05, "R", "r", s=0.19)
    label(3.0, 2.6, "the organism", "its genotype R r")

    # level 3: the cross, two heterozygous parents and a tray near three to one
    allele_pair(c, 1.3, 4.6, "R", "r", s=0.19)
    allele_pair(c, 2.7, 4.6, "R", "r", s=0.19)
    c.text((2.0, 4.6), "x", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((3.35, 4.6), (4.0, 4.6), color="muted", width=0.9)
    tray = [(4.4, 4.9, "round"), (5.0, 4.9, "round"), (4.4, 4.3, "round"), (5.0, 4.3, "wrinkled")]
    for x, y, kind in tray:
        seed(c, x, y, kind=kind, r=0.16, fill="white")
    label(5.6, 4.6, "the cross", "read by counting (3 : 1)")

    # level 4: the population, many seeds read as a ratio
    pop = ["round", "round", "wrinkled", "round", "round", "round", "wrinkled", "round"]
    for i, kind in enumerate(pop):
        seed(c, 1.3 + 0.42 * i, 6.4, kind=kind, r=0.15, fill="white")
    label(5.6, 6.4, "the population", "read as ratios")

    # the unity of the four scales
    c.brace((9.6, 6.8), (9.6, 0.5), "", math=False)
    for k, line in enumerate(["the same factor", "is seen at", "every level"]):
        c.text((9.85, 4.0 - 0.36 * k), line, pos="right", size="footnotesize")
