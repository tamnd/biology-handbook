"""L5, Chapter 11, fig:l5-11-tray (01-a-white-tray.md). A white tray from above, with the animals of minute five."""

import numpy as np

from _l5_11 import CODE, FAINT, LEAF, PALE, WATER, closed, dragonfly, flea, leaf, line, mayfly, oval, put, say, slater, snail, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.75
DOTS = [(0.62, 0.62), (0.80, 0.50), (0.97, 0.66), (1.16, 0.55), (0.74, 0.76), (1.24, 0.70), (1.02, 0.84), (1.40, 0.53)]


@figure("l5-11-tray", size=(W, H), aspect="equal",
        alt="A drawing of a white tray seen from above, with a wet teaspoon at its side. In the tray are a dragonfly larva with six legs and large eyes, a slim mayfly larva with"
            " three tail threads, a coiled water snail, a flat water slater with many legs, two pieces of leaf and a group of small dots, the water fleas. A ring marks one water"
            " flea, and a larger ring outside the tray shows it under the lens.")
def tray_above(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.04, 0.10, 3.62, 2.68, 0.20, color="ink", width=1.4, fill="white")
    c.rounded_rect(0.18, 0.24, 3.48, 2.54, 0.14, color="muted", width=0.8, fill=WATER)
    c.polygon(leaf((1.72, 2.16), (2.12, 2.36), 0.20), fill=PALE, color="ink", width=0.7)
    c.path([(1.72, 2.16), (2.12, 2.36)], color="ink", width=0.5)
    c.polygon(leaf((2.92, 0.62), (3.30, 0.44), 0.17), fill=PALE, color="ink", width=0.7)
    c.path([(2.92, 0.62), (3.30, 0.44)], color="ink", width=0.5)
    dragonfly(c, put(0.84, 1.75, 0.95, 28), 1.0)
    mayfly(c, put(2.72, 1.80, 0.86, -62), 1.0)
    snail(c, put(2.30, 0.71, 0.52), 0.9)
    slater(c, put(1.72, 1.38, 0.52, -58), 0.9)
    for k, (x, y) in enumerate(DOTS):
        flea(c, put(x, y, 0.10, 40 * k), 0.35, inner=False)
    c.circle((1.24, 0.70), 0.095, color="accent", width=1.6)
    c.circle((4.45, 1.82), 0.72, color="ink", width=2.4, fill="white")
    flea(c, put(4.47, 1.76, 1.02), 1.2)
    c.path([(1.33, 0.73), (3.84, 1.44)], color="accent", width=0.9, dash="dashed")
    say(c, 0.92, 1.12, "dragonfly larva")
    say(c, 2.80, 2.33, "mayfly larva")
    say(c, 2.30, 0.41, "water snail")
    say(c, 1.90, 1.80, "water slater")
    say(c, 0.94, 0.345, "water fleas")
    say(c, 4.45, 0.95, "under the lens")
    bowl = np.array([4.12, 0.42])
    c.path([bowl + [0.20, 0.0], (5.14, 0.36)], color="ink", width=4.2)
    c.path([bowl + [0.20, 0.0], (5.14, 0.36)], color="white", width=2.4)
    c.polygon(oval(*bowl, 0.24, 0.155), fill="white", color="ink", width=1.2)
    c.polygon(oval(*bowl, 0.18, 0.105), fill=WATER, color="muted", width=0.6)
