"""G1, Chapter 8, fig:coupling-repulsion. The same dihybrid genotype drawn two ways: coupling, with the two
dominant alleles on one chromosome, and repulsion, with one dominant on each.
"""

from _g1_08 import CODE, allele, chromo, w  # noqa: F401
from bhb.figlib import figure


def pair(c, x, top_pair, bottom_pair):
    """A pair of homologous chromosomes at centre x, each with an upper and a lower allele. Each entry is
    (letter, filled)."""
    (lt, lf), (rt, rf) = top_pair
    (lb, lbf), (rb, rbf) = bottom_pair
    chromo(c, x - 0.45, 3.5, length=1.6, half_width=0.11, colour="ink")
    chromo(c, x + 0.45, 3.5, length=1.6, half_width=0.11, colour="ink")
    allele(c, x - 0.45, 3.9, lt, filled=lf)
    allele(c, x - 0.45, 3.1, lb, filled=lbf)
    allele(c, x + 0.45, 3.9, rt, filled=rf)
    allele(c, x + 0.45, 3.1, rb, filled=rbf)


@figure("g1-08-coupling-repulsion", size=(w(0.9), 2.9), aspect="equal",
        alt="Two pairs of chromosomes, side by side. On the left, headed coupling, one chromosome carries two filled"
            " dots marked P at the top and L below, and its partner carries two open dots marked p and l. A note"
            " reads two dominants together. On the right, headed repulsion, one chromosome carries a filled dot P"
            " above an open dot l, and its partner carries an open dot p above a filled dot L. A note reads one"
            " dominant on each. Below both, a line reads: same genotype P p L l, two different arrangements.")
def coupling_repulsion(c):
    # left: coupling
    c.text((2.3, 4.85), "coupling", pos="center", size="footnotesize")
    pair(c, 2.3, (("P", True), ("p", False)), (("L", True), ("l", False)))
    c.text((2.3, 2.2), "two dominants together", pos="center", size="footnotesize", color="mutedtext")

    c.segment((5.1, 2.1), (5.1, 5.0), color="light", width=0.8)

    # right: repulsion
    c.text((7.9, 4.85), "repulsion", pos="center", size="footnotesize")
    pair(c, 7.9, (("P", True), ("p", False)), (("l", False), ("L", True)))
    c.text((7.9, 2.2), "one dominant on each", pos="center", size="footnotesize", color="mutedtext")

    c.text((5.1, 1.5), "same genotype P p L l, two different arrangements", pos="center",
           size="footnotesize", color="mutedtext")
