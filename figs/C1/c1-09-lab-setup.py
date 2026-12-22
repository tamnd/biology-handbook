"""C1, Chapter 9, fig:lab-setup (05-lab.md). Four bottles of yeast and sugar, each in a water bath, with a balloon over
its neck. The four baths differ only in temperature: cold, cool, warm and hot. The warm balloon is the largest, the
hot one small, the cold one nearly flat. A string measures a balloon across its widest part. Not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import INNER

CODE = "C1"

# bath name, thermometer reading in degrees, balloon radius (drawing units; the lab's made-up pattern)
BATHS = [("cold", 10, 0.1), ("cool", 20, 0.3), ("warm", 35, 0.52), ("hot", 55, 0.22)]


def thermometer(c, x, y, reading):
    c.segment((x, y), (x, y + 0.5), color="ink", width=1.2)
    c.circle((x, y), 0.08, fill=tint(INNER, 0.3), color=INNER, width=0.8)
    c.text((x + 0.12, y + 0.3), f"{reading} C", pos="right")


@figure("c1-09-lab-setup", size=(5.08, 2.9),
        alt="Four small bottles in a row, each standing in a bowl of water. Each bottle holds a cloudy liquid of yeast "
            "and sugar, with a balloon stretched over its neck. The four bowls are labelled cold, cool, warm and hot, "
            "with thermometers reading about 10, 20, 35 and 55 degrees. The warm bottle has the largest balloon; the "
            "hot one has a small balloon; the cold one is nearly flat.")
def lab_setup(c):
    for i, (name, temp, br) in enumerate(BATHS):
        x = i * 1.6
        # water bath (bowl)
        c.path([(x - 0.6, 0.5), (x - 0.55, 0.0), (x + 0.55, 0.0), (x + 0.6, 0.5)], color="water", width=1.4)
        for wx in np.linspace(x - 0.45, x + 0.45, 3):
            c.arc((wx, 0.45), 0.06, 20, 160, color="water", width=0.8)
        # bottle
        c.rounded_rect(x - 0.3, 0.1, x + 0.3, 1.1, 0.08, color="ink", width=1.2, fill=tint("muted", 0.9))
        c.segment((x - 0.12, 1.1), (x - 0.12, 1.35), color="ink", width=1.0)
        c.segment((x + 0.12, 1.1), (x + 0.12, 1.35), color="ink", width=1.0)
        # balloon over the neck
        c.circle((x, 1.35 + br), br, fill=tint(INNER, 0.6), color=INNER, width=1.2)
        c.text((x, -0.25), name, pos="below")
        thermometer(c, x + 0.4, 0.15, temp)
    # string across the warm balloon
    xw = 2 * 1.6
    br = BATHS[2][2]
    c.segment((xw - br, 1.35 + br), (xw + br, 1.35 + br), color="accent", width=1.2, dash="dashed")
    c.text((xw, 1.35 + 2 * br + 0.08), "string: width of balloon", pos="above", color="accent")
