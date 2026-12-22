"""G1, Chapter 1, fig:blending-fade. Under blending a single new form is halved each generation and drifts to the

colour of the crowd. The curve above follows its share, from one half to one thirty-second.
"""

import math

from _g1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def small_flower(c, x, y, fillshade, r=0.16):
    for a in range(0, 360, 72):
        px = x + r * math.cos(math.radians(a + 90))
        py = y + r * math.sin(math.radians(a + 90))
        c.circle((px, py), 0.55 * r, color="ink", width=0.8, fill=fillshade)
    c.circle((x, y), 0.4 * r, color="ink", width=0.8, fill=fillshade)


COLS = [1.0, 2.6, 4.2, 5.8, 7.4]
SHADES = ["white", tint("ink", 0.7), tint("ink", 0.45), tint("ink", 0.2), "ink"]
SHARES = [("1/2", 0.5), ("1/4", 0.25), ("1/8", 0.125), ("1/16", 0.0625), ("1/32", 0.03125)]
CROWD = [(-0.32, 1.5), (0.32, 1.55), (0.0, 1.2), (-0.36, 1.0), (0.36, 1.0), (0.0, 1.85)]


@figure("g1-01-blending-fade", size=(w(0.85), 2.4), aspect="auto",
        alt="A row of five columns, one per generation, left to right. In the first column one white flower stands"
            " among many dark ones. In each column to the right the single different flower is drawn a step closer to"
            " the dark colour of the crowd: white, then pale, then light grey, then nearly dark, then the same dark as"
            " all the rest. A curve above the row drops by half at each step, labelled the share of the new form, from"
            " one half to one thirty-second.")
def blending_fade(c):
    # the decaying curve of the share, with its fractions
    pts = []
    for cx, (_, s) in zip(COLS, SHARES):
        pts.append((cx, 2.5 + 2.0 * s))
    c.spline(pts, color="ink", width=1.2)
    for (cx, y), (frac, _) in zip(pts, SHARES):
        c.point((cx, y), color="ink", r=1.6)
        c.text((cx, y + 0.22), frac, pos="above", size="footnotesize")
    c.text((0.2, 3.9), "the share of the new form", pos="right", size="footnotesize", color="mutedtext")
    # the crowd and the one fading flower, column by column
    for cx, shade in zip(COLS, SHADES):
        for dx, dy in CROWD:
            small_flower(c, cx + dx, dy, "ink", r=0.13)
        small_flower(c, cx, 0.45, shade, r=0.2)
