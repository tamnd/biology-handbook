"""F1, Chapter 2, fig:summary. The chapter on one number: the honest cell count taken apart into unit, coefficient,
power of ten and range, beside the crossed-out false precision of 37.2 trillion.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-summary", size=(w(0.9), 1.8), aspect="equal",
        alt="The cell count written as an honest number and taken apart by call-outs. The number reads 3 times"
            " ten to the thirteenth cells, with a range of 2 to 4 times ten to the thirteenth below it. Four"
            " call-outs name the parts: the word cells is the unit; the 3 is the coefficient, one significant"
            " figure; the ten to the thirteenth is the power of ten, the order of magnitude; the bracket from 2"
            " to 4 is the honest range. A crossed-out 37.2 trillion beside it is labelled false precision.")
def summary(c):
    # the unit of the canvas is one inch; the honest number, large
    c.text((1.0, 0.0), "$3$", size="Large")
    c.text((1.42, 0.0), "$\\times\\,10^{13}$", size="Large")
    c.text((2.2, 0.0), "cells", size="large")
    # call-out: the coefficient
    c.arrow((0.72, 0.42), (0.92, 0.15), color="muted", width=0.7)
    c.text((0.55, 0.7), "\\strut coefficient:", size="footnotesize")
    c.text((0.55, 0.53), "\\strut one figure", size="footnotesize", color="mutedtext")
    # call-out: the power of ten
    c.arrow((1.75, 0.42), (1.55, 0.17), color="muted", width=0.7)
    c.text((1.95, 0.53), "\\strut power of ten: the size", size="footnotesize", color="mutedtext")
    # call-out: the unit
    c.arrow((2.2, -0.42), (2.2, -0.16), color="muted", width=0.7)
    c.text((2.2, -0.53), "\\strut unit", size="footnotesize", color="mutedtext")
    # call-out: the range, a bar from 2 to 4 with the 3 in the middle
    for x in (0.7, 1.3):
        c.segment((x, -0.35), (x, -0.21), color="accent", width=1.3)
    c.segment((0.7, -0.28), (1.3, -0.28), color="accent", width=1.3)
    c.point((1.0, -0.28), color="accent", r=2.2)
    c.text((1.0, -0.5), "\\strut range $2$ to $4 \\times 10^{13}$", size="footnotesize", color="accent")
    c.text((1.0, -0.68), "\\strut honest range", size="footnotesize", color="accent")
    # the crossed-out false precision
    c.text((3.75, 0.0), "$37.2$ trillion", size="large", color="mutedtext")
    c.segment((3.1, -0.1), (4.4, 0.1), color="ink", width=1.1)
    c.text((3.75, -0.28), "\\strut false precision", size="footnotesize")
