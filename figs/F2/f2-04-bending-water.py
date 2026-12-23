"""F2, Chapter 4, fig:bending-water. A thin stream of water from a tap bends toward a comb that you have charged by
running it through dry hair. Water bends because its molecules are polar; a stream of a non-polar liquid would not."""

from _f2_04 import w  # noqa: F401
from bhb.figlib import figure


@figure("f2-04-bending-water", size=(w(0.75), 2.6),
        alt="A tap at the top left with a thin stream of water falling. A charged comb is held to the right of the"
            " stream. The stream bends toward the comb instead of falling straight. An arrow shows the bend. A label"
            " reads water is polar.")
def bending_water(c):
    # the tap
    c.polygon([(-2.0, 3.0), (-0.6, 3.0), (-0.6, 2.7), (-1.0, 2.7), (-1.0, 2.4), (-1.3, 2.4), (-1.3, 2.7),
               (-2.0, 2.7)], color="ink", width=1.2)
    # the stream: straight at first, then bent toward the comb on the right
    stream = [(-1.15, 2.4), (-1.1, 1.6), (-0.95, 0.8), (-0.55, 0.1), (0.1, -0.5), (0.9, -0.9)]
    c.spline(stream, color="water", width=2.4)
    c.text((-1.6, 1.4), "stream", pos="left")
    # the comb, with teeth, to the right
    cx = 2.1
    c.polygon([(cx, 0.9), (cx + 1.0, 0.9), (cx + 1.0, 0.3), (cx, 0.3)], color="ink", width=1.2)
    for i in range(5):
        x = cx + 0.1 + i * 0.2
        c.segment((x, 0.3), (x, -0.1), color="ink", width=1.0)
    c.text((cx + 0.5, 1.0), "charged comb", pos="above")
    c.arrow((0.4, -0.2), (1.4, -0.5), color="accent", width=1.0)
    c.text((-0.2, -1.4), "water is polar", pos="center")
