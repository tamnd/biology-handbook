"""F3, Chapter 7, fig:opening-plate. One curved arrow: an amine lone pair takes a proton."""

from _f3_07 import CODE, lone_pair, proton, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("On the left, a molecule of methylamine is drawn with a nitrogen that carries a lone pair of two dots, joined"
       " to a methyl group and to two hydrogens. A proton, written H plus, sits to its right. A single curved arrow"
       " runs from the lone pair on the nitrogen to the proton. On the right, after a reaction arrow, the product is"
       " drawn: a methylammonium ion, with the nitrogen now joined to the new hydrogen and carrying a positive"
       " charge. A caption reads one arrow, one pair of electrons: this is the move the rest of the volume is built"
       " from.")


@figure("f3-07-opening-plate", size=(w(1), 3.0), aspect="auto", alt=ALT)
def opening_plate(c):
    y = 1.9
    # methylamine, with a lone pair on the nitrogen
    nx, ny = 1.75, y
    c.label((1.0, ny), r"\mathrm{H_3C\!-\!N}", pos="left", size="small", color="ink")
    c.label((nx + 0.04, ny - 0.03), r"\mathrm{H_2}", pos="right", size="scriptsize", color="ink")
    lone_pair(c, (nx, ny + 0.1), 90, dist=0.24, color="ink")
    c.text((1.4, ny - 0.55), "methylamine", pos="center", size="footnotesize", color="ink")
    # the proton and the single curved arrow
    proton(c, 3.0, y + 0.6)
    push(c, (nx, ny + 0.36), (2.4, y + 0.66), (2.84, y + 0.58))
    # the reaction arrow
    c.arrow((3.5, y), (4.45, y), color="ink", width=1.0)
    # methylammonium
    c.label((4.7, y), r"\mathrm{H_3C\!-\!NH_3^+}", pos="right", size="small", color="accent")
    c.text((5.5, ny - 0.55), "methylammonium", pos="center", size="footnotesize", color="accent")
    # caption
    c.text((3.3, 0.85), "one arrow, one pair of electrons", pos="center", size="footnotesize", color="ink")
    c.text((3.3, 0.55), "the move the rest of the volume is built from", pos="center", size="footnotesize",
           color="mutedtext")
