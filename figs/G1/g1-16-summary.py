"""G1, Chapter 16, fig:summary. The chapter's turn in two panels: the eugenic claim that a trait can be bred out by
law, against what the genetics shows, that the trait is many genes, most copies are hidden, and selection is slow.
"""

from _g1_16 import CODE, bell, cross_mark, gene_token, tick_mark, two_classes, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-16-summary", size=(w(0.95), 3.2), aspect="auto",
        alt="Two panels. The left panel, headed the eugenic claim and marked with a cross, shows one large gene token"
            " with a single arrow to a human trait drawn as two clean classes, and below it a gavel, with a line that"
            " reads breed the trait out by law. The right panel, headed what the genetics shows and marked with a"
            " tick, shows three things stacked: many small gene tokens and a cloud of conditions feeding a smooth"
            " bell-shaped trait; a grid of people with one dot ringed and many shaded, labelled most copies hidden in"
            " carriers; and a line that falls very gently, labelled selection is slow. A line below reads: a fact"
            " about a gene does not tell a society what to do.")
def summary(c):
    c.segment((5.0, 0.7), (5.0, 7.0), color="light", width=0.8)

    # left panel: the eugenic claim
    cross_mark(c, 1.0, 6.7)
    c.text((1.5, 6.7), "the eugenic claim", pos="right", size="footnotesize")
    gene_token(c, 2.4, 5.6, s=0.34)
    c.arrow((2.4, 5.1), (2.4, 4.4), color="muted", width=0.9)
    two_classes(c, 2.4, 3.0, 1.2)
    # the gavel
    c.polygon([(1.7, 1.6), (2.5, 1.6), (2.5, 2.0), (1.7, 2.0)], color="ink", width=0.9, fill=tint("ink", 0.5))
    c.segment((2.1, 1.8), (3.0, 1.1), color="ink", width=1.5)
    c.segment((1.6, 0.95), (2.9, 0.95), color="ink", width=1.3)
    c.text((2.4, 0.5), "breed the trait out by law", pos="center", size="footnotesize", color="mutedtext")

    # right panel: what the genetics shows
    tick_mark(c, 6.0, 6.7)
    c.text((6.5, 6.7), "what the genetics shows", pos="right", size="footnotesize")
    for x in (6.2, 6.6, 7.0, 7.4):
        gene_token(c, x, 5.9, s=0.12)
    bell(c, 6.1, 7.5, 5.2, 0.55, color="ink", width=1.1, fill=tint("ink", 0.6))
    c.text((8.6, 5.7), "many genes, a", pos="right", size="footnotesize", color="mutedtext")
    c.text((8.6, 5.35), "smooth spread", pos="right", size="footnotesize", color="mutedtext")
    # the grid with one ringed and many shaded
    gx0, gy0 = 6.2, 3.1
    shaded = {(0, 1), (1, 3), (2, 0), (3, 2), (0, 3), (3, 0)}
    for i in range(4):
        for j in range(4):
            px, py = gx0 + i * 0.24, gy0 + j * 0.24
            if (i, j) == (2, 2):
                c.point((px, py), color="ink", r=1.9)
                c.circle((px, py), 0.09, color="ink", width=0.7)
            elif (i, j) in shaded:
                c.point((px, py), color=tint("accent", 0.2), r=1.6)
            else:
                c.point((px, py), color=tint("ink", 0.55), r=1.1)
    c.text((8.6, 3.5), "most copies", pos="right", size="footnotesize", color="mutedtext")
    c.text((8.6, 3.15), "hidden in carriers", pos="right", size="footnotesize", color="mutedtext")
    # the slow fall
    pts = [(6.1 + 1.4 * i / 20, 1.9 + 0.5 / (1 + 7 * (i / 20))) for i in range(21)]
    c.spline(pts, color="accent", width=1.3)
    c.text((8.6, 1.9), "selection is slow", pos="right", size="footnotesize", color="mutedtext")

    c.text((5.0, 0.2), "a fact about a gene does not tell a society what to do", pos="center", size="footnotesize")
