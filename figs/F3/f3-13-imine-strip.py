"""F3, Chapter 13, fig:imine-strip. The imine in three frames: add, make the carbinolamine, then lose water."""

from _f3_13 import CODE, carbonyl, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

PANELS = 3

ALT = ("A single strip read left to right with three frames joined by reaction arrows. Frame one: a carbonyl carbon"
       " with a double-bonded oxygen, and a primary amine R-N H 2 below with a curved arrow from the nitrogen lone"
       " pair to the carbon and a curved arrow from the double bond up to the oxygen. Frame two: the carbinolamine,"
       " a tetrahedral carbon carrying an O H group and an N H R group. Frame three: the same carbon losing water to"
       " the product imine, with a curved arrow from the nitrogen lone pair, the O H leaving as water labelled water"
       " leaves, and a carbon joined to the nitrogen by a double bond, C double bond N-R. A caption reads add the"
       " amine, make the carbinolamine, then lose water to the imine.")


@figure("f3-13-imine-strip", size=(w(1), 2.6), aspect="auto", alt=ALT)
def imine_strip(c):
    y = 1.7
    # frame 1: carbonyl plus amine adding
    x = 1.1
    c.label((x - 0.4, y), r"\mathrm{R'}", pos="center", size="scriptsize", color="ink")
    c.segment((x - 0.26, y), (x - 0.08, y), color="ink", width=0.8)
    carbonyl(c, (x, y), up=0.4, color="ink", o_size="scriptsize")
    c.label((x - 0.06, y - 0.78), r"\mathrm{R{-}NH_2}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (x + 0.08, y - 0.6), 90, dist=0.07, color="accent")
    push(c, (x + 0.06, y - 0.48), (x + 0.04, y - 0.28), (x - 0.02, y - 0.06), color="accent", width=0.8)
    push(c, (x + 0.1, y + 0.22), (x + 0.28, y + 0.36), (x + 0.1, y + 0.46), color="accent", width=0.8)
    c.arrow((x + 0.7, y), (x + 1.5, y), color="ink", width=0.8)

    # frame 2: carbinolamine
    x = 4.2
    c.label((x, y + 0.1), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    c.segment((x, y + 0.26), (x, y + 0.5), color="ink", width=0.8)
    c.label((x, y + 0.66), r"\mathrm{OH}", pos="center", size="scriptsize", color="ink")
    c.segment((x + 0.1, y + 0.02), (x + 0.42, y - 0.12), color="accent", width=0.8)
    c.label((x + 0.64, y - 0.2), r"\mathrm{NHR}", pos="center", size="scriptsize", color="accent")
    c.label((x - 0.38, y + 0.04), r"\mathrm{R'}", pos="center", size="scriptsize", color="ink")
    c.segment((x - 0.24, y + 0.06), (x - 0.08, y + 0.08), color="ink", width=0.8)
    c.text((x + 0.1, y - 0.75), "carbinolamine", pos="center", size="scriptsize", color="accent")
    c.arrow((x + 0.95, y), (x + 1.75, y), color="ink", width=0.8)

    # frame 3: water leaves, the imine
    x = 7.5
    c.label((x - 0.4, y), r"\mathrm{R'}", pos="center", size="scriptsize", color="ink")
    c.segment((x - 0.26, y), (x - 0.1, y), color="ink", width=0.8)
    c.label((x, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    double_bond(c, (x + 0.12, y), (x + 0.5, y), offset=0.045, color="accent", width=0.9)
    c.label((x + 0.68, y), r"\mathrm{N{-}R}", pos="center", size="scriptsize", color="accent")
    push(c, (x + 0.34, y - 0.2), (x + 0.1, y - 0.08), (x - 0.02, y + 0.04), color="accent", width=0.8)
    c.label((x + 0.02, y - 0.5), r"\mathrm{-\,H_2O}", pos="center", size="scriptsize", color="mutedtext")
    c.text((x + 0.1, y - 0.85), "water leaves, the imine", pos="center", size="scriptsize", color="accent")

    c.text((4.3, 0.45), "add the amine, make the carbinolamine, then lose water to the imine",
           pos="center", size="footnotesize", color="ink")
