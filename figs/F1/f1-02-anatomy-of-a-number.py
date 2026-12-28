"""F1, Chapter 2, fig:anatomy-of-a-number. A number in scientific notation taken apart: the coefficient and the power
of ten.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-anatomy-of-a-number", size=(w(0.75), 1.5), aspect="equal",
        alt="The number three times ten to the thirteenth drawn large and taken apart by two braces. A brace"
            " under the 3 is labelled the coefficient: the digits we trust. A brace under the ten to the"
            " thirteenth is labelled the power of ten: how large the number is, its order of magnitude. An arrow"
            " points to the exponent 13 and names it the order of magnitude.")
def anatomy(c):
    # the unit of the canvas is one inch
    a, b = 0.5, 2.0            # the middle of the two parts
    c.text((a, 0.0), "$3$", size="Large")
    c.text(((a + b) / 2 - 0.05, 0.0), "$\\times$", size="large", color="muted")
    c.text((b, 0.0), "$10^{13}$", size="Large")
    # the coefficient, and the power of ten
    for x, half, name, job in ((a, 0.16, "coefficient:", "digits we trust"), (b, 0.3, "power of ten:", "the size")):
        c.brace((x + half, -0.17), (x - half, -0.17), "", color="muted")
        c.text((x, -0.4), "\\strut " + name, size="footnotesize")
        c.text((x, -0.57), "\\strut " + job, size="footnotesize", color="mutedtext")
    # the exponent
    c.arrow((b + 0.6, 0.38), (b + 0.27, 0.13), color="accent", width=0.8)
    c.text((b + 0.65, 0.5), "\\strut order of", pos="right", size="footnotesize", color="accent", gap=0)
    c.text((b + 0.65, 0.33), "\\strut magnitude", pos="right", size="footnotesize", color="accent", gap=0)
