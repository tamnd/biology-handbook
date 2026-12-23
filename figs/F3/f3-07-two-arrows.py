"""F3, Chapter 7, fig:two-arrows. The two arrows of the volume: full head and fish-hook."""

from _f3_07 import CODE, fish_hook, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two arrows drawn large, side by side. On the left a curved arrow with a full arrowhead of two barbs,"
       " labelled full head, one pair of electrons, used for most reactions. On the right a curved arrow with a half"
       " arrowhead of one barb, a fish-hook, labelled half head, one electron, used for radicals in Chapter 14."
       " Below each arrow is a small picture: under the full arrow a bond splits into a lone pair that goes wholly to"
       " one atom; under the fish-hook a bond splits into one electron to each atom.")


@figure("f3-07-two-arrows", size=(w(0.9), 2.6), aspect="auto", alt=ALT)
def two_arrows(c):
    c.path([(3.6, 0.3), (3.6, 2.4)], color="light", width=0.8)
    # left: full head
    push(c, (0.7, 1.75), (1.8, 2.25), (2.9, 1.75), color="accent", width=1.4)
    c.text((1.8, 2.0), "full head", pos="center", size="small", color="ink")
    c.text((1.8, 1.45), "one pair of electrons", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.8, 1.18), "most reactions", pos="center", size="footnotesize", color="mutedtext")
    # left picture: bond splits, pair goes wholly to one atom
    c.label((1.1, 0.75), r"\mathrm{A}", pos="center", size="footnotesize", color="ink")
    c.label((2.5, 0.75), r"\mathrm{B}", pos="center", size="footnotesize", color="ink")
    c.segment((1.3, 0.75), (2.3, 0.75), color="ink", width=0.9)
    push(c, (1.8, 0.85), (2.2, 1.05), (2.45, 0.9), color="accent", width=0.8)
    lone_pair(c, (2.5, 0.75), 90, dist=0.17, color="accent")
    # right: half head
    fish_hook(c, (4.4, 1.75), (5.5, 2.25), (6.6, 1.75), color="accent", width=1.4, barb=0.22)
    c.text((5.5, 2.0), "half head", pos="center", size="small", color="ink")
    c.text((5.5, 1.45), "one electron", pos="center", size="footnotesize", color="mutedtext")
    c.text((5.5, 1.18), "radicals, Chapter 14", pos="center", size="footnotesize", color="mutedtext")
    # right picture: bond splits, one electron to each atom
    c.label((4.8, 0.75), r"\mathrm{A}", pos="center", size="footnotesize", color="ink")
    c.label((6.2, 0.75), r"\mathrm{B}", pos="center", size="footnotesize", color="ink")
    c.segment((5.0, 0.75), (6.0, 0.75), color="ink", width=0.9)
    fish_hook(c, (5.5, 0.85), (5.2, 1.05), (5.0, 0.9), color="accent", width=0.8, barb=0.14)
    fish_hook(c, (5.5, 0.85), (5.8, 1.05), (6.0, 0.9), color="accent", width=0.8, barb=0.14)
    c.point((4.95, 0.75), color="accent", r=1.4)
    c.point((6.05, 0.75), color="accent", r=1.4)
