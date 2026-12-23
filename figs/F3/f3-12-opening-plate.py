"""F3, Chapter 12, fig:opening-plate. The carbon beside a carbonyl: made a nucleophile, to join and to cut."""

from _f3_12 import CODE, carbonyl, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A carbonyl compound at the left of the plate, a carbon joined to an oxygen by a double bond, with the carbon"
       " next to it marked as the alpha carbon and one of its hydrogens coloured. A curved arrow lifts that hydrogen"
       " away and the carbon turns into a nucleophile, drawn reaching across to the carbon of a second carbonyl. A new"
       " carbon-to-carbon bond forms between the two, and the join is ringed. On the right the same bond is cut: a"
       " six-carbon sugar, fructose-1,6-bisphosphate, breaks in the middle into two three-carbon pieces. A caption"
       " reads the carbon next to a carbonyl: the one place a cell turns a carbon into a nucleophile, to join carbon to"
       " carbon and to cut a sugar in two.")


@figure("f3-12-opening-plate", size=(w(1), 3.2), aspect="auto", alt=ALT)
def opening_plate(c):
    # the carbonyl and its alpha carbon, left
    cc, oo = carbonyl(c, 1.7, 2.3, length=0.55)
    c.segment((1.53, 2.3), (1.1, 2.3), color="ink", width=0.9)
    c.label((0.95, 2.3), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((0.95, 2.6), r"\alpha", pos="center", size="footnotesize", color="accent")
    c.label((0.95, 1.98), r"\mathrm{H}", pos="center", size="footnotesize", color="accent")
    c.segment((0.95, 2.12), (0.95, 2.14), color="accent", width=0.8)
    push(c, (0.95, 2.1), (0.6, 2.0), (0.55, 2.35))
    c.label((0.45, 2.55), r"\mathrm{B}", pos="center", size="footnotesize", color="accent")
    lone_pair(c, (0.5, 2.45), 150, dist=0.12, color="accent")
    c.text((1.3, 1.55), "the alpha carbon", pos="center", size="footnotesize", color="accent")

    # the carbon reaches across to a second carbonyl
    push(c, (0.95, 2.4), (2.0, 3.0), (3.2, 2.55))
    c.text((2.2, 3.05), "a carbon nucleophile", pos="center", size="footnotesize", color="accent")
    cc2, oo2 = carbonyl(c, 3.4, 2.3, length=0.55, delta=True)
    c.circle((3.1, 2.42), 0.2, color="accent", width=0.9)
    c.text((3.4, 1.55), "a new C to C bond", pos="center", size="footnotesize", color="ink")

    # the sugar cut, right
    c.label((5.3, 3.05), r"\mathrm{C_6}", pos="center", size="footnotesize", color="ink")
    c.segment((5.3, 2.9), (5.3, 1.75), color="ink", width=1.0)
    c.text((5.3, 1.55), "fructose-1,6-\nbisphosphate".replace("\n", " "), pos="center", size="footnotesize",
           color="mutedtext")
    c.spline([(5.1, 2.35), (5.9, 2.3), (5.9, 2.25)], color="accent", width=1.0)
    c.arrow((6.0, 2.3), (6.6, 2.3), color="ink", width=0.9)
    c.label((6.95, 2.55), r"\mathrm{C_3}", pos="center", size="footnotesize", color="ink")
    c.label((6.95, 2.05), r"\mathrm{C_3}", pos="center", size="footnotesize", color="ink")
    c.text((6.9, 1.55), "two trioses", pos="center", size="footnotesize", color="mutedtext")

    # caption
    c.text((3.5, 0.8), "the carbon next to a carbonyl: the one place a cell turns a carbon into a nucleophile",
           pos="center", size="footnotesize", color="ink")
    c.text((3.5, 0.5), "to join carbon to carbon and to cut a sugar in two",
           pos="center", size="footnotesize", color="mutedtext")
