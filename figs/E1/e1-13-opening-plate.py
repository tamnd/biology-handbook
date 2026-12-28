"""E1, Chapter 13, fig:e1-13-opening-plate (index.md). A pig, a hippopotamus and a fin whale on the tree that joins them."""

import math

from _e1_13 import animal, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.3
G = 2.18


@figure("e1-13-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of three animals side by side: a pig, a hippopotamus and a fin whale. The pig and the hippopotamus"
            " stand on the ground and have a barrel-shaped body and short legs. The whale swims and has no legs. Under "
            "the animals a tree of dark lines joins them. The lines from the hippopotamus and the whale meet first, and "
            "the line from the pig joins them further down, nearer to the root.")
def opening_plate(c):
    c.view(0, W, 0, H)
    pig, hippo, whale = (0.78, G), (2.38, G), (4.24, G + 0.36)
    c.segment((0.08, G - 0.01), (3.24, G - 0.01), color=tint("ink", 0.55), width=1.2)
    for k, y in enumerate((G + 0.92, G + 0.16, G + 0.04)):
        c.path([(3.32 + 0.03 * i, y + 0.018 * math.sin(i * 0.62 + k)) for i in range(64)], color=tint("series1", 0.45), width=1.0)
    animal(c, "pig", *pig, 1.12)
    animal(c, "hippo", *hippo, 1.42)
    animal(c, "whale", *whale, 1.72)
    for (x, _), n in ((pig, "pig"), (hippo, "hippopotamus"), (whale, "fin whale")):
        say(c, x, G - 0.16, n)
    top = G - 0.32
    n1, n0 = ((hippo[0] + whale[0]) / 2, 1.12), (2.18, 0.42)
    dark = tint("ink", 0.1)
    for a, b, wide in (((hippo[0], top), n1, 2.6), ((whale[0], top), n1, 2.6), (n1, n0, 3.4), ((pig[0], top), n0, 2.6)):
        pts = [(a[0] + (b[0] - a[0]) * (3 * t * t - 2 * t ** 3), a[1] + (b[1] - a[1]) * t) for t in [k / 40 for k in range(41)]]
        c.spline(pts, color=dark, width=wide, cap="round")
    c.segment(n0, (n0[0], 0.06), color=dark, width=4.2)
