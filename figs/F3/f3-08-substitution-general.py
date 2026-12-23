"""F3, Chapter 8, fig:substitution-general. The general substitution: one bond made, one broken."""

from _f3_08 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single substitution step drawn left to right. On the left a nucleophile, drawn as Nu with a lone pair and a"
       " minus charge, sits beside a carbon joined to three hydrogens and to a leaving group written L. One curved"
       " arrow runs from the nucleophile lone pair to the carbon, making a new bond. A second curved arrow runs from"
       " the carbon-to-L bond onto the L, breaking that bond. On the right, after a reaction arrow, the products are"
       " drawn: the carbon now joined to the nucleophile, and the leaving group L minus carrying the pair and a"
       " negative charge. A note reads one bond made, one bond broken: the carbon keeps four bonds.")


@figure("f3-08-substitution-general", size=(w(1), 2.6), aspect="auto", alt=ALT)
def substitution_general(c):
    y = 1.65
    # left: nucleophile and the carbon with its leaving group
    c.label((0.6, y), r"\mathrm{Nu^-}", pos="right", size="footnotesize", color="accent")
    lone_pair(c, (1.0, y + 0.2), 90, dist=0.12, color="accent")
    cx = 2.1
    c.label((cx, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.label((cx, y + 0.42), r"\mathrm{H_3}", pos="center", size="scriptsize", color="mutedtext")
    c.segment((cx + 0.16, y), (cx + 0.56, y), color="ink", width=0.8)
    c.label((cx + 0.68, y), r"\mathrm{L}", pos="right", size="footnotesize", color="ink")
    push(c, (1.1, y + 0.26), (1.55, y + 0.5), (cx - 0.22, y + 0.06))
    push(c, (cx + 0.34, y + 0.08), (cx + 0.54, y + 0.44), (cx + 0.72, y + 0.22))

    # reaction arrow
    c.arrow((4.0, y), (5.0, y), color="ink", width=1.0)

    # right: products
    c.label((5.5, y), r"\mathrm{Nu\!-\!CH_3}", pos="right", size="footnotesize", color="accent")
    c.label((7.3, y), r"\mathrm{L^-}", pos="right", size="footnotesize", color="ink")
    lone_pair(c, (7.55, y + 0.2), 90, dist=0.12, color="ink")

    # note
    c.text((4.3, 0.6), "one bond made, one bond broken: the carbon keeps four bonds",
           pos="center", size="footnotesize", color="mutedtext")
