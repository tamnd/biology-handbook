"""G1, Chapter 1, fig:across-scales. The same unit of heredity seen at four scales, from the single gene up to a whole

population. What changes from scale to scale is the method used to read the unit, not the unit itself.
"""

from _g1_01 import CODE, common_flower, peloric_flower, plant, tag, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-01-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the unit, shows a single small tag"
            " and is labelled the gene, studied in the cell and molecule volumes. The next level, the organism, shows"
            " one plant carrying a set of tags, labelled its genotype. The next level, the cross, shows two parents"
            " and a tray of offspring in a roughly three to one pattern, labelled read by counting a cross. The top"
            " level, the population, shows many plants of different kinds with an arrow for selection, labelled read"
            " by selection and by pedigrees. A note on the right says the same unit is seen at every level.")
def across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.2), title, pos="right", size="footnotesize")
        c.text((x, y - 0.2), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the unit
    tag(c, 2.0, 0.9, s=0.2)
    label(3.0, 0.9, "the unit", "the gene (cell and molecule volumes)")

    # level 2: the organism and its genotype
    plant(c, 2.0, 2.0, colour="ink", filled=True, h=1.2)
    for dy in (0.12, 0.36, 1.0):
        tag(c, 2.0, 2.3 + dy, s=0.1)
    label(3.0, 2.8, "the organism", "its genotype")

    # level 3: the cross, two parents and a tray of offspring near three to one
    common_flower(c, 1.5, 4.6, s=0.22)
    peloric_flower(c, 2.5, 4.6, s=0.22)
    c.text((2.0, 4.6), "x", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((3.0, 4.6), (3.7, 4.6), color="muted", width=0.9)
    tray = [(4.3, 4.9), (4.9, 4.9), (4.3, 4.3), (4.9, 4.3)]
    for i, (x, y) in enumerate(tray):
        if i == 3:
            peloric_flower(c, x, y, s=0.16, colour="accent", filled=True)
        else:
            common_flower(c, x, y, s=0.16)
    label(5.5, 4.6, "the cross", "read by counting a cross")

    # level 4: the population, many kinds, read by selection
    pop = [(1.2, "common"), (1.9, "peloric"), (2.6, "common"), (3.3, "common"), (4.0, "peloric")]
    for x, kind in pop:
        if kind == "peloric":
            peloric_flower(c, x, 6.4, s=0.16)
        else:
            common_flower(c, x, 6.4, s=0.16)
    c.arrow((0.9, 6.02), (4.4, 6.02), color="muted", width=0.9)
    c.text((2.65, 5.98), "selection", pos="below", size="footnotesize", color="mutedtext")
    label(5.5, 6.4, "the population", "read by selection and pedigrees")

    # the unity of the four scales
    c.brace((9.9, 6.8), (9.9, 0.5), "", math=False)
    for k, line in enumerate(["the same unit", "is seen at", "every level"]):
        c.text((10.15, 4.0 - 0.36 * k), line, pos="right", size="footnotesize")
