"""F2, Chapter 6, fig:sweat-cooling. A patch of warm skin with sweat drops. The fastest molecules leave as vapour,
each carrying off a packet of heat, so the skin left behind is cooler."""

import math

from _f2_06 import CODE, OIL, WATER, w, water_molecule
from bhb.figlib import figure, tint

import numpy as np


@figure("f2-06-sweat-cooling", size=(w(0.75), 2.5),
        alt="A patch of warm skin with drops of sweat on it. Some water molecules are shown leaving the drops as"
            " vapour, each drawn with an arrow going up and a small tag marked heat carried away. The skin below the"
            " drops is marked cooler. A caption strip notes that the fastest molecules leave, so what stays behind is"
            " cooler.")
def sweat_cooling(c):
    # the skin with three drops of sweat on it
    c.polygon([(0, 0), (3.7, 0), (3.7, -0.4), (0, -0.4)], fill=tint(OIL, 0.6), color=OIL, width=0.9)
    c.text((1.85, -0.2), "cooler skin")
    for x in (0.65, 1.85, 3.05):
        c.path([(x + 0.33 * math.cos(t), 0.27 * math.sin(t)) for t in np.linspace(0, math.pi, 50)], closed=True,
               color=WATER, width=1.0, fill=tint(WATER, 0.6))
        for dx, dy in ((-0.18, 0.07), (0.0, 0.14), (0.17, 0.06)):
            water_molecule(c, (x + dx, dy), r=0.03, angle=90 * dx / 0.18 + 40)
    # the molecules that leave as vapour
    for x, h, a in ((0.5, 1.05, 30), (0.9, 0.85, 200), (1.7, 0.95, 120), (2.1, 1.15, 300), (2.9, 0.85, 60),
                    (3.3, 1.05, 170)):
        c.arrow((x, 0.32), (x, h - 0.14), color="accent", width=1.2)
        water_molecule(c, (x, h), r=0.05, angle=a)
    c.text((1.85, 1.3), "heat carried away", pos="above", color="accent")
    c.text((1.85, -0.45), "the fastest molecules leave: the rest is cooler", pos="below")
