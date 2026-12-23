"""G1, Chapter 10, fig:across-scales. The one idea, that all four products of a single meiosis can be recovered and
read, seen at four scales from the chromosome up to the range of life. What changes is the method, not the idea.
"""

from _g1_10 import CODE, four_spore_cluster, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-10-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the molecule and cell, shows one"
            " chromosome as a rod with a centromere dot and a gene mark some way along it, labelled a gene at a place,"
            " measured from its centromere. The next level, one meiosis, shows four spores in a cluster, labelled all"
            " four products recovered together. The next level, the cross, shows three small asci of different spore"
            " patterns with a tally beside them, labelled map distance from counts of asci. The top level, across"
            " life, shows one ordered ascus beside a loose scatter of single spores, labelled fungi show the tetrad,"
            " most organisms hide it. A brace joins the levels under the words the same meiosis, read at every level.")
def across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.2), title, pos="right", size="footnotesize")
        c.text((x, y - 0.2), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the chromosome, gene measured from the centromere
    c.rounded_rect(1.8, 0.6, 1.98, 1.5, 0.09, color="ink", width=1.0)
    c.circle((1.89, 0.78), 0.08, color="ink", width=0.8, fill="ink")
    c.circle((1.89, 1.28), 0.08, color="ink", width=0.8, fill="accent")
    label(2.4, 1.05, "the molecule and cell", "a gene measured from its centromere")

    # level 2: one meiosis, the four products
    four_spore_cluster(c, 2.0, 2.9, "AAaa", "BBbb", r=0.12, d=0.2)
    label(2.9, 2.9, "one meiosis", "all four products recovered together")

    # level 3: the cross, counts of asci
    for i, order in enumerate(["AAaa", "AaAa", "AAaa"]):
        bx = 1.5 + 0.5 * i
        for k, a in enumerate(order):
            fill = "accent" if a == "A" else "white"
            c.circle((bx, 4.9 + 0.28 - 0.18 * k), 0.08, color="ink", width=0.7, fill=fill)
    label(3.2, 4.9, "the cross", "map distance from counts of asci")

    # level 4: across life, the tetrad against single random products
    for k, a in enumerate("AAaa"):
        fill = "accent" if a == "A" else "white"
        c.circle((1.7, 6.9 + 0.3 - 0.2 * k), 0.09, color="ink", width=0.8, fill=fill)
    c.rounded_rect(1.5, 6.3, 1.9, 7.4, 0.2, color="muted", width=0.9)
    for sx, sy, a in [(2.6, 7.3, "A"), (3.0, 6.7, "a"), (3.3, 7.2, "A"), (2.8, 6.4, "a")]:
        fill = "accent" if a == "A" else "white"
        c.circle((sx, sy), 0.09, color="ink", width=0.8, fill=fill)
    label(3.6, 6.9, "across life", "fungi show the tetrad, most hide it")

    c.brace((8.4, 0.5), (8.4, 7.5), "the same meiosis, read at every level", math=False)
