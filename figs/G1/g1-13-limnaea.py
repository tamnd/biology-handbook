"""G1, Chapter 13, fig:limnaea. The coiling of the pond snail follows the mother's genotype, one generation behind.

A left-coiling mother crossed with a right-coiling father gives a first generation that all coil to the left, like
the mother, although their genotype is D d. Their own young all coil to the right, because the first-generation
mother was D d and D is dominant [@boycott1930; @sturtevant1923].
"""

from _g1_13 import CODE, snail, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-13-limnaea", size=(w(1), 3.6), aspect="equal",
        alt="A snail cross drawn over three rows. In the top row a left-coiling mother snail, genotype d d, is crossed"
            " with a right-coiling father, genotype D D. The middle row is the first generation: all snails are"
            " genotype D d, but every shell coils to the left, matching the mother. The bottom row is the second"
            " generation from a first-generation snail breeding: the genotypes are one D D, two D d and one d d, but"
            " every shell coils to the right, because the first-generation mother was D d. A note reads: the coiling"
            " follows the mother's genotype, one generation behind.")
def limnaea(c):
    top, mid, bot = 8.1, 5.0, 2.0
    s = 0.42
    # parents
    snail(c, 2.6, top, s=s, left=True, fill="white")
    c.text((2.6, top - 2.1), "d d", pos="below", size="footnotesize", math=True)
    c.text((5.5, top - 0.5), "x", pos="center", size="footnotesize", color="mutedtext")
    snail(c, 8.4, top, s=s, left=False, fill="white")
    c.text((8.4, top - 2.1), "D D", pos="below", size="footnotesize", math=True)
    c.arrow((5.5, top - 2.5), (5.5, mid + 1.2), color="muted", width=1.0)
    c.text((6.0, (top - 2.5 + mid + 1.2) / 2), "first generation", pos="right", size="footnotesize",
           color="mutedtext")
    # first generation, all left-coiling, genotype D d
    for x in (3.0, 5.5, 8.0):
        snail(c, x, mid, s=s, left=True, fill="white")
    c.text((5.5, mid - 2.1), "all D d, all coil left (like the mother)", pos="below", size="footnotesize")
    c.arrow((5.5, mid - 2.5), (5.5, bot + 1.2), color="muted", width=1.0)
    c.text((6.0, (mid - 2.5 + bot + 1.2) / 2), "second generation", pos="right", size="footnotesize",
           color="mutedtext")
    # second generation, all right-coiling
    for x in (2.2, 4.4, 6.6, 8.8):
        snail(c, x, bot, s=s, left=False, fill="white")
    c.text((5.5, bot - 2.1), "1 D D : 2 D d : 1 d d, all coil right", pos="below", size="footnotesize")
    c.text((5.5, bot - 2.55), "(the coiling follows the mother's genotype, one generation behind)",
           pos="below", size="footnotesize", color="mutedtext")
