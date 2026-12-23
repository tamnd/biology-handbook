"""G1, Chapter 13, fig:reciprocal-cross. The test at the heart of the chapter. For a gene on an ordinary chromosome,

a cross and its reciprocal give the same first generation, so the two agree. For a gene outside Mendel's rules, the
cross and its reciprocal disagree: the offspring follow whichever parent was the mother [@correns1909].
"""

from _g1_01 import plant  # noqa: F401
from _g1_13 import CODE, LEAF, LEAF_PALE, cross_mark, leafy_branch, tick_mark, w  # noqa: F401
from bhb.figlib import figure

TALL, SHORT = 1.2, 0.5


@figure("g1-13-reciprocal-cross", size=(w(0.95), 3.3), aspect="equal",
        alt="Two panels. The left panel, headed a gene on an ordinary chromosome, shows two reciprocal crosses of tall"
            " and short pea plants: a tall mother with a short father, and a short mother with a tall father. Both"
            " give the same first generation of tall plants. A tick marks that the two agree. The right panel, headed"
            " a gene outside Mendel's rules, shows two reciprocal crosses of a green and a white four o'clock: a green"
            " mother with a white father gives green offspring, and a white mother with a green father gives white"
            " offspring. A cross marks that the two disagree.")
def reciprocal_cross(c):
    def pea_row(x0, y, mother_tall):
        plant(c, x0, y, colour="plastid", filled=True, h=TALL if mother_tall else SHORT)
        c.text((x0 + 0.95, y + 0.4), "x", pos="center", size="footnotesize", color="mutedtext")
        plant(c, x0 + 1.9, y, colour="plastid", filled=True, h=SHORT if mother_tall else TALL)
        c.arrow((x0 + 2.7, y + 0.4), (x0 + 3.4, y + 0.4), color="muted", width=0.9)
        plant(c, x0 + 4.0, y, colour="plastid", filled=True, h=TALL)

    def foc_row(x0, y, mother_green):
        leafy_branch(c, x0, y, LEAF if mother_green else LEAF_PALE, h=1.1)
        c.text((x0 + 0.95, y + 0.5), "x", pos="center", size="footnotesize", color="mutedtext")
        leafy_branch(c, x0 + 1.9, y, LEAF_PALE if mother_green else LEAF, h=1.1)
        c.arrow((x0 + 2.7, y + 0.5), (x0 + 3.4, y + 0.5), color="muted", width=0.9)
        leafy_branch(c, x0 + 4.0, y, LEAF if mother_green else LEAF_PALE, h=1.1)

    c.text((2.6, 5.9), "a gene on an ordinary chromosome", pos="center", size="footnotesize")
    pea_row(0.5, 3.6, True)
    pea_row(0.5, 1.3, False)
    tick_mark(c, 0.6, 0.4, s=0.22)
    c.text((1.0, 0.4), "the two agree", pos="right", size="footnotesize", color="mutedtext")

    c.segment((6.2, 0.2), (6.2, 6.2), color="light", width=0.8)

    c.text((9.2, 5.9), "a gene outside Mendel's rules", pos="center", size="footnotesize")
    foc_row(7.1, 3.7, True)
    foc_row(7.1, 1.4, False)
    cross_mark(c, 7.2, 0.5, s=0.22)
    c.text((7.6, 0.5), "the two disagree", pos="right", size="footnotesize", color="mutedtext")
