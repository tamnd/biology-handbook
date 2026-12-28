"""L5, Chapter 8, fig:l5-08-cup-section (05-a-cup-in-the-soil.md). A dry pitfall trap cut open, with a cup in a cup."""

import numpy as np

from _l5_08 import CLAY, CODE, LIGHT, MID, bark, lead, put, rect, say, side_beetle, stone, walls, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.65
G, X = 1.72, 2.62  # the height of the ground, the middle of the cup


@figure("l5-08-cup-section", size=(W, H), aspect="equal",
        alt="A cut through the soil. A cup stands in it, its rim level with the ground. Above it a tile lies on small stones, with a gap. In the cup lie pieces of dry bark, and its "
            "floor has small holes. A beetle walks towards the rim. Labels: cover, gap, rim level, dry bark, small holes.")
def cup_section(c):
    c.view(0, W, 0, H)
    out = walls(X, G, 0.62, 0.45, 1.24)
    c.polygon([(0, G), *out, (W, G), (W, 0), (0, 0)], fill=LIGHT, color=None)
    rs = np.random.default_rng(3)
    for x, y in zip(rs.uniform(0.08, W - 0.08, 150), rs.uniform(0.06, G - 0.08, 150), strict=True):
        inside = abs(x - X) < 0.72 and y > 0.42
        label = (x < 1.75 and 0.55 < y < 0.95) or (x > 3.35 and (0.15 < y < 0.55 or 1.2 < y < 1.6))
        if not inside and not label:
            c.circle((x, y), rs.uniform(0.008, 0.022), fill=MID, color=None)
    c.path([(0, G), out[0]], color="ink", width=1.3)
    c.path([out[-1], (W, G)], color="ink", width=1.3)
    c.path(out, color="ink", width=1.6)
    inn = walls(X, G, 0.555, 0.40, 1.13)
    c.polygon(inn, fill="white", color=None)
    c.path(inn, color="ink", width=1.6)
    for x in (-0.24, 0.0, 0.24):
        c.segment((X + x - 0.035, G - 1.13), (X + x + 0.035, G - 1.13), color="white", width=2.6)
        c.segment((X + x - 0.035, G - 1.24), (X + x + 0.035, G - 1.24), color="white", width=2.6)
    bark(c, X - 0.12, G - 1.10, 0.46, 4)
    bark(c, X + 0.15, G - 1.00, 0.44, 24)
    bark(c, X - 0.16, G - 0.96, 0.40, -20)
    for m in (-1, 1):
        stone(c, X + 0.92 * m, G, 0.17, 0.205)
    rect(c, X - 1.18, G + 0.41, X + 1.18, G + 0.54, fill=CLAY, color="ink", width=1.1)
    side_beetle(c, put(0.70, G + 0.01, 0.52), 1.0)
    c.arrow((1.14, G + 0.12), (1.46, G + 0.12), color="ink", width=1.0)
    # the labels
    say(c, X, G + 0.72, "cover")
    c.path([(X + 0.30, G + 0.02), (X + 0.30, G + 0.39)], color="accent", width=1.2, arrow="<->")
    say(c, X + 0.25, G + 0.20, "gap", pos="left", color="accent")
    say(c, 4.02, 1.40, "rim level", pos="right")
    lead(c, (3.99, 1.40), (X + 0.68, G - 0.03))
    say(c, 0.95, 0.75, "dry bark", pos="center")
    lead(c, (1.29, 0.75), (X - 0.27, 0.80))
    say(c, 4.02, 0.35, "small holes", pos="right")
    lead(c, (3.99, 0.35), (X + 0.27, G - 1.27))
