"""F4, Chapter 5, fig:summary. The chapter in one picture. A fair draw takes members from the whole population and

its estimate sits near the true value. A biased draw takes members from one corner of the population and its
estimate sits away from the true value, and a larger biased sample does not move it back.
"""

from _f4_05 import die, hand, member, w
from bhb.figlib import figure

def path(c, y, mouth, words, estimate, label):
    """One path at the height y: a funnel from the edge of the population, open between the heights `mouth`, into a
    sample, and an arrow to the estimate, whose name stands above the arrow at x = label."""
    for y0, side in zip(mouth, (0.2, -0.2), strict=True):
        c.segment((3.08, y0), (4.7, y + side), color="muted", width=0.9)
    c.text((4.75, y + 0.72), words, color="mutedtext")
    c.rounded_rect(4.7, y - 0.3, 5.75, y + 0.3, 0.06, width=1.0)
    c.text((5.225, y), "sample")
    c.segment((5.75, y), (estimate - 0.08, y), width=1.0, arrow="->")
    c.point((estimate, y), color="accent", r=2.2)
    c.text((label, y + 0.28), "estimate", color="accent")

ALT = ("A single picture of fair sampling. A line across the top reads every member a known chance, chance and"
       " nothing else chooses. On the left a large box marked population holds many small members. A funnel marked"
       " draw at random, with a die in it, takes members from the whole population into a small box marked sample,"
       " and an arrow from the sample points to a dot marked estimate, close to a dashed line marked true value."
       " Below, a second funnel marked biased draw, by hand, with a hand in it instead of a die, takes members only"
       " from one shaded corner of the population into a second sample, whose estimate sits far from the line of the"
       " true value. A double arrow marked bias spans the distance between them. A note at the foot reads a bigger"
       " biased sample does not move the estimate back.")


@figure("f4-05-summary", size=(w(1.0), 3.3), aspect="equal", alt=ALT)
def summary(c):
    c.text((5.3, 6.4), "every member a known chance, chance and nothing else chooses")

    # the population, with one shaded corner
    c.polygon([(0.05, 1.3), (3.0, 1.3), (3.0, 5.4), (0.05, 5.4)], color="muted", width=1.0)
    c.text((1.5, 5.7), "population", color="mutedtext")
    c.region([(1.75, 1.3), (3.0, 1.3), (3.0, 2.55), (1.75, 2.55)], k=0.8)
    for x, y in ((0.45, 4.85), (1.2, 4.6), (1.95, 4.9), (2.6, 4.6), (0.65, 4.0), (1.5, 3.8), (2.3, 3.85), (0.4, 3.1),
                 (1.15, 2.95), (2.0, 3.0), (2.65, 3.15), (0.7, 2.2), (0.35, 1.5), (1.3, 1.65),
                 (2.1, 2.05), (2.7, 1.95), (2.35, 1.5)):
        member(c, x, y, s=0.55)

    # the true value, a vertical reference for both paths
    c.segment((9.0, 1.5), (9.0, 5.4), color="mutedtext", width=0.9, dash="dashed")
    c.text((9.0, 5.7), "true value", color="mutedtext")

    path(c, 4.35, (5.3, 3.4), "draw at random", 8.75, 8.3)
    die(c, 3.6, 4.35, s=0.25, r=1.0)
    path(c, 1.92, (2.5, 1.35), "biased draw, by hand", 6.75, 6.45)
    hand(c, 3.55, 1.92, s=0.27)
    c.segment((6.9, 1.92), (8.95, 1.92), color="accent", width=0.9, arrow="<->")
    c.text((7.93, 1.92), "bias", pos="above", color="accent")

    c.text((5.3, 0.65), "a bigger biased sample does not move the estimate back", color="mutedtext")
