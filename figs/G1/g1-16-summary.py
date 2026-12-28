"""G1, Chapter 16, fig:summary. The chapter's turn in two panels: the eugenic claim that a trait can be bred out by
law, against what the genetics shows, that the trait is many genes, most copies are hidden, and selection is slow.
"""

from _g1_16 import CODE, bell, cloud, cross_mark, dot_grid, gavel, gene_token, tick_mark, two_classes, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-16-summary", size=(w(0.95), 3.5), aspect="equal",
        alt="Two panels. The left panel, headed the eugenic claim and marked with a cross, shows one large gene token"
            " with a single arrow to a human trait drawn as two clean classes, and below it a gavel, with a line that"
            " reads breed the trait out by law. The right panel, headed what the genetics shows and marked with a"
            " tick, shows three things stacked: many small gene tokens and a cloud of conditions feeding a smooth"
            " bell-shaped trait; a grid of people with one dot ringed and many shaded, labelled most copies hidden in"
            " carriers; and a line that falls very gently, labelled selection is slow. A line below reads: a fact"
            " about a gene does not tell a society what to do.")
def summary(c):
    c.segment((3.8, 0.9), (3.8, 7.0), color="light", width=0.8)

    # left panel: the eugenic claim
    cross_mark(c, 0.2, 6.7)
    c.text((0.65, 6.7), "the eugenic claim", pos="right", size="footnotesize")
    gene_token(c, 1.7, 5.8, s=0.36)
    c.arrow((1.7, 5.4), (1.7, 4.8), color="muted", width=0.9)
    two_classes(c, 1.7, 3.4, 1.25)
    gavel(c, 1.75, 2.35, s=1.3)
    c.text((1.7, 1.45), "breed the trait", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.7, 1.05), "out by law", pos="center", size="footnotesize", color="mutedtext")

    # right panel: what the genetics shows
    tick_mark(c, 4.5, 6.7)
    c.text((4.95, 6.7), "what the genetics shows", pos="right", size="footnotesize")
    for x in (4.5, 4.85, 5.2, 5.55):
        gene_token(c, x, 5.95, s=0.14)
    cloud(c, 6.4, 5.95, 0.42, 0.2)
    for x, xt in ((4.85, 5.35), (5.4, 5.5), (6.25, 5.75)):
        c.arrow((x, 5.78), (xt, 5.38), color="muted", width=0.6)
    bell(c, 4.4, 6.7, 4.5, 0.8, color="ink", width=1.1, fill=tint("ink", 0.6))
    c.text((7.4, 5.4), "many genes, a", pos="right", size="footnotesize", color="mutedtext")
    c.text((7.4, 5.0), "smooth spread", pos="right", size="footnotesize", color="mutedtext")
    # the grid with one ringed and many shaded
    dot_grid(c, 5.55, 3.3, n=5, cell=0.26, ring=(2, 2), shaded=[(0, 1), (1, 4), (2, 0), (4, 3), (3, 1), (0, 3), (4, 0)])
    c.text((7.4, 3.5), "most copies", pos="right", size="footnotesize", color="mutedtext")
    c.text((7.4, 3.1), "hidden in carriers", pos="right", size="footnotesize", color="mutedtext")
    # the slow fall
    c.path([(4.5, 2.25), (4.5, 1.05), (6.7, 1.05)], color="muted", width=0.9)
    pts = [(4.55 + 2.1 * i / 20, 1.5 + 0.45 * (1 - i / 20) ** 1.3) for i in range(21)]
    c.spline(pts, color="accent", width=1.3)
    c.text((7.4, 1.6), "selection is slow", pos="right", size="footnotesize", color="mutedtext")

    c.text((4.9, 0.4), "a fact about a gene does not tell a society what to do", pos="center", size="footnotesize")
