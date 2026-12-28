"""L5, Chapter 11, fig:l5-11-opening-plate (index.md). A pond cut open from the side, with who lives where."""

import numpy as np

from _l5_11 import CODE, LEAF, MUD, PALE, STEM, WATER, dragonfly, duckweed, flea, head, leaf, line, mayfly, oarbug, plant, put, say, skater, slater, snail, tadpole, tray, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H, TOP = w(1), 3.55, 2.66


@figure("l5-11-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a pond cut open from the side. On the surface a pond skater stands with spread legs. In the open water are three dots with arms, the water fleas, and a"
            " backswimmer that hangs on its back. On the right grow water plants, with a mayfly larva and a water snail on them and a tadpole beside them. On the mud at the"
            " bottom walk a dragonfly larva and a water slater. Duckweed floats at the right edge. On the bank stands a white tray.")
def plate(c):
    c.view(0, W, 0, H)
    bed = sh.spline([(0.98, TOP), (1.16, 1.75), (1.42, 0.92), (1.85, 0.62), (3.0, 0.52), (4.2, 0.55), (W, 0.66)], 10)
    c.polygon(np.vstack([[(0.90, TOP)], [(W, TOP)], bed[::-1]]), fill=WATER, color=None)
    c.polygon(np.vstack([[(0, 0)], [(0, TOP + 0.06)], [(0.90, TOP + 0.06)], bed, [(W, 0)]]), fill=MUD, color=None)
    c.path(np.vstack([[(0, TOP + 0.06)], [(0.90, TOP + 0.06)], bed]), color="ink", width=1.2)
    c.path([(0.98, TOP), (W, TOP)], color="water", width=1.8)
    for x in np.linspace(0.05, 0.84, 9):
        c.path([(x, TOP + 0.06), (x + 0.03, TOP + 0.15)], color=STEM, width=1.0)
    tray(c, 0.45, TOP + 0.14, 0.72, 0.13)
    for x, y0, y1, lean in ((3.72, 0.55, 2.52, -0.04), (4.08, 0.55, 2.15, 0.05), (4.98, 0.60, 2.40, 0.04)):
        plant(c, x, y0, y1, lean, n=9, size=0.21)
    duckweed(c, 4.68, TOP, 1.0, 5)
    skater(c, put(2.05, TOP, 0.78))
    for x, y, a in ((1.62, 2.18, 12), (1.92, 1.98, -15), (1.68, 1.80, 5)):
        flea(c, put(x, y, 0.17, a), 0.5, inner=False)
    oarbug(c, put(2.86, 1.98, 0.62, -14), True, True, 0.9)
    mayfly(c, put(3.78, 1.56, 0.50, 8), 0.8)
    snail(c, put(4.12, 2.22, 0.42), 0.8)
    tadpole(c, put(4.58, 1.55, 0.40), 0.8)
    dragonfly(c, put(2.05, 0.90, 0.56, -72), 0.9)
    slater(c, put(3.28, 0.70, 0.36, 80), 0.7)
    for a, b in (((2.62, 0.55), (2.86, 0.62)), ((3.95, 0.57), (4.16, 0.53)), ((4.42, 0.58), (4.62, 0.64))):
        c.polygon(leaf(a, b, 0.07), fill=PALE, color="ink", width=0.6)
    head(c, 1.13, 3.42, "surface", "right")
    head(c, 1.42, 1.34, "open water", "right")
    head(c, 4.60, 0.86, "plants")
    head(c, 0.52, 1.20, "mud")
    say(c, 2.05, 3.13, "pond skater")
    say(c, 2.02, 2.22, "water fleas", "right")
    say(c, 2.86, 1.62, "backswimmer")
    say(c, 3.52, 1.17, "mayfly larva", "left")
    say(c, 4.28, 2.86, "water snail", "left")
    say(c, 4.55, 1.24, "tadpole")
    say(c, 2.05, 0.30, "dragonfly larva")
    say(c, 3.45, 0.30, "water slater")
    say(c, 4.92, 2.86, "duckweed")
    say(c, 0.45, 3.13, "tray")
    c.path([(3.92, 2.77), (4.10, 2.36)], color="ink", width=0.6)
    c.path([(3.40, 1.26), (3.68, 1.45)], color="ink", width=0.6)
