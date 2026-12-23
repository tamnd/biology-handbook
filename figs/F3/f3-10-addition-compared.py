"""F3, Chapter 10, fig:addition-compared. The two additions run in opposite orders."""

from _f3_10 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two rows. The top row is headed carbon-to-carbon double bond: a double bond, then a proton adds first to one"
       " carbon leaving a carbocation marked with a plus, then a nucleophile adds to the positive carbon. A label"
       " reads electrophile first, through a carbocation. The bottom row is headed carbonyl group: a carbon-to-oxygen"
       " double bond with the carbon marked delta plus, then a nucleophile adds first to the carbon and the pair goes"
       " onto the oxygen to give an alkoxide marked with a minus. A label reads nucleophile first, through an"
       " alkoxide. A note reads the two additions run in opposite orders because the two double bonds have opposite"
       " charge on their carbon.")


@figure("f3-10-addition-compared", size=(w(0.95), 3.2), aspect="auto", alt=ALT)
def addition_compared(c):
    # top row: the carbon-to-carbon double bond
    yt = 2.6
    c.text((2.9, 3.1), "carbon-to-carbon double bond", pos="center", size="footnotesize", color="ink")
    c.label((0.6, yt), r"\mathrm{C}", pos="left", size="small", color="ink")
    double_bond(c, (0.78, yt), (1.18, yt), color="ink", width=0.9)
    c.label((1.28, yt), r"\mathrm{C}", pos="right", size="small", color="ink")
    c.arrow((1.7, yt), (2.4, yt), color="ink", width=0.8)
    c.label((2.05, yt + 0.26), r"\mathrm{+\,H^+}", pos="center", size="footnotesize", color="accent")
    c.label((2.9, yt), r"\mathrm{C^+}", pos="center", size="small", color="accent")
    c.text((2.9, yt - 0.34), "carbocation", pos="center", size="footnotesize", color="accent")
    c.arrow((3.4, yt), (4.1, yt), color="ink", width=0.8)
    c.label((3.75, yt + 0.26), r"\mathrm{+\,Nu}", pos="center", size="footnotesize", color="ink")
    c.label((4.7, yt), r"\mathrm{C{-}Nu}", pos="center", size="small", color="ink")
    c.text((2.9, yt - 0.74), "electrophile first, through a carbocation", pos="center", size="footnotesize",
           color="mutedtext")

    # bottom row: the carbonyl group
    yb = 1.15
    c.text((2.9, 1.65), "carbonyl group", pos="center", size="footnotesize", color="ink")
    c.label((0.6, yb), r"\mathrm{C}", pos="left", size="small", color="ink")
    double_bond(c, (0.78, yb), (1.18, yb), color="ink", width=0.9)
    c.label((1.28, yb), r"\mathrm{O}", pos="right", size="small", color="ink")
    c.label((0.56, yb - 0.3), r"\delta^+", pos="center", size="footnotesize", color="accent")
    c.arrow((1.7, yb), (2.4, yb), color="ink", width=0.8)
    c.label((2.05, yb + 0.26), r"\mathrm{+\,Nu}", pos="center", size="footnotesize", color="accent")
    c.label((2.95, yb), r"\mathrm{Nu{-}C{-}O}", pos="center", size="small", color="ink")
    c.label((3.62, yb + 0.26), r"-", pos="center", size="footnotesize", color="accent")
    c.text((2.95, yb - 0.34), "alkoxide", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.9, yb - 0.74), "nucleophile first, through an alkoxide", pos="center", size="footnotesize",
           color="mutedtext")

    # note
    c.text((2.9, 0.26), "opposite orders, because the two carbons carry opposite charge", pos="center",
           size="footnotesize", color="ink")
