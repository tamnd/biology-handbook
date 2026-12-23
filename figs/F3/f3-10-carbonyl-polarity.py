"""F3, Chapter 10, fig:carbonyl-polarity. The oxygen pulls the electrons, so the carbon is an electrophile."""

from _f3_10 import CODE, carbonyl, double_bond, lone_pair, w  # noqa: F401
from bhb.figlib import figure

ALT = ("On the left, a carbonyl group: a carbon joined to an oxygen by a double bond. The carbon is marked with a"
       " small delta plus and coloured as electron-poor; the oxygen is marked with a small delta minus, carries two"
       " lone pairs, and is coloured as electron-rich. An arrow along the double bond points from the carbon to the"
       " oxygen, showing the pull of the electrons. On the right, the two resonance pictures joined by a double-headed"
       " resonance arrow: first the plain double bond, then a picture with a single bond, a full negative charge and a"
       " third lone pair on the oxygen, and a full positive charge on the carbon. A note reads the oxygen pulls the"
       " electrons, so the carbon is poor in electrons and acts as an electrophile.")


@figure("f3-10-carbonyl-polarity", size=(w(1), 2.8), aspect="auto", alt=ALT)
def carbonyl_polarity(c):
    y = 1.95
    # left: the polar carbonyl, with an arrow along the bond showing the pull
    carbonyl(c, 0.95, y, length=0.6, delta=True)
    c.arrow((1.12, y + 0.26), (1.46, y + 0.26), color="accent", width=0.8)
    c.text((1.3, y + 0.5), "the oxygen pulls", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.25, y - 0.7), "electron-poor", pos="center", size="footnotesize", color="accent")

    # right: the two resonance pictures joined by a double-headed resonance arrow
    # form one: the plain double bond
    double_bond(c, (3.35, y), (3.75, y), color="ink", width=0.9)
    c.label((3.25, y), r"\mathrm{C}", pos="left", size="small", color="ink")
    c.label((3.85, y), r"\mathrm{O}", pos="right", size="small", color="ink")
    lone_pair(c, (4.0, y + 0.2), 90, dist=0.1, color="ink")
    lone_pair(c, (4.18, y), 0, dist=0.1, color="ink")
    # the resonance arrow
    c.arrow((4.55, y), (5.25, y), color="ink", width=0.8, both=True)
    c.text((4.9, y + 0.26), "resonance", pos="center", size="footnotesize", color="mutedtext")
    # form two: single bond, full charges, a third lone pair on the oxygen
    c.segment((6.05, y), (6.4, y), color="ink", width=0.9)
    c.label((5.95, y), r"\mathrm{C}", pos="left", size="small", color="ink")
    c.label((5.8, y + 0.26), r"+", pos="center", size="footnotesize", color="accent")
    c.label((6.5, y), r"\mathrm{O}", pos="right", size="small", color="ink")
    c.label((6.78, y + 0.26), r"-", pos="center", size="footnotesize", color="accent")
    lone_pair(c, (6.65, y + 0.22), 90, dist=0.1, color="ink")
    lone_pair(c, (6.83, y), 0, dist=0.1, color="ink")
    lone_pair(c, (6.65, y - 0.22), -90, dist=0.1, color="ink")

    # note
    c.text((3.5, 0.72), "the oxygen pulls the electrons, so the carbon is poor in electrons",
           pos="center", size="footnotesize", color="ink")
    c.text((3.5, 0.44), "and acts as an electrophile", pos="center", size="footnotesize", color="mutedtext")
