"""F2, Chapter 6, fig:sweat-cooling. A patch of warm skin with sweat drops. The fastest molecules leave as vapour,
each carrying off a packet of heat, so the skin left behind is cooler."""

import math

from _f2_06 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint


def drop(c, at, s=0.4):
    x, y = at
    c.spline([(x - s * 0.5, y), (x - s * 0.3, y + s * 0.7), (x, y + s * 0.95),
              (x + s * 0.3, y + s * 0.7), (x + s * 0.5, y), (x, y - s * 0.1), (x - s * 0.5, y)],
             color=WATER, width=0.9, fill=tint(WATER, 0.6))


@figure("f2-06-sweat-cooling", size=(w(0.75), 2.5), aspect="auto",
        alt="A patch of warm skin with drops of sweat on it. Some water molecules are shown leaving the drops as"
            " vapour, each drawn with an arrow going up and a small tag marked heat carried away. The skin below the"
            " drops is marked cooler. A caption notes that the fastest molecules leave, so what stays behind is"
            " cooler.")
def sweat_cooling(c):
    # the skin, a band at the bottom
    c.polygon([(0.2, 0.0), (6.6, 0.0), (6.6, 0.7), (0.2, 0.7)], fill=tint(OIL := "membrane", 0.55),
              color="membrane", width=0.8)
    c.text((3.4, 0.35), "skin: cooler", pos="center", size="footnotesize", color="mutedtext")

    # three sweat drops sitting on the skin
    for x in (1.4, 3.4, 5.4):
        drop(c, (x, 0.7), s=0.5)

    # molecules leaving as vapour, with upward arrows
    for x, h in ((1.8, 2.1), (3.0, 2.3), (4.1, 2.0), (5.0, 2.2)):
        c.arrow((x, 1.3), (x, h), color="accent", width=0.8)
        c.circle((x, h + 0.12), 0.07, fill=tint(WATER, 0.5), color=WATER, width=0.5)
    c.text((3.4, 2.75), "fast molecules leave, carrying heat away",
           pos="above", size="footnotesize", color="accent")
