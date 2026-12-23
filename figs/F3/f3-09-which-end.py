"""F3, Chapter 9, fig:which-end. The OH lands on the more substituted carbon, through the steadier carbocation."""

from _f3_09 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A three-carbon alkene, written H two C double bond C H minus C H three, reacting with water, shown choosing"
       " between two products. In the middle, two possible carbocations are drawn: on the left a carbocation with the"
       " plus charge on the end carbon, labelled on one carbon neighbour, less steady; on the right a carbocation"
       " with the plus charge on the middle carbon, labelled on two carbon neighbours, steadier. An arrow from the"
       " steadier carbocation leads to the product: propan-2-ol, with the O H on the middle carbon and a new hydrogen"
       " on the end carbon. A note reads the proton adds to give the steadier carbocation, so the O H lands on the"
       " more substituted carbon.")


@figure("f3-09-which-end", size=(w(1), 3.1), aspect="auto", alt=ALT)
def which_end(c):
    # the starting alkene
    c.label((1.3, 2.6), r"\mathrm{H_2C}", pos="center", size="small", color="ink")
    double_bond(c, (1.7, 2.6), (2.1, 2.6), color="ink", width=0.9)
    c.label((2.55, 2.6), r"\mathrm{CH\!-\!CH_3}", pos="center", size="small", color="ink")
    c.label((3.7, 2.6), r"\mathrm{+\,H_2O}", pos="center", size="footnotesize", color="mutedtext")

    # two possible carbocations
    c.label((1.6, 1.5), r"\mathrm{^+H_2C\!-\!CH_2\!-\!CH_3}", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.8, 1.05), "one carbon neighbour", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.8, 0.78), "less steady", pos="center", size="footnotesize", color="mutedtext")

    c.label((5.7, 1.5), r"\mathrm{H_3C\!-\!CH^+\!-\!CH_3}", pos="center", size="footnotesize", color="accent")
    c.text((5.8, 1.05), "two carbon neighbours", pos="center", size="footnotesize", color="accent")
    c.text((5.8, 0.78), "steadier", pos="center", size="footnotesize", color="accent")

    # arrow from alkene down to the two choices
    c.text((3.75, 1.9), "which carbocation?", pos="center", size="footnotesize", color="ink")

    # the product from the steadier carbocation
    c.arrow((7.0, 1.5), (7.8, 1.5), color="ink", width=0.9)
    c.label((8.75, 1.55), r"\mathrm{H_3C\!-\!CH\!-\!CH_3}", pos="center", size="small", color="accent")
    c.label((8.95, 1.97), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    c.text((8.75, 1.1), "propan-2-ol", pos="center", size="footnotesize", color="accent")

    # note
    c.text((4.6, 0.36), "the proton adds to give the steadier carbocation,", pos="center", size="footnotesize",
           color="ink")
    c.text((4.6, 0.12), "so the OH lands on the more substituted carbon", pos="center", size="footnotesize",
           color="mutedtext")
