"""G1, Chapter 8, fig:across-scales. The one idea of linkage seen at four scales, from the crossover in a thread of
DNA up to the slow loosening of two genes across a whole population. What changes is the method used to read it.
"""

from _g1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-08-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the molecule, shows two threads"
            " crossing and rejoining at one point, labelled a crossover breaks and rejoins the chromosome. The next"
            " level, the chromosome, shows a rod with several marked dots in a row and a short ruler beside it,"
            " labelled genes in a line, spaced in map units. The next level, the cross, shows two tall bars and two"
            " short bars, labelled recombinants counted in a test cross. The top level, the population, shows a long"
            " chromosome with two dots that start together and, in a lower copy, have drifted onto separate blocks,"
            " labelled linkage loosens over generations. A note on the right says the same idea is read at every"
            " level.")
def across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.2), title, pos="right", size="footnotesize")
        c.text((x, y - 0.2), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the molecule, a crossover
    c.segment((1.4, 0.7), (2.6, 1.1), color="ink", width=1.2)
    c.segment((1.4, 1.1), (2.6, 0.7), color="accent", width=1.2)
    label(3.1, 0.9, "the molecule", "a crossover breaks and rejoins")

    # level 2: the chromosome, genes in a line with a ruler
    c.rounded_rect(1.3, 2.5 - 0.1, 2.7, 2.5 + 0.1, 0.1, color="ink", width=1.0, fill="white")
    for x in (1.6, 1.95, 2.3, 2.55):
        c.circle((x, 2.5), 0.045, color="ink", width=0.6, fill="ink")
    c.segment((1.3, 2.15), (2.7, 2.15), color="muted", width=0.9)
    for x in (1.3, 1.65, 2.0, 2.35, 2.7):
        c.segment((x, 2.15), (x, 2.24), color="muted", width=0.7)
    label(3.1, 2.5, "the chromosome", "genes in a line, spaced in map units")

    # level 3: the cross, a small bar chart
    for x, h in ((1.4, 0.7), (1.75, 0.68)):
        c.rounded_rect(x - 0.1, 4.0, x + 0.1, 4.0 + h, 0.0, color="ink", width=0.8, fill="light")
    for x, h in ((2.25, 0.2), (2.6, 0.18)):
        c.rounded_rect(x - 0.1, 4.0, x + 0.1, 4.0 + h, 0.0, color="ink", width=0.8, fill="accent")
    label(3.1, 4.3, "the cross", "recombinants counted in a test cross")

    # level 4: the population, two genes drifting apart over generations
    c.rounded_rect(1.3, 6.3 - 0.09, 2.9, 6.3 + 0.09, 0.09, color="ink", width=0.9, fill="white")
    c.circle((1.6, 6.3), 0.05, color="ink", width=0.6, fill="ink")
    c.circle((1.75, 6.3), 0.05, color="accent", width=0.6, fill="accent")
    c.rounded_rect(1.3, 5.9 - 0.09, 2.9, 5.9 + 0.09, 0.09, color="ink", width=0.9, fill="white")
    c.circle((1.55, 5.9), 0.05, color="ink", width=0.6, fill="ink")
    c.circle((2.5, 5.9), 0.05, color="accent", width=0.6, fill="accent")
    c.arrow((3.0, 6.3), (3.0, 5.95), color="muted", width=0.8)
    label(3.3, 6.1, "the population", "linkage loosens over generations")

    c.brace((8.9, 0.5), (8.9, 6.8), "the same idea is read at every level", math=False)
