"""F3, Chapter 11, fig:acyl-mechanism-strip. Four arrows, one rest."""

from _f3_11 import CODE, carbonyl, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4

ALT = ("A single strip read left to right with four small frames joined by reaction arrows. Frame one: a carbonyl"
       " carbon with chain R, double-bonded oxygen and leaving group L, and a nucleophile Nu below with a curved"
       " arrow to the carbon and a curved arrow from the double bond up to the oxygen. Frame two: the tetrahedral"
       " intermediate, a four-bonded carbon with R, Nu, L and an oxygen carrying a single bond and a minus charge."
       " Frame three: the same carbon with a curved arrow from the oxygen minus back down to the carbon and a"
       " curved arrow from the carbon-to-L bond onto L. Frame four: the product carbonyl R-C double bond O joined"
       " to Nu, with L minus departed. A caption reads four arrows, one rest: add, make the intermediate, then"
       " eliminate.")


def tetra(c, x, y, arrows):
    c.label((x - 0.5, y + 0.18), r"\mathrm{R}", pos="center", size="scriptsize", color="ink")
    c.segment((x - 0.34, y + 0.12), (x - 0.06, y + 0.02), color="ink", width=0.8)
    c.segment((x, y), (x, y + 0.36), color="ink", width=0.8)
    c.label((x, y + 0.52), r"\mathrm{O}^{-}", pos="center", size="scriptsize", color="accent")
    c.segment((x + 0.06, y - 0.02), (x + 0.36, y + 0.08), color="ink", width=0.8)
    c.label((x + 0.5, y + 0.14), r"\mathrm{L}", pos="center", size="scriptsize", color="ink")
    c.segment((x - 0.02, y - 0.04), (x - 0.1, y - 0.36), color="accent", width=0.8)
    c.label((x - 0.14, y - 0.5), r"\mathrm{Nu}", pos="center", size="scriptsize", color="accent")
    if arrows:
        push(c, (x + 0.06, y + 0.44), (x + 0.24, y + 0.26), (x + 0.1, y + 0.06), color="accent", width=0.8)
        push(c, (x + 0.18, y + 0.04), (x + 0.46, y - 0.08), (x + 0.56, y + 0.04), color="accent", width=0.8)


@figure("f3-11-acyl-mechanism-strip", size=(w(1), 2.5), aspect="auto", alt=ALT)
def mechanism_strip(c):
    y = 1.65
    # frame 1
    x = 1.1
    c.label((x - 0.5, y), r"\mathrm{R}", pos="center", size="scriptsize", color="ink")
    c.segment((x - 0.34, y), (x - 0.08, y), color="ink", width=0.8)
    carbonyl(c, (x, y), up=0.42, color="ink", o_size="scriptsize")
    c.segment((x + 0.08, y), (x + 0.3, y), color="ink", width=0.8)
    c.label((x + 0.46, y), r"\mathrm{L}", pos="center", size="scriptsize", color="ink")
    c.label((x - 0.08, y - 0.8), r"\mathrm{Nu}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (x - 0.08, y - 0.64), 90, dist=0.07, color="accent")
    push(c, (x - 0.06, y - 0.5), (x + 0.02, y - 0.3), (x - 0.02, y - 0.06), color="accent", width=0.8)
    push(c, (x + 0.1, y + 0.24), (x + 0.28, y + 0.38), (x + 0.1, y + 0.46), color="accent", width=0.8)
    c.arrow((1.9, y), (2.5, y), color="ink", width=0.8)

    # frame 2: tetrahedral intermediate, no arrows
    tetra(c, 3.3, y, arrows=False)
    c.text((3.4, y - 0.95), "tetrahedral intermediate", pos="center", size="scriptsize", color="accent")
    c.arrow((4.1, y), (4.7, y), color="ink", width=0.8)

    # frame 3: tetrahedral intermediate with the two eliminating arrows
    tetra(c, 5.5, y, arrows=True)
    c.arrow((6.35, y), (6.95, y), color="ink", width=0.8)

    # frame 4: product
    x = 7.8
    c.label((x - 0.5, y), r"\mathrm{R}", pos="center", size="scriptsize", color="ink")
    c.segment((x - 0.34, y), (x - 0.08, y), color="ink", width=0.8)
    carbonyl(c, (x, y), up=0.42, color="ink", o_size="scriptsize")
    c.segment((x + 0.08, y), (x + 0.3, y), color="accent", width=0.8)
    c.label((x + 0.48, y), r"\mathrm{Nu}", pos="center", size="scriptsize", color="accent")
    c.label((x + 0.5, y - 0.5), r"\mathrm{+\ L^{-}}", pos="center", size="scriptsize", color="mutedtext")

    c.text((4.3, 0.5), "four arrows, one rest: add, make the intermediate, then eliminate", pos="center",
           size="footnotesize", color="ink")
