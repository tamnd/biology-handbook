"""F3, Chapter 9, fig:fumarate-malate. Fumarase adds water across fumarate to give malate."""

from _f3_09 import CODE, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("The fumarase reaction drawn left to right. On the left, fumarate: a carbon-to-carbon double bond with a"
       " carboxylate group, written COO minus, on each end carbon. A water molecule with a lone pair sits below the"
       " double bond, and two curved arrows show the oxygen of the water adding to one carbon and a hydrogen adding"
       " to the other. After a reaction arrow labelled fumarase, on the right malate is drawn: the two carbons now"
       " joined by a single bond, one carrying a new O H group, each end still carrying a carboxylate. A note reads"
       " water adds across the double bond; fumarate becomes malate.")


@figure("f3-09-fumarate-malate", size=(w(1), 3.0), aspect="auto", alt=ALT)
def fumarate_malate(c):
    y = 1.95
    # fumarate on the left
    c.label((0.55, y), r"\mathrm{^-OOC\!-\!C}", pos="left", size="footnotesize", color="ink")
    double_bond(c, (1.95, y), (2.4, y), color="ink", width=0.9)
    c.label((2.5, y), r"\mathrm{C\!-\!COO^-}", pos="left", size="footnotesize", color="ink")
    c.text((1.9, y - 0.5), "fumarate", pos="center", size="footnotesize", color="mutedtext")
    # water adding below
    c.label((2.15, y - 0.95), r"\mathrm{H_2O}", pos="center", size="footnotesize", color="accent")
    lone_pair(c, (2.15, y - 0.77), 90, dist=0.12, color="accent")
    push(c, (2.0, y - 0.6), (1.9, y - 0.35), (2.0, y - 0.12))
    push(c, (2.35, y - 0.6), (2.5, y - 0.35), (2.45, y - 0.12))

    # reaction arrow
    c.arrow((4.2, y), (5.3, y), color="ink", width=1.0)
    c.text((4.75, y + 0.25), "fumarase", pos="center", size="footnotesize", color="ink")

    # malate on the right
    c.label((5.6, y), r"\mathrm{^-OOC\!-\!CH\!-\!CH_2\!-\!COO^-}", pos="left", size="footnotesize", color="accent")
    c.label((6.95, y + 0.42), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    c.text((7.4, y - 0.5), "malate", pos="center", size="footnotesize", color="accent")

    # note
    c.text((4.0, 0.6), "water adds across the double bond;", pos="center", size="footnotesize", color="ink")
    c.text((4.0, 0.33), "fumarate becomes malate", pos="center", size="footnotesize", color="mutedtext")
