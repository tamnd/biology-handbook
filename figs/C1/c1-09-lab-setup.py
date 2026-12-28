"""C1, Chapter 9, fig:lab-setup (05-lab.md). Four bottles of yeast and sugar, each in a water bath, with a balloon over
its neck. The four baths differ only in temperature: cold, cool, warm and hot. The warm balloon is the largest, the
hot one small, the cold one nearly flat. A string measures a balloon across its widest part. Not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_09 import INNER, lead


CODE = "C1"

# bath name, thermometer reading in degrees, balloon radius (inches in print; the lab's made-up pattern)
BATHS = [("cold", 10, 0.08), ("cool", 20, 0.27), ("warm", 35, 0.44), ("hot", 55, 0.17)]


@figure("c1-09-lab-setup", size=(5.2, 2.7),
        alt="Four small bottles in a row, each standing in a bowl of water. Each bottle holds a cloudy liquid of yeast "
            "and sugar, with a balloon stretched over its neck. The four bowls are labelled cold, cool, warm and hot, "
            "with thermometers reading about 10, 20, 35 and 55 degrees. The warm bottle has the largest balloon; the "
            "hot one has a small balloon; the cold one is nearly flat.")
def lab_setup(c):
    inches(c, 5.2, 2.7)
    for i, (name, temp, r) in enumerate(BATHS):
        x = 0.62 + i * 1.28
        # The bowl with its water.
        c.polygon([(x - 0.5, 0.78), (x + 0.5, 0.78), (x + 0.42, 0.36), (x - 0.42, 0.36)], fill=tint("water", 0.75), color=None)
        # The bottle with its cloudy liquid.
        body = [(x - 0.23, 0.42), (x + 0.23, 0.42), (x + 0.23, 0.98), (x + 0.2, 1.08), (x + 0.075, 1.18), (x + 0.075, 1.34),
                (x - 0.075, 1.34), (x - 0.075, 1.18), (x - 0.2, 1.08), (x - 0.23, 0.98)]
        c.polygon(body, fill="white", color=None)
        c.polygon([(x - 0.23, 0.42), (x + 0.23, 0.42), (x + 0.23, 0.86), (x - 0.23, 0.86)], fill=tint("wall", 0.7), color=None)
        c.segment((x - 0.23, 0.86), (x + 0.23, 0.86), color="wall", width=0.8)
        # The balloon over the neck.
        if r > 0.12:
            a = np.radians(np.linspace(-90 + np.degrees(0.075 / r), 270 - np.degrees(0.075 / r), 60))
            top = 1.34 + 0.94 * r
            ball = [(x + r * np.cos(t), top + r * np.sin(t)) for t in a]
            ball = [(x + 0.085, 1.22), (x + 0.085, 1.33), *ball, (x - 0.085, 1.33), (x - 0.085, 1.22)]
        else:
            ball = [(x + 0.085, 1.22), (x + 0.085, 1.38), (x + 0.12, 1.45), (x + 0.2, 1.48), (x + 0.2, 1.54), (x + 0.08, 1.55),
                    (x - 0.06, 1.5), (x - 0.085, 1.38), (x - 0.085, 1.22)]
        c.polygon(ball, fill=tint(INNER, 0.65), color=INNER, width=1.1)
        c.polygon(body, fill=None, color="ink", width=1.1)
        c.path([(x - 0.54, 0.98), (x - 0.42, 0.36), (x + 0.42, 0.36), (x + 0.54, 0.98)], color="water", width=1.5)
        for s in (-1, 1):
            c.segment((x + s * 0.5, 0.78), (x + s * 0.23, 0.78), color="water", width=0.8)
        # The thermometer beside the bottle.
        c.segment((x + 0.34, 0.5), (x + 0.38, 1.2), color="ink", width=2.6)
        c.segment((x + 0.34, 0.5), (x + 0.38, 1.18), color="white", width=1.4)
        c.segment((x + 0.34, 0.5), (x + 0.34 + 0.04 * (0.2 + temp / 90), 0.5 + 0.7 * (0.2 + temp / 90)), color=INNER, width=1.2)
        c.circle((x + 0.34, 0.5), 0.035, fill=INNER, color="ink", width=0.6)
        c.text((x, 0.32), name, pos="below", gap=0.5)
        c.text((x, 0.08), f"{temp} °C", pos="center")
    # The string across the widest part of the warm balloon.
    x, r = 0.62 + 2 * 1.28, BATHS[2][2]
    y = 1.34 + 0.94 * r
    c.segment((x - r, y), (x + r, y), color="accent", width=1.4)
    lead(c, (x + r + 0.12, 2.28), (x + r - 0.08, y + 0.02))
    lines(c, (x + r + 0.12, 2.3), r"string: the width\\of the balloon", pos="right", align="left", color="accent", gap=1.0, size="footnotesize")
