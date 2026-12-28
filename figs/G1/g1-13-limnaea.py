"""G1, Chapter 13, fig:limnaea. The coiling of the pond snail follows the mother's genotype, one generation behind.

A left-coiling mother crossed with a right-coiling father gives a first generation that all coil to the left, like
the mother, although their genotype is D d. Their own young all coil to the right, because the first-generation
mother was D d and D is dominant [@boycott1930; @sturtevant1923].
"""

from _g1_13 import CODE, snail, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-13-limnaea", size=(w(1), 3.6), aspect="equal",
        alt="A snail cross drawn over three rows, each shell held point up; a left-coiling shell opens on the"
            " left and a right-coiling one on the right. In the top row a left-coiling mother snail, genotype d"
            " d, is crossed with a right-coiling father, genotype D D. The middle row is the first generation:"
            " all snails are genotype D d, but every shell coils to the left, matching the mother. The bottom"
            " row is the second generation from a first-generation snail breeding: the genotypes are one D D,"
            " two D d and one d d, but every shell coils to the right, because the first-generation mother was D"
            " d. A line below reads: the coiling follows the mother's genotype, one generation behind.")
def limnaea(c):
    top, mid, bot = 6.7, 4.2, 1.7
    s, xm = 0.72, 5.2

    def row(y, xs, genotypes, left):
        for x, genotype in zip(xs, genotypes):
            snail(c, x, y, s=s, left=left)
            c.text((x, y - 0.8), genotype, pos="below", size="footnotesize", math=True)

    # the parents
    row(top, (xm - 1.4,), ("dd",), True)
    row(top, (xm + 1.4,), ("DD",), False)
    c.text((xm - 1.4, top + 0.75), "mother", pos="above", size="footnotesize", color="mutedtext")
    c.text((xm + 1.4, top + 0.75), "father", pos="above", size="footnotesize", color="mutedtext")
    c.text((xm, top), "x", pos="center", size="footnotesize", color="mutedtext")

    # the first generation, all left-coiling, genotype Dd
    c.arrow((xm, top - 0.75), (xm, mid + 0.9), color="muted", width=1.0)
    c.text((-0.1, mid + 0.25), "first generation,", pos="right", size="footnotesize", color="mutedtext")
    c.text((-0.1, mid - 0.15), "all young Dd", pos="right", size="footnotesize", color="mutedtext")
    row(mid, (xm - 1.9, xm, xm + 1.9), ("Dd", "Dd", "Dd"), True)
    c.text((8.7, mid + 0.25), "all coil left,", pos="right", size="footnotesize")
    c.text((8.7, mid - 0.15), "like the mother", pos="right", size="footnotesize")

    # the second generation, all right-coiling
    c.arrow((xm, mid - 1.25), (xm, bot + 0.9), color="muted", width=1.0)
    c.text((-0.1, bot + 0.25), "second generation,", pos="right", size="footnotesize", color="mutedtext")
    c.text((-0.1, bot - 0.15), "1 : 2 : 1", pos="right", size="footnotesize", color="mutedtext")
    row(bot, (xm - 2.25, xm - 0.75, xm + 0.75, xm + 2.25), ("DD", "Dd", "Dd", "dd"), False)
    c.text((8.7, bot + 0.45), "all coil right,", pos="right", size="footnotesize")
    c.text((8.7, bot + 0.05), "because their", pos="right", size="footnotesize")
    c.text((8.7, bot - 0.35), "mother was Dd", pos="right", size="footnotesize")
    c.text((5.6, 0.15), "the coiling follows the mother's genotype, one generation behind",
           pos="below", size="footnotesize", color="mutedtext")
