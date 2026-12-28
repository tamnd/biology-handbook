"""G1, Chapter 9, fig:gene-order. How the double-crossover class gives the gene order. Line up a parental class and a

double-crossover class. Only one gene has swapped its allele between the two: that gene lies in the middle. Here the
genes are written in the order a, b, c, but the gene that differs is c, so c is the middle gene and the true order is
a, c, b.
"""

from _g1_09 import CODE, MUT, WILD, w  # noqa: F401
from bhb.figlib import figure


def locus(c, x, y, mut, r=0.13):
    c.circle((x, y), r, color="ink", width=1.1, fill=(MUT if mut else WILD))


@figure("g1-09-gene-order", size=(w(0.95), 3.0), aspect="equal",
        alt="Two chromosomes drawn one above the other, with three gene positions aligned in columns headed a, b and"
            " c. The upper chromosome is the parental class: all three dots are filled. The lower chromosome is a"
            " double-crossover class: the a and b dots are filled but the c dot is open. A dashed ring round the c"
            " column marks the one gene that differs between the two, with the note only the middle gene differs. An"
            " arrow points down to a single line carrying a, then c, then b, labelled true order a c b.")
def gene_order(c):
    cols = [3.0, 5.0, 7.0]
    heads = ["a", "b", "c"]
    for x, h in zip(cols, heads):
        c.text((x, 5.4), h, pos="center", size="footnotesize", math=True)
    # parental row: all mutant
    yp = 4.7
    c.segment((2.4, yp), (7.6, yp), color="ink", width=2.0)
    for x in cols:
        locus(c, x, yp, True)
    c.text((2.1, yp), "parental", pos="left", size="footnotesize", color="mutedtext")
    # double-crossover row: a and b mutant, c wild
    yd = 3.6
    c.segment((2.4, yd), (7.6, yd), color="ink", width=2.0)
    for x, mut in zip(cols, [True, True, False]):
        locus(c, x, yd, mut)
    c.text((2.1, yd), "double", pos="left", size="footnotesize", color="mutedtext")
    c.text((2.1, yd - 0.36), "crossover", pos="left", size="footnotesize", color="mutedtext")
    # highlight the differing column (c)
    c.rounded_rect(6.67, yd - 0.33, 7.33, yp + 0.33, 0.3, color="accent", width=1.2, dash="dashed")
    c.text((8.0, (yp + yd) / 2), "only the middle gene differs", pos="right", size="footnotesize", color="accent")
    # arrow and the true order
    c.segment((5.0, 3.2), (5.0, 2.5), color="muted", width=1.1, arrow="->")
    yo = 2.15
    c.segment((3.0, yo), (7.0, yo), color="ink", width=1.6)
    for x, h in zip([3.0, 5.0, 7.0], ["a", "c", "b"]):
        c.circle((x, yo), 0.12, color="ink", width=1.1, fill=WILD)
        c.text((x, yo - 0.2), h, pos="below", size="footnotesize", math=True)
    c.text((7.6, yo), "true order", pos="right", size="footnotesize")
