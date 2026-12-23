"""F3, Chapter 9, fig:fat-breakdown. The cell makes a double bond, then hydrates it."""

from _f3_09 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three stages of a fatty chain drawn left to right, each shown as the end of a long chain written R. Stage"
       " one: the chain with two single-bonded carbons, each carrying hydrogens. A reaction arrow labelled"
       " elimination, two hydrogens leave, with a carrier taking the hydrogens, leads to stage two: the same chain"
       " now with a carbon-to-carbon double bond and the two hydrogens gone. A reaction arrow labelled hydration,"
       " water adds, with a water molecule arriving, leads to stage three: the chain with a single bond again, now"
       " carrying an O H on one carbon and a hydrogen on the next. A note reads the cell makes a double bond by"
       " elimination, then puts water across it by hydration.")


@figure("f3-09-fat-breakdown", size=(w(1), 2.9), aspect="auto", alt=ALT)
def fat_breakdown(c):
    y = 1.9
    # stage 1: the saturated chain end
    c.label((1.1, y), r"\mathrm{R\!-\!CH_2\!-\!CH_2\!-}", pos="center", size="small", color="ink")
    c.text((1.1, y - 0.45), "the chain", pos="center", size="footnotesize", color="mutedtext")

    # arrow 1: elimination
    c.arrow((2.7, y), (4.0, y), color="ink", width=0.9)
    c.text((3.35, y + 0.4), "elimination", pos="center", size="footnotesize", color="ink")
    c.text((3.35, y + 0.15), "two H leave", pos="center", size="footnotesize", color="mutedtext")

    # stage 2: the double bond
    c.label((4.5, y), r"\mathrm{R\!-\!CH}", pos="center", size="small", color="accent")
    double_bond(c, (5.0, y), (5.45, y), color="accent", width=0.9)
    c.label((5.65, y), r"\mathrm{CH\!-}", pos="center", size="small", color="accent")
    c.text((5.05, y - 0.45), "a double bond", pos="center", size="footnotesize", color="accent")

    # arrow 2: hydration
    c.arrow((6.4, y), (7.7, y), color="ink", width=0.9)
    c.text((7.05, y + 0.4), "hydration", pos="center", size="footnotesize", color="ink")
    c.label((7.05, y + 0.15), r"\mathrm{+\,H_2O}", pos="center", size="footnotesize", color="mutedtext")

    # stage 3: the hydroxyl chain
    c.label((8.5, y), r"\mathrm{R\!-\!CH\!-\!CH_2\!-}", pos="center", size="small", color="ink")
    c.label((8.35, y + 0.42), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    c.text((8.6, y - 0.45), "a hydroxyl group", pos="center", size="footnotesize", color="accent")

    # note
    c.text((4.9, 0.55), "the cell makes a double bond by elimination,", pos="center", size="footnotesize",
           color="ink")
    c.text((4.9, 0.28), "then puts water across it by hydration", pos="center", size="footnotesize",
           color="mutedtext")
