"""F3, Chapter 7, fig:bond-made-broken. One bond made to a carbon as one bond breaks from it."""

from _f3_07 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single step drawn left to right. On the left, a hydroxide ion O H with a lone pair and a minus charge sits"
       " near a carbon joined to three hydrogens and to a leaving group written X. One curved arrow runs from the"
       " oxygen lone pair to the carbon, making a new bond; a second curved arrow runs from the carbon-X bond to the"
       " X, breaking that bond. On the right, after a reaction arrow, the products are drawn: the carbon now joined"
       " to the O H as methanol, neutral, and the leaving group X minus carrying the pair and a negative charge. A"
       " note reads one bond made to the carbon, one bond broken from it: the carbon keeps four bonds throughout.")


@figure("f3-07-bond-made-broken", size=(w(1), 2.8), aspect="auto", alt=ALT)
def bond_made_broken(c):
    y = 1.8
    # hydroxide
    c.label((0.7, y), r"\mathrm{HO^-}", pos="right", size="small", color="accent")
    lone_pair(c, (1.1, y + 0.2), 90, dist=0.14, color="ink")
    # carbon with three H and a leaving group X
    cx = 2.5
    c.label((cx, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((cx, y + 0.42), r"\mathrm{H_3}", pos="center", size="scriptsize", color="mutedtext")
    c.segment((cx + 0.18, y), (cx + 0.7, y), color="ink", width=0.9)
    c.label((cx + 0.8, y), r"\mathrm{X}", pos="right", size="small", color="ink")
    # arrow 1: lone pair to carbon (bond made)
    push(c, (1.25, y + 0.28), (1.85, y + 0.55), (cx - 0.22, y + 0.08))
    # arrow 2: C-X bond to X (bond broken)
    push(c, (cx + 0.42, y + 0.08), (cx + 0.65, y + 0.45), (cx + 0.82, y + 0.2))
    # reaction arrow
    c.arrow((4.1, y), (5.0, y), color="ink", width=1.0)
    # products
    c.label((5.3, y), r"\mathrm{CH_3\!-\!OH}", pos="right", size="small", color="ink")
    c.text((5.95, y - 0.42), "methanol, neutral", pos="center", size="footnotesize", color="mutedtext")
    c.label((6.9, y), r"\mathrm{X^-}", pos="right", size="small", color="accent")
    lone_pair(c, (7.15, y + 0.2), 90, dist=0.12, color="ink")
    # note
    c.text((3.6, 0.75), "one bond made, one bond broken", pos="center", size="footnotesize", color="ink")
    c.text((3.6, 0.48), "the carbon keeps four bonds throughout", pos="center", size="footnotesize",
           color="mutedtext")
