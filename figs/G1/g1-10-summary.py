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


@figure("g1-10-summary", size=(w(0.95), 3.2), aspect="auto",
        alt="Two panels divided by a faint vertical line. The left panel, headed one random product and marked with a"
            " cross, shows a single dark spore alone, under the words you learn only its own allele. The right panel,"
            " headed all four products, kept in order and marked with a tick, shows a column of eight spores grouped"
            " in pairs, with three notes beside it: the order shows when the alleles separated, the pattern gives the"
            " distance from the centromere, and an aberrant ratio shows an allele copied over. A line below reads: the"
            " four products of one meiosis, recovered, make meiosis itself readable.")
def summary(c):
    c.segment((5.3, 0.6), (5.3, 6.6), color="light", width=0.8)

    # left panel: one random product
    c.segment((0.9, 6.3), (1.3, 6.7), color="ink", width=1.4)
    c.segment((0.9, 6.7), (1.3, 6.3), color="ink", width=1.4)
    c.text((1.6, 6.5), "one random product", pos="right", size="footnotesize")
    c.circle((2.2, 4.2), 0.3, color="ink", width=1.0, fill="accent")
    c.text((2.6, 2.6), "you learn only", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.6, 2.2), "its own allele", pos="center", size="footnotesize", color="mutedtext")

    # right panel: all four products, kept in order
    c.segment((6.1, 6.3), (6.4, 6.0), color="ink", width=1.4)
    c.segment((6.4, 6.0), (6.9, 6.8), color="ink", width=1.4)
    c.text((7.0, 6.5), "all four products, in order", pos="right", size="footnotesize")
    spore_col(c, 6.5, 5.3, "AAaaAAaa")
    notes = ["the order shows when alleles separated",
             "the pattern gives the centromere distance",
             "an aberrant ratio shows an allele copied over"]
    for k, t in enumerate(notes):
        c.text((7.1, 4.9 - 1.1 * k), t, pos="right", size="footnotesize", color="mutedtext")

    c.text((5.3, 0.2), "the four products of one meiosis, recovered, make meiosis itself readable",
           pos="center", size="footnotesize")
