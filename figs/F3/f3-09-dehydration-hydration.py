"""F3, Chapter 9, fig:dehydration-hydration. Water leaves in a dehydration and returns in a hydration."""

from _f3_09 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A cycle drawn as two molecules joined by two curved reaction arrows. On the left an alcohol: a short carbon"
       " chain with an O H on one carbon and a hydrogen on the next. On the right an alkene: the same chain with a"
       " carbon-to-carbon double bond. The top arrow runs left to right and is labelled dehydration, loses water; a"
       " small water molecule, H two O, is drawn leaving above it. The bottom arrow runs right to left and is"
       " labelled hydration, gains water; the same water molecule is drawn returning below it. A note reads the same"
       " water leaves in a dehydration and returns in a hydration.")


@figure("f3-09-dehydration-hydration", size=(w(1), 2.9), aspect="auto", alt=ALT)
def dehydration_hydration(c):
    y = 1.75
    # left: the alcohol
    c.label((1.3, y), r"\mathrm{H\!-\!C\!-\!C\!-\!OH}", pos="center", size="small", color="ink")
    c.text((1.3, y - 0.5), "an alcohol", pos="center", size="footnotesize", color="mutedtext")

    # right: the alkene
    ax = 6.4
    c.label((ax - 0.2, y), r"\mathrm{C}", pos="center", size="small", color="accent")
    double_bond(c, (ax - 0.05, y), (ax + 0.45, y), color="accent", width=0.9)
    c.label((ax + 0.6, y), r"\mathrm{C}", pos="center", size="small", color="accent")
    c.text((ax + 0.2, y - 0.5), "an alkene", pos="center", size="footnotesize", color="accent")

    # top arrow: dehydration
    c.spline([(3.0, y + 0.3), (4.1, y + 0.62), (5.3, y + 0.3)], color="ink", width=1.0, arrow="->")
    c.text((4.15, y + 0.82), "dehydration, loses water", pos="center", size="footnotesize", color="ink")
    c.label((4.15, y + 1.1), r"\mathrm{H_2O}", pos="center", size="footnotesize", color="mutedtext")

    # bottom arrow: hydration
    c.spline([(5.3, y - 0.3), (4.1, y - 0.62), (3.0, y - 0.3)], color="ink", width=1.0, arrow="->")
    c.text((4.15, y - 0.84), "hydration, gains water", pos="center", size="footnotesize", color="ink")
    c.label((4.15, y - 1.12), r"\mathrm{H_2O}", pos="center", size="footnotesize", color="mutedtext")

    # note
    c.text((4.1, 0.2), "the same water leaves in a dehydration and returns in a hydration", pos="center",
           size="footnotesize", color="mutedtext")
