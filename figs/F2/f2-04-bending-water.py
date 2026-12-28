"""F2, Chapter 4, fig:bending-water. A thin stream of water from a tap bends toward a comb that you have charged by
running it through dry hair. Water bends because its molecules are polar; a stream of a non-polar liquid would not."""

from _f2_04 import w
from bhb.figlib import figure, tint


@figure("f2-04-bending-water", size=(w(0.75), 2.4),
        alt="A tap at the top left with a thin stream of water falling. A charged comb is held to the right of the"
            " stream. The stream bends toward the comb instead of falling straight. An arrow shows the bend. A label"
            " reads water is polar.")
def bending_water(c):
    # the tap
    c.polygon([(-0.6, 2.1), (0.25, 2.1), (0.25, 1.75), (0.05, 1.75), (0.05, 1.88), (-0.6, 1.88)], color="ink",
              width=1.1, fill=tint("ink", 0.85))
    # the stream: straight at first, then bent toward the comb on the right
    c.spline([(0.15, 1.75), (0.15, 1.45), (0.2, 1.1), (0.36, 0.65), (0.62, 0.15)], color="water", width=3.0)
    c.text((0.05, 1.0), "stream", pos="left")
    # the comb, with its teeth towards the stream and the charge that the hair gave it
    c.polygon([(1.35, 1.45), (1.55, 1.45), (1.55, 0.55), (1.35, 0.55)], color="ink", width=1.1, fill=tint("ink", 0.85))
    for i in range(10):
        c.segment((1.05, 0.6 + 0.09 * i), (1.35, 0.6 + 0.09 * i), color="ink", width=0.9)
    for i in range(4):
        c.label((1.66, 0.67 + 0.22 * i), "-", pos="center")
    c.text((1.45, 1.5), "charged comb", pos="above")
    c.arrow((0.42, 0.95), (0.98, 0.95), color="accent", width=1.1)
    c.text((0.62, 0.08), "water is polar", pos="below")
