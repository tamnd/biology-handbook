"""F3, Chapter 11, fig:add-then-eliminate. Add to the carbonyl, rest, then eliminate."""

from _f3_11 import CODE, carbonyl, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A reaction drawn left to right in three frames. Frame one, a carboxylic acid derivative: a carbonyl carbon"
       " with a chain R, a double bond up to oxygen, and a leaving group written L to the right. A nucleophile Nu"
       " with a lone pair sits below, and two curved arrows are drawn, one from the nucleophile up to the carbonyl"
       " carbon and one from the carbon-to-oxygen double bond up onto the oxygen. Frame two, the tetrahedral"
       " intermediate: the carbon now has four single bonds, to R, to the nucleophile Nu, to the leaving group L,"
       " and up to an oxygen that carries a single bond and a minus charge; the carbon is drawn tetrahedral and"
       " labelled tetrahedral intermediate. Two more curved arrows are drawn, one from the oxygen minus back down"
       " to remake the double bond and one from the carbon-to-L bond onto L. Frame three, the product: a new"
       " carbonyl, R-C double bond O joined to the nucleophile, with the leaving group L gone with its pair. A note"
       " reads add to the carbonyl, rest at the tetrahedral intermediate, then eliminate the leaving group.")


@figure("f3-11-add-then-eliminate", size=(w(1), 3.0), aspect="auto", alt=ALT)
def add_then_eliminate(c):
    y = 2.3
    # frame 1: the derivative with the nucleophile attacking
    x = 1.4
    c.label((x - 0.5, y), r"\mathrm{R}", pos="center", size="small", color="ink")
    c.segment((x - 0.34, y), (x - 0.1, y), color="ink", width=0.9)
    carbonyl(c, (x, y), color="ink")
    c.segment((x + 0.1, y), (x + 0.32, y), color="ink", width=0.9)
    c.label((x + 0.5, y), r"\mathrm{L}", pos="center", size="small", color="ink")
    c.label((x - 0.1, y - 0.95), r"\mathrm{Nu}", pos="center", size="small", color="accent")
    lone_pair(c, (x - 0.1, y - 0.78), 90, dist=0.08, color="accent")
    push(c, (x - 0.08, y - 0.6), (x + 0.02, y - 0.35), (x - 0.02, y - 0.08), color="accent")
    push(c, (x + 0.12, y + 0.3), (x + 0.32, y + 0.45), (x + 0.12, y + 0.55), color="accent")

    c.arrow((2.3, y), (3.1, y), color="ink", width=0.9)

    # frame 2: the tetrahedral intermediate
    x = 4.5
    c.label((x - 0.55, y + 0.2), r"\mathrm{R}", pos="center", size="small", color="ink")
    c.segment((x - 0.38, y + 0.14), (x - 0.08, y + 0.02), color="ink", width=0.9)
    c.segment((x, y), (x, y + 0.42), color="ink", width=0.9)
    c.label((x, y + 0.58), r"\mathrm{O}^{-}", pos="center", size="small", color="accent")
    c.segment((x + 0.08, y - 0.02), (x + 0.42, y + 0.1), color="ink", width=0.9)
    c.label((x + 0.58, y + 0.16), r"\mathrm{L}", pos="center", size="small", color="ink")
    c.segment((x - 0.02, y - 0.04), (x - 0.12, y - 0.42), color="accent", width=0.9)
    c.label((x - 0.16, y - 0.58), r"\mathrm{Nu}", pos="center", size="small", color="accent")
    c.text((x + 0.1, y - 0.95), "tetrahedral intermediate", pos="center", size="scriptsize", color="accent")
    push(c, (x + 0.08, y + 0.5), (x + 0.28, y + 0.3), (x + 0.12, y + 0.08), color="accent")
    push(c, (x + 0.2, y + 0.04), (x + 0.5, y - 0.1), (x + 0.62, y + 0.02), color="accent")

    c.arrow((5.6, y), (6.4, y), color="ink", width=0.9)

    # frame 3: the product
    x = 8.0
    c.label((x - 0.5, y), r"\mathrm{R}", pos="center", size="small", color="ink")
    c.segment((x - 0.34, y), (x - 0.1, y), color="ink", width=0.9)
    carbonyl(c, (x, y), color="ink")
    c.segment((x + 0.1, y), (x + 0.32, y), color="accent", width=0.9)
    c.label((x + 0.52, y), r"\mathrm{Nu}", pos="center", size="small", color="accent")
    c.label((x + 1.15, y), r"\mathrm{+\ L^{-}}", pos="center", size="small", color="mutedtext")

    c.text((4.7, 0.6), "add to the carbonyl, rest at the tetrahedral intermediate, then eliminate the leaving"
           " group", pos="center", size="footnotesize", color="ink")
