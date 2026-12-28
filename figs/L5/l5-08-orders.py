"""L5, Chapter 8, fig:l5-08-orders (02-one-mark-each.md). Eight orders of insects, each with the mark in the accent."""

import numpy as np

from _l5_08 import CODE, SHADE, ant, beetle, cockroach, dragonfly, fly, grasshopper, head, moth, oval, put, say, shield_bug, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.50


def scales(c, x, y, r):
    """A piece of the wing under a lens: rows of scales like the tiles of a roof."""
    c.polygon(oval(x, y, r), fill=SHADE, color=None)
    d = r / 2.6
    for j in range(-3, 4):
        for i in range(-3, 4):
            a, b = x + (i + 0.5 * (j % 2)) * d, y + j * d * 0.72
            if np.hypot(a - x, b - y) < r * 0.80:
                t = np.linspace(np.pi, 2 * np.pi, 12)
                c.path(np.stack([a + 0.5 * d * np.cos(t), b + 0.62 * d * np.sin(t)], axis=1), color="accent", width=0.9)
    c.polygon(oval(x, y, r), fill=None, color="ink", width=1.1)


@figure("l5-08-orders", size=(W, H), aspect="equal",
        alt="Eight small drawings in two rows, each with the mark in red. Beetle: one straight line down the back. True bug: wing tips that cross. Fly: one pair of wings and two "
            "knobs. Ants, bees, wasps: a narrow waist. Moths and butterflies: scales on broad wings. Dragonflies: two huge eyes. Grasshoppers and crickets: thick hind legs. "
            "Cockroaches: a shield over the head.")
def orders(c):
    c.view(0, W, 0, H)
    names = [("Beetles", "one straight line"), ("True bugs", "tips that cross"), ("Flies", "one pair, two knobs"), ("Ants, bees, wasps", "a narrow waist"),
             ("Moths, butterflies", "scales on the wings"), ("Dragonflies", "two huge eyes"), ("Grasshoppers", "thick hind legs"), ("Cockroaches", "shield over the head")]
    for k, (name, mark) in enumerate(names):
        x, y = W * (k % 4 + 0.5) / 4, H - 0.66 - 1.76 * (k // 4)
        if k == 0:
            beetle(c, put(x, y, 0.98), hot=("line",))
        elif k == 1:
            shield_bug(c, put(x, y, 0.98), hot=("cross",))
        elif k == 2:
            fly(c, put(x, y - 0.02, 0.72), hot=("wings",))
        elif k == 3:
            ant(c, put(x, y - 0.06, 0.92), hot=("waist",))
        elif k == 4:
            moth(c, put(x - 0.03, y + 0.02, 0.92), 0.9)
            scales(c, x + 0.40, y - 0.27, 0.20)
        elif k == 5:
            dragonfly(c, put(x, y + 0.02, 0.86), 0.9, hot=("eyes",))
        elif k == 6:
            grasshopper(c, put(x - 0.02, y - 0.04, 1.0), hot=("legs",))
        else:
            cockroach(c, put(x, y - 0.03, 0.88), hot=("shield",))
        head(c, x, y - 0.70, name)
        say(c, x, y - 0.89, mark, color="accent")
