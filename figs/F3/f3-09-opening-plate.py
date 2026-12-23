"""F3, Chapter 9, fig:opening-plate. One double bond: elimination makes it, addition uses it."""

from _f3_09 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single double bond at the centre of the plate, read two ways. On the left an alcohol is drawn: a short"
       " carbon chain with an O H group on one carbon and a hydrogen on the next. A curved reaction arrow points"
       " right and is labelled elimination, loses water; above it a small water molecule leaves. In the middle the"
       " product is drawn, the same chain now with a carbon-to-carbon double bond and no O H. A second curved"
       " reaction arrow points back to the left and is labelled addition, takes on water. A caption reads one double"
       " bond: elimination makes it, addition uses it, and water is what leaves and returns.")


@figure("f3-09-opening-plate", size=(w(1), 3.0), aspect="auto", alt=ALT)
def opening_plate(c):
    y = 1.95
    # the alcohol on the left
    c.label((1.1, y), r"\mathrm{H_3C\!-\!CH\!-\!CH_3}", pos="center", size="small", color="ink")
    c.label((1.15, y + 0.42), r"\mathrm{OH}", pos="center", size="scriptsize", color="ink")
    c.text((1.1, y - 0.5), "an alcohol", pos="center", size="footnotesize", color="mutedtext")

    # the alkene on the right
    ax = 4.75
    c.label((ax - 0.35, y), r"\mathrm{H_3C\!-\!C}", pos="left", size="small", color="accent")
    double_bond(c, (ax + 0.32, y), (ax + 0.74, y), color="accent", width=0.9)
    c.label((ax + 0.84, y), r"\mathrm{CH_2}", pos="right", size="small", color="accent")
    c.text((ax + 0.35, y - 0.5), "an alkene", pos="center", size="footnotesize", color="accent")

    # the two reaction arrows between them
    c.spline([(2.35, y + 0.3), (3.3, y + 0.62), (4.2, y + 0.3)], color="ink", width=1.0, arrow="->")
    c.text((3.3, y + 0.82), "elimination, loses water", pos="center", size="footnotesize", color="ink")
    c.spline([(4.2, y - 0.3), (3.3, y - 0.62), (2.35, y - 0.3)], color="ink", width=1.0, arrow="->")
    c.text((3.3, y - 0.84), "addition, takes on water", pos="center", size="footnotesize", color="ink")

    # the water that leaves and returns
    c.label((3.3, y + 1.05), r"\mathrm{+\,H_2O}", pos="center", size="footnotesize", color="mutedtext")

    # caption
    c.text((3.0, 0.78), "one double bond: elimination makes it, addition uses it", pos="center",
           size="footnotesize", color="ink")
    c.text((3.0, 0.5), "water is what leaves and returns", pos="center", size="footnotesize", color="mutedtext")
