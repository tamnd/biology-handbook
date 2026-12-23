"""F3, Chapter 9, fig:summary. The chapter in one picture: the two moves, water, and the direction."""

from _f3_09 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. The left panel shows the two moves on one double bond: an arrow labelled elimination points"
       " from an alcohol to an alkene plus water, and an arrow labelled addition points back, with the note each"
       " other's reverse. The middle panel shows the water that leaves and returns: a double bond with a water"
       " molecule leaving above it, labelled dehydration, and a water molecule arriving below it, labelled"
       " hydration. The right panel shows the rule for the direction: a double bond with the O H landing on the"
       " carbon that has more carbon neighbours, labelled the O H goes to the more substituted carbon.")


@figure("f3-09-summary", size=(w(0.97), 2.8), aspect="auto", alt=ALT)
def summary(c):
    c.path([(4.0, 0.4), (4.0, 2.5)], color="light", width=0.8)
    c.path([(7.9, 0.4), (7.9, 2.5)], color="light", width=0.8)

    # panel A: the two moves, each other's reverse
    c.text((2.0, 2.3), "the two moves", pos="center", size="footnotesize", color="ink")
    c.text((0.7, 1.65), "alcohol", pos="center", size="footnotesize", color="ink")
    c.text((3.3, 1.65), "alkene", pos="center", size="footnotesize", color="accent")
    c.arrow((1.3, 1.9), (2.7, 1.9), color="ink", width=0.8)
    c.text((2.0, 2.05), "elimination", pos="center", size="footnotesize", color="ink")
    c.arrow((2.7, 1.45), (1.3, 1.45), color="mutedtext", width=0.8)
    c.text((2.0, 1.2), "addition", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.0, 0.65), "each other's reverse", pos="center", size="footnotesize", color="ink")

    # panel B: water that leaves and returns
    c.text((5.95, 2.3), "water in and out", pos="center", size="footnotesize", color="ink")
    c.label((5.95, 1.55), r"\mathrm{C}", pos="center", size="footnotesize", color="accent")
    double_bond(c, (6.1, 1.55), (6.5, 1.55), color="accent", width=0.8)
    c.label((6.65, 1.55), r"\mathrm{C}", pos="center", size="footnotesize", color="accent")
    c.label((5.5, 2.0), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="ink")
    c.text((6.9, 1.9), "dehydration", pos="left", size="footnotesize", color="mutedtext")
    c.label((5.5, 1.1), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="ink")
    c.text((6.9, 1.2), "hydration", pos="left", size="footnotesize", color="mutedtext")

    # panel C: the direction rule
    c.text((10.0, 2.3), "which end", pos="center", size="footnotesize", color="ink")
    c.label((9.1, 1.6), r"\mathrm{H}", pos="center", size="footnotesize", color="mutedtext")
    c.label((9.55, 1.6), r"\mathrm{C\!-\!C}", pos="center", size="footnotesize", color="accent")
    c.label((10.2, 1.95), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    c.text((10.0, 1.1), "the OH goes to the", pos="center", size="footnotesize", color="ink")
    c.text((10.0, 0.85), "more substituted carbon", pos="center", size="footnotesize", color="mutedtext")
