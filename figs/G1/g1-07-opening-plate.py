"""G1, Chapter 7, fig:opening-plate. One gene or two, in one cross. Two pure-breeding white-flowered mutants are

crossed. If the offspring are coloured, each parent supplied the gene the other lacked, so the two mutations are in
different genes and they complement. If the offspring are white, neither could supply a whole gene, so the two
mutations are in one gene and they fail to complement.
"""

from _g1_07 import COLOURED, WHITE, CODE, cross_mark, flower, tick_mark, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-07-opening-plate", size=(w(1), 2.9), aspect="equal",
        alt="Two pure-breeding white-flowered plants at the top, mutant one on the left and mutant two on the right,"
            " with a cross sign between them. A line runs down to two possible first generations, each in its own box."
            " In the left box every flower is red, under the words they complement: two genes. In the right box every"
            " flower is white, under the words they fail to complement: one gene. A question mark sits above the"
            " cross.")
def opening_plate(c):
    flower(c, 3.0, 5.4, r=0.4, fill=WHITE)
    flower(c, 6.0, 5.4, r=0.4, fill=WHITE)
    c.text((4.5, 5.4), "x", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.5, 6.1), "?", pos="center", size="small")
    c.text((3.0, 4.7), "mutant 1", pos="center", size="footnotesize", color="mutedtext")
    c.text((6.0, 4.7), "mutant 2", pos="center", size="footnotesize", color="mutedtext")

    c.segment((4.5, 4.5), (4.5, 4.05), color="muted", width=0.9)
    c.segment((2.4, 4.05), (6.6, 4.05), color="muted", width=0.9)
    c.segment((2.4, 4.05), (2.4, 3.55), color="muted", width=0.9)
    c.segment((6.6, 4.05), (6.6, 3.55), color="muted", width=0.9)

    c.rounded_rect(0.5, 1.25, 4.3, 3.55, 0.2, color="ink", width=1.0)
    for x in (1.35, 2.4, 3.45):
        flower(c, x, 2.5, r=0.33, fill=COLOURED)
    tick_mark(c, 1.0, 0.75, s=0.18, color="ink")
    c.text((1.35, 0.72), "complement: two genes", pos="right", size="footnotesize")

    c.rounded_rect(4.7, 1.25, 8.5, 3.55, 0.2, color="ink", width=1.0)
    for x in (5.55, 6.6, 7.65):
        flower(c, x, 2.5, r=0.33, fill=WHITE)
    cross_mark(c, 5.2, 0.75, s=0.18, color="ink")
    c.text((5.55, 0.72), "fail to complement: one gene", pos="right", size="footnotesize")
