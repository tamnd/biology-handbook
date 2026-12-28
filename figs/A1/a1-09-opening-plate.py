"""A1, Chapter 9, fig:a1-09-opening-plate (index.md). Moss from a wall, a dish of rain water, and the drop under a lens."""

import numpy as np

from _a1_09 import GREY, PALE, SHADE, STONE, WATER, bear, moss, oval, s_worm, say, w, wheel_animal
from bhb.figlib import figure

W, H = w(1), 3.2


@figure("a1-09-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing in three parts. On the left a cushion of moss on a stone wall, with a small piece taken out. In the middle the piece lies upside down in a shallow dish of "
            "water. On the right a large circle shows a drop of this water. Three small animals are in it: a plump one with short legs, a smooth thin one bent like the letter S, "
            "and one like a trumpet with two wheels of fine hairs at its wide end.")
def plate(c):
    c.view(0, W, 0, H)
    # the wall
    say(c, 0.68, H - 0.40, "moss on a wall")
    for x0, y0, x1, y1 in ((0.03, 1.06, 0.62, 1.50), (0.65, 1.06, 1.36, 1.50), (0.03, 0.62, 0.98, 1.03), (1.01, 0.62, 1.36, 1.03), (0.03, 0.16, 0.44, 0.59), (0.47, 0.16, 1.36, 0.59)):
        c.rounded_rect(x0, y0, x1, y1, 0.07, fill=STONE, color="ink", width=0.8)
    moss(c, 0.70, 1.49, 0.58, 0.62, seed="wall", gap=(0.10, 0.36, 0.14), shoots=64)
    # the dish
    x, y = 2.13, 1.30
    say(c, x, H - 0.40, "one night in water")
    c.arrow((1.30, 2.15), (1.70, 1.90), color="ink", width=1.3)
    c.polygon([(x - 0.55, y), (x + 0.55, y), (x + 0.55, y + 0.24), (x - 0.55, y + 0.24)], fill=WATER, color=None)
    c.segment((x - 0.55, y + 0.24), (x + 0.55, y + 0.24), color="muted", width=0.9)
    moss(c, x, y + 0.38, 0.20, 0.34, seed="piece", down=True, shoots=16)
    c.polygon([(x - 0.21, y + 0.36), (x + 0.21, y + 0.37), (x + 0.17, y + 0.44), (x + 0.05, y + 0.42), (x - 0.06, y + 0.46), (x - 0.18, y + 0.43)], fill="ink", color="ink", width=0.4)
    c.path([(x - 0.58, y + 0.42), (x - 0.56, y - 0.03), (x + 0.56, y - 0.03), (x + 0.58, y + 0.42)], color="ink", width=1.6)
    c.segment((1.44, y - 0.05), (2.72, y - 0.05), color="muted", width=0.9)
    # the drop under the lens
    X, Y, R = 4.02, 1.52, 1.23
    c.path([(x + 0.36, y + 0.10), (X - R * 0.80, Y + R * 0.60)], color="muted", width=0.7)
    c.path([(x + 0.36, y + 0.10), (X - R * 0.80, Y - R * 0.60)], color="muted", width=0.7)
    c.circle((x + 0.36, y + 0.10), 0.055, fill="white", color="ink", width=1.0)
    c.polygon(oval(X, Y, R, n=96), fill=WATER, color="ink", width=1.8)
    say(c, X, H - 0.16, "a drop, much larger")
    wheel_animal(c, X + 0.68, Y + 0.18, 0.78, fill=PALE, width=0.9)
    c.polygon(np.array([(-0.17, -0.02), (-0.10, 0.10), (0.05, 0.12), (0.17, 0.02), (0.12, -0.12), (-0.08, -0.12)]) + (X + 0.68, Y - 0.30), fill=STONE, color="ink", width=0.8)
    s_worm(c, X - 0.18, Y + 0.66, 1.16, wide=0.055, fill=GREY, edge="ink", width=0.7, tall=0.15)
    bear(c, X - 0.24, Y - 0.30, 1.12, fill=SHADE, edge="accent", width=1.2)
