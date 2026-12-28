"""F12, Chapter 8, fig:f12-08-opening-plate (index.md). The street before the house of the book."""

import numpy as np

from _f12_08 import CLAY, LEAF, POT, SKY, SLAB, SOIL, STEM, bird, blade, curve, dandelion, mower, oval, rect, say, stroke, tint, tree, turf, w, leaf
from bhb.figlib import figure

W, H = w(1), 3.55
WALK, KERB = 0.92, 0.26                      # the back and the front edge of the pavement
XL, XR, EAVE, TOP = 0.34, 2.46, 2.40, 3.12   # the walls, the eaves and the ridge of the house


@figure("f12-08-opening-plate", size=(W, H), aspect="equal",
        alt="A white house with a dark roof on a quiet street, with a pot plant in its window and a bird on the roof. On the pavement a round green tree grows out of a square of soil. "
            "A plant with a yellow flower stands in a crack beside the wall. At the right a push mower waits on a strip of grass with three small white flowers.")
def opening_plate(c):
    c.view(0, W, 0, H)
    rect(c, 0, WALK, W, H, SKY)
    # the house
    rect(c, XL, WALK, XR, EAVE, "white")
    c.polygon([(XL, EAVE), ((XL + XR) / 2, TOP - 0.05), (XR, EAVE)], fill="white", color=None)
    c.path([(XL, WALK), (XL, EAVE)], color="ink", width=3.4)
    c.path([(XR, WALK), (XR, EAVE)], color="ink", width=3.4)
    c.path([(XL - 0.24, EAVE - 0.08), ((XL + XR) / 2, TOP), (XR + 0.24, EAVE - 0.08)], color="ink", width=5.0)
    rect(c, 0.62, WALK, 1.10, 1.98, tint(CLAY, 0.30), "ink", 1.2)
    c.circle((1.02, 1.42), 0.025, fill="ink", color=None)
    rect(c, 1.46, 1.42, 2.12, 2.02, tint("muted", 0.80), "ink", 1.2)
    c.path([(1.40, 1.42), (2.18, 1.42)], color="ink", width=2.8)
    for a, s in ((58, 0.27), (90, 0.31), (122, 0.27), (24, 0.21), (156, 0.21)):
        leaf(c, (1.79, 1.58), a, s, width=0.6)
    c.polygon([(1.69, 1.60), (1.72, 1.44), (1.86, 1.44), (1.89, 1.60)], fill=POT, color="ink", width=0.9)
    bird(c, 1.86, 2.86, 0.95)
    # the pavement: rows of slabs, then the kerb and the road
    rect(c, 0, KERB, 4.02, WALK, tint(SLAB, 0.45))
    for y in (KERB, 0.56, WALK):
        c.path([(0, y), (4.02, y)], color="ink", width=0.8)
    for x in np.arange(0.50, 4.0, 0.62):
        c.path([(x, 0.56), (x, WALK)], color="ink", width=0.7)
    for x in np.arange(0.19, 4.0, 0.62):
        c.path([(x, KERB), (x, 0.56)], color="ink", width=0.7)
    # the lawn
    rect(c, 4.02, KERB, W, WALK, tint(LEAF, 0.35), "ink", 0.8)
    for y, k in ((0.84, 1), (0.66, 2), (0.48, 3), (0.32, 4)):
        turf(c, 4.08, W - 0.03, y, 0.10, f"plate{k}", 0.055)
    rect(c, 0, 0.13, W, KERB, tint("ink", 0.62), "ink", 0.8)
    rect(c, 0, 0.0, W, 0.13, tint("ink", 0.35))
    # the tree with its square of soil
    c.polygon([(2.86, 0.50), (3.60, 0.50), (3.54, 0.74), (2.92, 0.74)], fill=SOIL, color="ink", width=0.9)
    tree(c, 3.23, 0.62, 1.72, 0.74, "plate", 1.1, 0.16)
    # the weed in the crack at the wall
    dandelion(c, 1.32, WALK + 0.01, 0.24, 0.32, 0.7, 0.03)
    # the lawn: three daisies and a mower
    for x, y in ((4.18, 0.45), (4.45, 0.36), (4.80, 0.32)):
        stroke(c, curve([(x, y), (x + 0.01, y + 0.08), (x, y + 0.16)], 9), STEM, 1.2)
        for a in range(0, 360, 45):
            c.polygon(oval(x + 0.042 * np.cos(np.radians(a)), y + 0.17 + 0.042 * np.sin(np.radians(a)), 0.024, n=10), fill="white", color="ink", width=0.35)
        c.circle((x, y + 0.17), 0.022, fill="#E9B93A", color=None)
    mower(c, 4.86, 0.60, 0.85)
    say(c, 4.66, 1.62, "a lawn")
    say(c, 3.23, 3.32, "a tree")
    say(c, 2.12, 3.26, "a bird")
