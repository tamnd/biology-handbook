"""F3, Chapter 9, fig:addition. Water adds across a double bond in two steps."""

from _f3_09 import CODE, double_bond, lone_pair, proton, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A two-step addition of water across a double bond, drawn left to right. On the left, a carbon-to-carbon"
       " double bond; a proton written H plus sits below it. A curved arrow runs from the double bond to the proton."
       " In the middle, the product of the first step: one carbon now carries the new hydrogen, the other is a flat"
       " carbon with a plus charge, a carbocation; a water molecule with a lone pair approaches it, and a curved"
       " arrow runs from the water oxygen to the positive carbon. On the right, after a quick loss of a proton, the"
       " product: the two carbons joined by a single bond, one carrying the added hydrogen and the other carrying a"
       " new O H group. A note reads the double bond takes a proton, then a water oxygen adds to the carbocation.")


@figure("f3-09-addition", size=(w(1), 3.0), aspect="auto", alt=ALT)
def addition(c):
    y = 1.95
    # step 1: the double bond takes a proton
    c.label((0.75, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (0.9, y), (1.4, y), color="ink", width=0.9)
    c.label((1.55, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    proton(c, 1.15, y - 0.55)
    push(c, (1.15, y - 0.12), (1.0, y - 0.3), (1.12, y - 0.42))
    c.arrow((2.1, y), (2.8, y), color="ink", width=0.9)

    # middle: the carbocation with water approaching
    c.label((3.25, y), r"\mathrm{H_3C\!-\!C^+}", pos="center", size="small", color="accent")
    c.text((3.4, y - 0.45), "carbocation", pos="center", size="footnotesize", color="accent")
    c.label((4.4, y + 0.55), r"\mathrm{H_2O}", pos="center", size="footnotesize", color="ink")
    lone_pair(c, (4.4, y + 0.73), 90, dist=0.12, color="ink")
    push(c, (4.25, y + 0.45), (4.0, y + 0.3), (3.75, y + 0.12))
    c.arrow((5.2, y), (5.9, y), color="ink", width=0.9)

    # right: the alcohol product
    c.label((6.5, y), r"\mathrm{H_3C\!-\!CH}", pos="center", size="small", color="accent")
    c.label((6.65, y + 0.42), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    c.text((6.6, y - 0.45), "an alcohol", pos="center", size="footnotesize", color="accent")

    # note
    c.text((3.4, 0.78), "the double bond takes a proton,", pos="center", size="footnotesize", color="ink")
    c.text((3.4, 0.5), "then a water oxygen adds to the carbocation", pos="center", size="footnotesize",
           color="mutedtext")
