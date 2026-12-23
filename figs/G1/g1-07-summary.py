"""G1, Chapter 7, fig:summary. The chapter's turn in two panels. On the left, the complementation test tells one gene

from two: two breaks in different genes complement, two breaks in one gene fail. On the right, the gene is opened up:
one cistron is a line of sites, a crossover between two sites makes a wild-type copy, and a stack of deletions places a
site to one segment. A gene is one cistron, a line of sites you can map.
"""

from _g1_07 import CODE, cross_mark, gene_bar, site_bar, tick_mark, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-07-summary", size=(w(0.95), 3.6), aspect="auto",
        alt="Two panels. The left panel, headed one gene or two, shows two chromosome copies in trans with a notch in"
            " each: on the left pair the notches are in different genes, with a tick and the word complement, two"
            " genes; on the right pair both notches are in one gene, with a cross and the words fail, one gene. The"
            " right panel, headed inside one gene, shows a long bar for one cistron with many ticks along it; below it"
            " a crossover between two sites makes a wild-type bar, and below that a stack of deletion bars places a"
            " site to one segment. A line underneath reads: a gene is one cistron, a line of sites you can map.")
def summary(c):
    c.segment((6.1, 0.9), (6.1, 7.3), color="light", width=0.8)

    # left panel: the complementation test
    c.text((0.5, 7.0), "one gene or two?", pos="right", size="footnotesize")

    # a pair in trans, notches in different genes: they complement
    gene_bar(c, 0.6, 3.4, 6.1, h=0.3, notches=(1.3,), divider=True)
    gene_bar(c, 0.6, 3.4, 5.6, h=0.3, notches=(2.7,), divider=True)
    tick_mark(c, 1.0, 4.95, s=0.14, color="ink")
    c.text((1.3, 4.95), "complement: two genes", pos="right", size="footnotesize", color="mutedtext")

    # a pair in trans, both notches in one gene: they fail
    gene_bar(c, 0.6, 3.4, 3.7, h=0.3, notches=(1.1,), divider=True)
    gene_bar(c, 0.6, 3.4, 3.2, h=0.3, notches=(1.6,), divider=True)
    cross_mark(c, 1.0, 2.55, s=0.14, color="accent")
    c.text((1.3, 2.55), "fail: one gene", pos="right", size="footnotesize", color="mutedtext")

    # right panel: inside one gene
    c.text((6.6, 7.0), "inside one gene", pos="right", size="footnotesize")

    # one cistron, a line of sites
    site_bar(c, 6.7, 11.4, 6.0, h=0.32, sites=(7.1, 7.5, 7.9, 8.4, 8.9, 9.4, 9.9, 10.4, 10.9))
    c.text((9.05, 5.5), "one cistron, a line of sites", pos="center", size="footnotesize", color="mutedtext")

    # a crossover between two sites makes a wild-type copy
    site_bar(c, 6.7, 8.8, 4.5, h=0.26, crosses=(7.2,))
    site_bar(c, 6.7, 8.8, 4.05, h=0.26, crosses=(8.2,))
    c.segment((7.4, 4.5), (8.0, 4.05), color="muted", width=0.8)
    c.segment((7.4, 4.05), (8.0, 4.5), color="muted", width=0.8)
    c.arrow((9.0, 4.28), (9.6, 4.28), color="ink", width=0.9)
    site_bar(c, 9.8, 11.4, 4.28, h=0.26)
    c.text((10.6, 3.75), "wild type", pos="center", size="footnotesize", color="mutedtext")

    # a stack of deletions places a site to one segment
    c.segment((6.7, 2.9), (11.4, 2.9), color="ink", width=1.0)
    c.segment((9.0, 2.95), (9.0, 1.7), color="light", width=0.8, dash="dashed")
    for (a, b, dy) in ((6.7, 9.3, 2.55), (8.7, 11.4, 2.25), (8.7, 9.3, 1.95)):
        c.segment((a, dy), (b, dy), color="muted", width=2.2)
    c.text((9.05, 1.5), "placed to one segment", pos="center", size="footnotesize", color="mutedtext")

    c.text((6.1, 0.4), "a gene is one cistron, a line of sites you can map", pos="center", size="footnotesize")
