"""G1, Chapter 10, fig:summary. The chapter's turn in two panels. A single random product of meiosis tells you only
its own allele. All four products of one meiosis, kept together in an ascus, tell you when the alleles separated, how
far a gene lies from its centromere, whether two genes are linked, and whether an allele was copied over.
"""

from _g1_10 import CODE, w  # noqa: F401
from bhb.figlib import figure


def spore_col(c, x, y0, order, r=0.17, gap=0.42):
    for i, a in enumerate(order):
        fill = "accent" if a == "A" else "white"
        c.circle((x, y0 - gap * i), r, color="ink", width=0.9, fill=fill)


@figure("g1-10-summary", size=(w(0.95), 3.2), aspect="equal",
        alt="Two panels contrasting two ways of reading a meiosis. The left panel, headed one random product"
            " and marked with a cross, shows a single spore with one allele, above the words you learn only its"
            " own allele. The right panel, headed all four products, in order, and marked with a tick, shows a"
            " file of spores with their alleles in order, with three notes beside it: the order shows when"
            " alleles separated, the pattern gives the centromere distance, and an aberrant ratio shows an"
            " allele copied over. A line of text below reads: the four products of one meiosis, recovered, make"
            " meiosis itself readable.")
def summary(c):
    c.segment((4.6, 2.2), (4.6, 6.7), color="light", width=0.8)

    # left panel: one random product
    c.segment((0.2, 6.35), (0.5, 6.65), color="ink", width=1.4)
    c.segment((0.2, 6.65), (0.5, 6.35), color="ink", width=1.4)
    c.text((0.7, 6.5), "one random product", pos="right", size="footnotesize")
    c.circle((2.2, 4.6), 0.3, color="ink", width=1.0, fill="accent")
    c.text((2.2, 3.7), "you learn only", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.2, 3.3), "its own allele", pos="center", size="footnotesize", color="mutedtext")

    # right panel: all four products, kept in order
    c.segment((4.95, 6.5), (5.1, 6.35), color="ink", width=1.4)
    c.segment((5.1, 6.35), (5.35, 6.7), color="ink", width=1.4)
    c.text((5.6, 6.5), "all four products, in order", pos="right", size="footnotesize")
    spore_col(c, 5.15, 5.6, "AAaaAAaa")
    notes = ["the order shows when alleles separated",
             "the pattern gives the centromere distance",
             "an aberrant ratio shows an allele copied over"]
    for k, t in enumerate(notes):
        c.text((5.6, 5.2 - 1.07 * k), t, pos="right", size="footnotesize", color="mutedtext")

    c.text((5.3, 1.6), "the four products of one meiosis, recovered, make meiosis itself readable",
           pos="center", size="footnotesize")
