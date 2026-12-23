"""F3, Chapter 9, fig:elimination. An elimination in three curved arrows."""

from _f3_09 import CODE, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single elimination step drawn left to right. On the left, a base drawn as B with a lone pair sits above a"
       " hydrogen on the first of two neighbouring carbons; the second carbon carries a leaving group written X."
       " Three curved arrows are drawn: one from the base lone pair to the hydrogen, one from the carbon-to-hydrogen"
       " bond into the gap between the two carbons to make the double bond, and one from the carbon-to-leaving-group"
       " bond onto the X. On the right, after a reaction arrow, the product: the two carbons now joined by a double"
       " bond, a new bond from the base to the hydrogen, and the leaving group X minus gone with its pair. A note"
       " reads a hydrogen and a leaving group leave; a double bond is left behind.")


@figure("f3-09-elimination", size=(w(1), 3.0), aspect="auto", alt=ALT)
def elimination(c):
    y = 1.85
    # the base with a lone pair
    c.label((0.8, y + 0.75), r"\mathrm{B}", pos="center", size="small", color="accent")
    lone_pair(c, (0.95, y + 0.75), 0, dist=0.16, color="accent")
    # the two carbons
    c1, c2 = 1.9, 2.9
    c.label((c1, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((c2, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.segment((c1 + 0.15, y), (c2 - 0.15, y), color="ink", width=0.9)
    # hydrogen on C1
    c.segment((c1, y + 0.18), (c1, y + 0.6), color="ink", width=0.8)
    c.label((c1, y + 0.72), r"\mathrm{H}", pos="center", size="footnotesize", color="ink")
    # leaving group on C2
    c.segment((c2 + 0.15, y), (c2 + 0.55, y), color="ink", width=0.9)
    c.label((c2 + 0.68, y), r"\mathrm{X}", pos="right", size="small", color="ink")
    # arrow 1: base to hydrogen
    push(c, (1.15, y + 0.8), (1.5, y + 0.95), (c1 - 0.06, y + 0.86))
    # arrow 2: C-H bond into the gap
    push(c, (c1 + 0.06, y + 0.4), (2.2, y + 0.55), (2.4, y + 0.14))
    # arrow 3: C-X bond onto X
    push(c, (c2 + 0.32, y + 0.08), (c2 + 0.55, y + 0.45), (c2 + 0.72, y + 0.22))
    # reaction arrow
    c.arrow((4.0, y), (4.9, y), color="ink", width=1.0)
    # product: the alkene
    c.label((5.2, y), r"\mathrm{C}", pos="center", size="small", color="accent")
    double_bond(c, (5.35, y), (5.9, y), color="accent", width=0.9)
    c.label((6.05, y), r"\mathrm{C}", pos="center", size="small", color="accent")
    c.text((5.6, y - 0.5), "a double bond", pos="center", size="footnotesize", color="accent")
    c.label((6.7, y + 0.6), r"\mathrm{X^-}", pos="right", size="footnotesize", color="mutedtext")
    lone_pair(c, (6.95, y + 0.78), 90, dist=0.12, color="mutedtext")
    # note
    c.text((3.5, 0.72), "a hydrogen and a leaving group leave", pos="center", size="footnotesize", color="ink")
    c.text((3.5, 0.45), "a double bond is left behind", pos="center", size="footnotesize", color="mutedtext")
