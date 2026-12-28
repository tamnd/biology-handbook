"""F3, Chapter 4, fig:f3-04-packing-melt. Straight chains touch along their whole length; kinked chains lean apart."""

import math

import numpy as np

from _f3_kit import CODE, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-packing-melt", size=(5.29, 2.9),
        alt="Two panels. On the left, labelled saturated, packs tight, solid, several straight zigzag chains"
            " stand parallel and close together, like matches in a box, with many short marks between them for the"
            " points where they touch. On the right, labelled one cis double bond, packs loose, liquid, several"
            " chains each with one kink cannot line up, so they lean apart with gaps between them and few marks"
            " between them. A note reads more contact means a stronger grip and a higher melting point.")
def packing_melt(c):
    inch(c)
    b = 0.15
    for k in range(5):
        x = 0.45 + 0.28 * k
        c.polyline([(x + (0.04 if i % 2 else -0.04), -0.85 + 0.13 * i) for i in range(14)], width=1.3)
        if k:
            for i in range(0, 14, 2):
                c.segment((x - 0.19, -0.785 + 0.13 * i), (x - 0.09, -0.785 + 0.13 * i), color="accent", width=1.0)
    c.text((1.01, 1.0), "saturated", pos="above")
    c.text((1.01, -1.0), "packs tight, solid", pos="below")
    def kinked(x, lean):
        pts, p = [], np.array([x, -0.85])
        for i in range(14):
            pts.append(p + np.array([0.04 if i % 2 else -0.04, 0]))
            a = math.radians(90 + (lean if i < 6 else -lean))
            p = p + 0.13 * np.array([math.cos(a), math.sin(a)])
        c.polyline(pts, width=1.3)
        c.polyline(pts[6:8], color="accent", width=2.2)
    for x, lean in ((3.14, 20), (3.44, -20), (4.16, 20), (4.46, -20)):
        kinked(x, lean)
    for y in (-0.19, -0.03):
        c.segment((3.75, y), (3.85, y), color="accent", width=1.0)
    c.text((3.8, 1.0), "one cis double bond", pos="above", color="accent")
    c.text((3.8, -1.0), "packs loose, liquid", pos="below")
    c.text((2.4, -1.4), "more contact means a stronger grip and a higher melting point", pos="center", color="muted")
