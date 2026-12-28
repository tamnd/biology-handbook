"""L5, Chapter 1, fig:l5-01-thunder (05-dangers-in-order.md). Distance from the pause between flash and thunder: five seconds for
a mile of 1.609 km (National Weather Service)."""

from _l5_01 import BLUE, CODE, RED, w  # noqa: F401
from bhb.figlib import figure, tint

KM = 1.609 / 5             # kilometres for each second


@figure("l5-01-thunder", size=(w(1), 2.75), aspect="auto",
        alt="A graph. The horizontal axis is the seconds from the flash to the thunder, from 0 to 50. The vertical axis is the distance"
            " of the lightning in kilometres, from 0 to 16. A straight line rises from 0 to 16 kilometres at 50 seconds. A point at 10"
            " seconds is at 3.2 kilometres, and one at 30 seconds at 9.7 kilometres. The whole area is shaded, with the words: you hear"
            " it, so go in.")
def thunder(c):
    c.view(-7.5, 53, -4.6, 18.6)
    c.polygon([(0, 0), (50, 0), (50, 16.5), (0, 16.5)], fill=tint(RED, 0.8), color=None)
    c.axes(0, 50, 0, 16.5, xlabel="", ylabel="", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 4, 8, 12, 16], over=0.05)
    c.segment((0, 0), (50, 50 * KM), color="accent", width=1.8)
    for s in (10, 30):
        c.segment((s, 0), (s, s * KM), color="mutedtext", width=0.7)
        c.point((s, s * KM), r=3.0, color="accent")
        c.text((s + 1.2, s * KM - 0.9), f"\\strut {s * KM:.1f} km", pos="right", color="accent")
    c.text((13, 13.0), "\\strut you hear it, so go in", color="ink")
    c.text((-6.8, 18.0), "\\strut distance of the lightning (km)", pos="right", color="ink")
    c.text((25, -3.7), "\\strut seconds from the flash to the thunder", color="ink")
