"""G1, Chapter 7, fig:complementation-logic. The complementation test in the trans arrangement. On the left the two

mutations lie in different genes, so each gene keeps one whole copy and the organism is normal: the mutations
complement. On the right the two mutations lie in one gene, so that gene has no whole copy and the organism is mutant:
the mutations fail to complement. One look at the offspring answers one gene or two.
"""

from _g1_07 import CODE, cross_mark, gene_bar, tick_mark, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-07-complementation-logic", size=(w(0.92), 3.0), aspect="auto",
        alt="Two columns, each showing two chromosome copies drawn as long bars, one above the other, with two gene"
            " regions marked along them, gene one on the left and gene two on the right. A broken gene is drawn as a"
            " bar with a notch; a whole gene is smooth. The left column is headed two different genes: the upper bar"
            " has a notch in gene one and a smooth gene two, the lower bar has a smooth gene one and a notch in gene"
            " two. Below, a tick and the word normal, because each gene has at least one smooth copy. The right column"
            " is headed one gene: both bars have a notch in gene one, at two different places, and both have a smooth"
            " gene two. Below, a cross and the word mutant, because gene one has no smooth copy left. A caption strip"
            " reads trans arrangement.")
def complementation_logic(c):
    c.text((2.7, 6.75), "two different genes", pos="center", size="footnotesize")
    c.text((8.9, 6.75), "one gene", pos="center", size="footnotesize")

    gene_bar(c, 0.4, 5.0, 5.4, notches=(1.4,), labels=("gene 1", "gene 2"))
    gene_bar(c, 0.4, 5.0, 4.4, notches=(3.9,))
    gene_bar(c, 6.6, 11.2, 5.4, notches=(7.4,), labels=("gene 1", "gene 2"))
    gene_bar(c, 6.6, 11.2, 4.4, notches=(8.2,))

    tick_mark(c, 1.9, 3.5, s=0.2, color="ink")
    c.text((2.3, 3.5), "normal", pos="right", size="footnotesize")
    c.text((2.7, 2.95), "each gene keeps a whole copy", pos="center", size="footnotesize", color="mutedtext")

    cross_mark(c, 8.1, 3.5, s=0.2, color="ink")
    c.text((8.5, 3.5), "mutant", pos="right", size="footnotesize")
    c.text((8.9, 2.95), "gene 1 has no whole copy", pos="center", size="footnotesize", color="mutedtext")

    c.rounded_rect(0.4, 1.5, 11.2, 2.45, 0.1, color="light", width=0.9)
    c.text((5.8, 1.97), "trans arrangement", pos="center", size="footnotesize", color="mutedtext")
