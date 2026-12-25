"""F4, Chapter 5, fig:summary. The chapter in one picture. A fair draw takes members from the whole population and

its estimate sits near the true value. A biased draw takes members from one corner of the population and its
estimate sits away from the true value, and a larger biased sample does not move it back.
"""

from _f4_05 import die, member, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of fair sampling. On the left a large shape marked population holds many small members. A"
       " funnel marked draw at random, with a die on it, takes a handful into a small box marked sample, and an"
       " arrow from the sample points to a value marked estimate near a true value inside the population, the two"
       " close together. Below, a second funnel marked biased draw, with a hand on it instead of a die, takes"
       " members only from one shaded corner of the population into a second sample, whose estimate sits well away"
       " from the true value. A banner across the top reads every member a known chance, chance alone chooses. A"
       " note below the biased draw reads a bigger biased sample does not move the estimate back.")


@figure("f4-05-summary", size=(w(0.7), 3.6), aspect="equal", alt=ALT)
def summary(c):
    c.text((5.0, 9.4), "every member a known chance, chance alone chooses", pos="center", size="footnotesize")

    # the population, with one shaded corner
    c.rounded_rect(0.4, 1.0, 3.3, 8.2, 0.15, color="muted", width=1.0)
    c.text((1.85, 8.6), "population", pos="center", size="scriptsize", color="mutedtext")
    c.polygon([(0.4, 1.0), (1.8, 1.0), (1.8, 2.6), (0.4, 2.6)], color=None, width=0, fill=tint("accent", 0.85))
    spots = [(0.9, 7.3), (1.7, 6.6), (2.6, 7.0), (1.1, 5.6), (2.3, 5.4), (0.8, 4.3), (1.9, 4.0),
             (2.7, 3.4), (1.0, 1.7), (1.5, 2.1), (0.8, 1.3), (2.5, 2.3)]
    for (x, y) in spots:
        member(c, x, y, s=0.5)

    # the true value, a vertical reference
    c.path([(8.3, 1.2), (8.3, 7.6)], color="mutedtext", width=0.9, dash="dashed")
    c.text((8.3, 8.0), "true value", pos="center", size="scriptsize", color="mutedtext")

    # top path: the fair draw
    c.path([(3.4, 6.6), (5.2, 6.1)], color="muted", width=0.9)
    c.path([(3.4, 5.4), (5.2, 5.9)], color="muted", width=0.9)
    die(c, 4.2, 6.6, s=0.4)
    c.text((4.3, 7.3), "draw at random", pos="center", size="scriptsize", color="mutedtext")
    c.rounded_rect(5.2, 5.5, 6.3, 6.5, 0.1, color="ink", width=1.0)
    c.text((5.75, 6.0), "sample", pos="center", size="scriptsize")
    c.path([(6.3, 6.0), (7.9, 6.0)], color="ink", width=1.0, arrow="->")
    c.point((8.0, 6.0), color="accent", r=2.0)
    c.text((8.0, 6.5), "estimate", pos="center", size="scriptsize", color="accent")

    # bottom path: the biased draw
    c.path([(1.1, 1.9), (5.2, 3.1)], color="muted", width=0.9)
    c.path([(1.8, 2.6), (5.2, 2.5)], color="muted", width=0.9)
    c.text((3.3, 3.5), "biased draw, by hand", pos="center", size="scriptsize", color="mutedtext")
    c.rounded_rect(5.2, 2.3, 6.3, 3.3, 0.1, color="ink", width=1.0)
    c.text((5.75, 2.8), "sample", pos="center", size="scriptsize")
    c.path([(6.3, 2.8), (6.9, 2.8)], color="ink", width=1.0, arrow="->")
    c.point((7.0, 2.8), color="accent", r=2.0)
    c.text((7.0, 3.3), "estimate", pos="center", size="scriptsize", color="accent")

    c.text((5.0, 0.4), "a bigger biased sample does not move the estimate back", pos="center",
           size="scriptsize", color="mutedtext")
