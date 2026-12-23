"""F1, Chapter 2, fig:anatomy-of-a-number. A number in scientific notation taken apart: the coefficient and the power
of ten.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-anatomy-of-a-number", size=(w(0.75), 2.4), aspect="auto",
        alt="The number 3 times ten to the thirteen taken apart. A brace under the 3 marks it as the coefficient, the"
            " digits we trust. A brace under ten to the thirteen marks it as the power of ten, which gives the size."
            " An arrow points to the exponent 13, named the order of magnitude.")
def anatomy(c):
    c.text((0.0, 0.0), "$3$", pos="center", size="Large", color="ink")
    c.text((0.9, 0.0), "$\\times$", pos="center", size="large", color="muted")
    c.text((2.1, 0.0), "$10^{13}$", pos="center", size="Large", color="ink")
    # the coefficient
    c.brace((0.35, -0.45), (-0.35, -0.45), "", color="muted")
    c.text((0.0, -0.95), "coefficient:", pos="center", size="footnotesize")
    c.text((0.0, -1.35), "digits we trust", pos="center", size="footnotesize", color="muted")
    # the power of ten
    c.brace((2.75, -0.45), (1.45, -0.45), "", color="muted")
    c.text((2.1, -0.95), "power of ten:", pos="center", size="footnotesize")
    c.text((2.1, -1.35), "the size", pos="center", size="footnotesize", color="muted")
    # the exponent
    c.arrow((3.4, 1.1), (2.55, 0.55), color="accent", width=0.8)
    c.text((3.45, 1.15), "order of", pos="above", size="footnotesize", color="accent")
    c.text((3.45, 0.85), "magnitude", pos="right", size="footnotesize", color="accent")
