"""F3, Chapter 6, fig:amine-base. An amine is a base: its nitrogen lone pair takes a proton."""

from _f3_06 import CODE, lone_pair, proton, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("On the left, a methylamine molecule, written H3C joined to NH2, with a lone pair of electrons drawn as two"
       " dots on the nitrogen. A curved arrow runs from the lone pair to a nearby proton, a small circle marked H"
       " plus. A reaction arrow points right. On the right is the product, the methylammonium ion, written H3C"
       " joined to NH3 with a plus charge. A caption reads the nitrogen lone pair takes the proton; the ammonium ion"
       " that forms has pKa 10.6.")


@figure("f3-06-amine-base", size=(w(0.9), 2.3), aspect="auto", alt=ALT)
def amine_base(c):
    y = 1.5
    # methylamine, with a lone pair on the nitrogen
    nx, ny = 1.9, y
    c.label((1.1, ny), r"\mathrm{H_3C\!-\!N}", pos="left", size="small", color="ink")
    c.label((nx + 0.02, ny - 0.02), r"\mathrm{H_2}", pos="right", size="scriptsize", color="ink")
    lone_pair(c, (nx, ny + 0.08), 90, dist=0.24, color="ink")
    c.text((1.5, ny - 0.5), "methylamine", pos="center", size="footnotesize", color="ink")
    # the proton and the curved arrow
    proton(c, 3.1, y + 0.55)
    push(c, (nx, ny + 0.34), (2.55, y + 0.62), (2.96, y + 0.55))
    # the reaction arrow
    c.arrow((3.6, y), (4.5, y), color="ink", width=1.0)
    # methylammonium
    c.label((5.3, y), r"\mathrm{H_3C\!-\!NH_3^+}", pos="right", size="small", color="accent")
    c.text((6.0, y - 0.5), "methylammonium", pos="center", size="footnotesize", color="accent")
    c.text((3.6, 0.45), "the nitrogen lone pair takes the proton; the ammonium ion has pKa 10.6",
           pos="center", size="footnotesize", color="mutedtext")
