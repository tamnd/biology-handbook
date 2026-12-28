"""A1, Chapter 2, fig:a1-02-opening-plate (index.md). A stone lifted in a rock pool, and the animal under it from above and from below."""

import numpy as np

from _a1_02 import SHADE, say, scaleworm_above, scaleworm_below, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5


def weed(c, x, y, tall, lean, seed):
    rs = sh.rng("weed", seed)
    for k in range(4):
        d = (k - 1.5) * 0.07
        t = np.linspace(0, 1, 8)
        px = x + d + (lean + d) * t**1.5 + 0.035 * np.sin(5 * t + rs.uniform(0, 6))
        c.polygon(sh.tube(np.stack([px, y + tall * (0.8 + 0.2 * rs.uniform()) * t], axis=1), 0.05 * (1.15 - t)), fill=tint("ink", 0.62), color=None)


@figure("a1-02-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing in three parts. At the top a rock pool on the shore with seaweed. A stone is tilted up, and a small oval animal clings to its "
            "lower side. Below, two large views of the animal. From above: two rows of twelve overlapping scales cover the body, and five "
            "feelers stand at one end. From below: 26 rings, each with one pair of short feet with bristles, and a mouth near the end with the feelers.")
def plate(c):
    c.view(0, W, 0, H)
    # the pool
    y0 = 1.98
    c.polygon([(0.02, y0), (W - 0.02, y0), (W - 0.02, 3.03), (0.02, 3.03)], fill=tint("muted", 0.90), color=None)
    c.spline([(0.02, 3.03), (0.6, 3.05), (1.2, 3.02), (1.9, 3.05), (2.7, 3.02), (3.5, 3.05), (4.3, 3.02), (W - 0.02, 3.04)], color="muted", width=0.9)
    rock = [(0.02, y0), (0.02, 3.42), (0.26, 3.40), (0.45, 3.12), (0.62, 2.76), (0.95, 2.36), (1.40, 2.20), (2.10, 2.16), (2.9, 2.18), (3.6, 2.15), (4.3, 2.22), (4.70, 2.46),
            (4.92, 2.95), (5.05, 3.36), (W - 0.02, 3.44), (W - 0.02, y0)]
    c.polygon(sh.spline(rock[1:-1], 6).tolist() + [rock[-1], rock[0]], fill=tint("ink", 0.72), color="ink", width=0.8)
    weed(c, 0.98, 2.33, 0.50, -0.04, 1)
    weed(c, 4.50, 2.32, 0.60, -0.16, 2)
    weed(c, 4.18, 2.20, 0.40, 0.05, 3)
    stone = np.array([(1.62, 2.22), (1.80, 2.62), (2.15, 2.98), (2.60, 3.22), (3.00, 3.28), (3.12, 3.10), (2.86, 2.86), (2.46, 2.62), (2.10, 2.36), (1.82, 2.19)])
    c.spline(stone, closed=True, fill=tint("ink", 0.50), color="ink", width=1.0)
    scaleworm_above(c, 2.60, 2.665, 0.50, angle=33, fill="accent", width=0.3)
    c.path([(3.30, 2.60), (2.90, 2.70)], color="ink", width=0.6)
    say(c, 3.32, 2.60, "the animal", pos="right")
    c.path([(1.72, 2.86), (2.02, 2.72)], color="ink", width=0.6)
    say(c, 1.70, 2.86, "stone", pos="left")
    # the two views
    for x, name in ((1.31, "from above"), (3.96, "from below")):
        say(c, x, 1.78, name)
    scaleworm_above(c, 1.25, 1.02, 2.18, fill=SHADE, edge="accent", width=0.9)
    scaleworm_below(c, 3.90, 1.02, 2.18, edge="accent", feet=SHADE, width=0.9)
    for x in (1.25, 3.90):
        c.segment((x - 1.09, 0.42), (x + 1.09, 0.42), color="ink", width=1.0)
        for d in (-1.09, 1.09):
            c.segment((x + d, 0.38), (x + d, 0.46), color="ink", width=1.0)
        say(c, x, 0.24, "up to 5 cm")
