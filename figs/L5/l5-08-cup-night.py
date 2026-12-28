"""L5, Chapter 8, fig:l5-08-cup-night (05-a-cup-in-the-soil.md). The four parts of one night of a dry pitfall trap, one panel for each
step of mech:l5-08-cup-night."""

import numpy as np

from _l5_08 import CLAY, CODE, GREY, LIGHT, bark, leaf, moon, oval, put, rect, side_beetle, snail, stone, walls, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4  # one panel for each step of mech:l5-08-cup-night
W, H = 2.55, 1.42
G, X = 0.66, 1.28
NIGHT = tint("ink", 0.30)


def ground(c, hole=True):
    cup = walls(X, G, 0.25, 0.18, 0.46) if hole else []
    c.polygon([(0, G), *cup, (W, G), (W, 0), (0, 0)], fill=LIGHT, color=None)
    c.path([(0, G), *cup[:1]] if hole else [(0, G), (W, G)], color="ink", width=1.1)
    if hole:
        c.path([cup[-1], (W, G)], color="ink", width=1.1)
        c.polygon(cup, fill="white", color=None)
        c.path(cup, color="ink", width=1.5)
        bark(c, X, G - 0.44, 0.30, 0, 0.8)


def cover(c):
    for m in (-1, 1):
        stone(c, X + 0.42 * m, G, 0.07, 0.085)
    rect(c, X - 0.55, G + 0.17, X + 0.55, G + 0.23, fill=CLAY, color="ink", width=0.9)


@figure("l5-08-cup-night", size=(w(1), 3.35), panels=PANELS, cols=2,
        alt="Four panels. Panel 1, evening: a low red sun, a cup in the soil under a cover. Panel 2, night: a dark sky with a crescent moon, a beetle at the rim and one beetle in the "
            "cup, a snail beside it that does not move. Panel 3, morning: the cup lies on its side by a leaf, and two beetles walk away. Panel 4, closed: flat ground with a leaf.")
def cup_night(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
    t = np.linspace(0, np.pi, 40)
    a.polygon(np.stack([0.34 + 0.19 * np.cos(t), G + 0.19 * np.sin(t)], axis=1), fill="accent", color=None)
    for k in range(5):
        u = np.pi * (k + 0.5) / 5
        a.segment((0.34 + 0.25 * np.cos(u), G + 0.25 * np.sin(u)), (0.34 + 0.34 * np.cos(u), G + 0.34 * np.sin(u)), color="accent", width=1.1)
    ground(a)
    cover(a)
    a.caption = "evening"

    rect(b, 0, G, W, H, fill=NIGHT, color=None)
    moon(b, 0.36, 1.16, 0.13)
    for x, y in ((0.80, 1.26), (1.22, 1.12), (1.62, 1.30), (2.02, 1.14), (2.36, 1.28), (0.14, 0.92)):
        b.circle((x, y), 0.012, fill="white", color=None)
    ground(b)
    cover(b)
    side_beetle(b, put(X - 0.75, G + 0.01, 0.30), 0.8, fill="ink", limb="white")
    b.arrow((X - 0.50, G + 0.055), (X - 0.27, G + 0.055), color="white", width=0.9)
    side_beetle(b, put(X - 0.01, G - 0.38, 0.24), 0.7, fill="ink")
    snail(b, put(2.20, G + 0.01, 0.36), 0.9, fill="white")
    b.caption = "night"

    ground(d, hole=False)
    q = put(0.62, G + 0.21, 0.92, 90)
    d.polygon(q([(-0.20, 0.25), (-0.15, -0.21), (0.15, -0.21), (0.20, 0.25)]), fill="white", color="ink", width=1.3)
    d.polygon(oval(0.39, G + 0.21, 0.05, 0.19), fill=GREY, color="ink", width=1.1)
    d.caption = "morning"
    side_beetle(d, put(1.22, G + 0.01, 0.32), 0.8)
    side_beetle(d, put(1.72, G + 0.01, 0.30), 0.8)
    leaf(d, 2.14, G + 0.20, 0.72, 24)

    ground(e, hole=False)
    leaf(e, 1.34, G + 0.09, 0.74, 5)
    e.caption = "closed"
