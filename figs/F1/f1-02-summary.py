"""F1, Chapter 2, fig:summary. The chapter on one number: the honest cell count taken apart into unit, coefficient,
power of ten and range, beside the crossed-out false precision of 37.2 trillion.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-summary", size=(w(0.9), 3.0), aspect="auto",
        alt="The honest cell count written large as 3 times ten to the thirteen cells, with the range 2 to 4 times"
            " ten to the thirteen below it. Four call-outs name the parts: the coefficient 3 is one significant"
            " figure, the power of ten gives the size, the word cells is the unit, and the bracket from 2 to 4 is"
            " the honest range. Beside it a crossed-out 37.2 trillion is labelled false precision.")
def summary(c):
    # the honest number, large
    c.text((1.4, 2.4), "$3$", pos="center", size="Large", color="ink")
    c.text((2.1, 2.4), "$\\times\\,10^{13}$", pos="center", size="Large", color="ink")
    c.text((3.5, 2.4), "cells", pos="center", size="large", color="ink")
    # the range below
    c.text((2.3, 1.7), "range $2$ to $4 \\times 10^{13}$", pos="center", size="small", color="accent")
    # call-out: the coefficient
    c.arrow((1.4, 0.9), (1.4, 2.15), color="muted", width=0.6)
    c.text((1.4, 0.7), "coefficient:", pos="center", size="footnotesize")
    c.text((1.4, 0.4), "one figure", pos="center", size="footnotesize", color="muted")
    # call-out: the power of ten
    c.arrow((2.3, 3.1), (2.3, 2.65), color="muted", width=0.6)
    c.text((2.3, 3.3), "power of ten: the size", pos="center", size="footnotesize", color="muted")
    # call-out: the unit
    c.arrow((3.5, 1.9), (3.5, 2.15), color="muted", width=0.6)
    c.text((3.5, 1.7), "unit", pos="center", size="footnotesize", color="muted")
    # call-out: the range
    c.arrow((0.3, 1.5), (1.0, 1.7), color="accent", width=0.6)
    c.text((0.2, 1.3), "honest range", pos="center", size="footnotesize", color="accent")
    # the crossed-out false precision
    c.text((6.4, 2.4), "$37.2$ trillion", pos="center", size="large", color="muted")
    c.segment((5.45, 2.4), (7.35, 2.4), color="ink", width=0.9)
    c.text((6.4, 1.8), "false precision", pos="center", size="footnotesize", color="ink")
