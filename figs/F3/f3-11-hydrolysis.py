"""F3, Chapter 11, fig:hydrolysis. Water cuts an ester to an acid and an alcohol."""

from _f3_11 import CODE, carbonyl, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A reaction drawn left to right. On the left, an ester R-C double bond O joined to O-R prime, with a water"
       " molecule below carrying a lone pair and a curved arrow from the water oxygen up to the carbonyl carbon. A"
       " reaction arrow labelled water adds, old group leaves points right. On the right, two products: the"
       " carboxylic acid R-C double bond O joined to O H, and the alcohol H-O-R prime released to one side. A note"
       " reads water cuts the ester: the acyl group ends on the water oxygen as an acid, and the alcohol leaves.")


@figure("f3-11-hydrolysis", size=(w(1), 2.8), aspect="auto", alt=ALT)
def hydrolysis(c):
    y = 2.0
    # the ester on the left
    x = 1.3
    c.label((x - 0.5, y), r"\mathrm{R}", pos="center", size="small", color="ink")
    c.segment((x - 0.34, y), (x - 0.1, y), color="ink", width=0.9)
    carbonyl(c, (x, y), color="ink")
    c.segment((x + 0.1, y), (x + 0.34, y), color="ink", width=0.9)
    c.label((x + 0.62, y), r"\mathrm{O{-}R'}", pos="center", size="small", color="ink")
    # water attacking
    c.label((x, y - 0.95), r"\mathrm{H_2O}", pos="center", size="footnotesize", color="accent")
    lone_pair(c, (x, y - 0.75), 90, dist=0.1, color="accent")
    push(c, (x, y - 0.56), (x + 0.04, y - 0.3), (x, y - 0.08), color="accent")

    # reaction arrow
    c.arrow((2.6, y), (3.5, y), color="ink", width=0.9)
    c.text((3.05, y + 0.26), "water adds,", pos="center", size="scriptsize", color="mutedtext")
    c.text((3.05, y - 0.26), "old group leaves", pos="center", size="scriptsize", color="mutedtext")

    # products on the right
    x = 4.8
    c.label((x - 0.5, y), r"\mathrm{R}", pos="center", size="small", color="ink")
    c.segment((x - 0.34, y), (x - 0.1, y), color="ink", width=0.9)
    carbonyl(c, (x, y), color="ink")
    c.segment((x + 0.1, y), (x + 0.34, y), color="accent", width=0.9)
    c.label((x + 0.56, y), r"\mathrm{OH}", pos="center", size="small", color="accent")
    c.label((x + 1.1, y), r"+", pos="center", size="small", color="mutedtext")
    c.label((x + 1.75, y), r"\mathrm{H{-}O{-}R'}", pos="center", size="small", color="ink")
    c.text((x + 1.75, y - 0.5), "the alcohol", pos="center", size="scriptsize", color="mutedtext")

    c.text((4.0, 0.6), "water cuts the ester: the acyl group ends on the water oxygen as an acid, and the alcohol"
           " leaves", pos="center", size="footnotesize", color="ink")
