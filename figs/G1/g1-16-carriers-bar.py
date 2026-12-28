"""G1, Chapter 16, fig:carriers-bar. Where the copies of a rare recessive allele sit: almost all in healthy carriers,
only a thin sliver in the affected people a programme can see.
"""

from _g1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-16-carriers-bar", size=(w(0.85), 2.4), aspect="equal",
        alt="A single long horizontal bar, divided into two parts, standing for all copies of a recessive allele with"
            " frequency one in a hundred. The left part fills almost the whole bar and is labelled in healthy"
            " carriers, about 99 in 100. A thin sliver at the right end is labelled in affected people, about 1 in"
            " 100. Below the bar a smaller pair of marks compares the share of people: carriers about one in fifty,"
            " affected about one in ten thousand.")
def carriers_bar(c):
    x0, x1, y0, y1 = 0.0, 10.0, 3.2, 4.2
    split = x0 + 0.99 * (x1 - x0)
    # the carrier part
    c.polygon([(x0, y0), (split, y0), (split, y1), (x0, y1)], color="ink", width=1.0, fill=tint("accent", 0.55))
    # the affected sliver
    c.polygon([(split, y0), (x1, y0), (x1, y1), (split, y1)], color="ink", width=1.0, fill="ink")
    c.text((split / 2, (y0 + y1) / 2), "in healthy carriers, about 99 in 100", pos="center", size="footnotesize")
    c.arrow(((split + x1) / 2, y1 + 0.75), ((split + x1) / 2, y1 + 0.1), color="muted", width=0.8)
    c.text((x1, y1 + 0.85), "in affected people, about 1 in 100", pos="above left", size="footnotesize",
           color="mutedtext")

    # below: the share of people, carriers against affected, the two marks about 200 to 1 in area
    c.text((x0, 2.0), "of the people:", pos="right", size="footnotesize", color="mutedtext")
    c.polygon([(3.0, 1.7), (3.6, 1.7), (3.6, 2.3), (3.0, 2.3)], color="ink", width=0.9, fill=tint("accent", 0.55))
    c.text((3.9, 2.0), "carriers, about 1 in 50", pos="right", size="footnotesize", color="mutedtext")
    c.point((3.3, 1.2), color="ink", r=1.1)
    c.text((3.9, 1.2), "affected, about 1 in 10 000", pos="right", size="footnotesize", color="mutedtext")
