"""E4, Chapter 2, fig:e4-02-leaf-to-stone (mech:e4-02-leaf-to-stone, 03-a-leaf-in-river-clay.md). Four steps from a leaf on the
water to a leaf in a split stone. Not to scale; the order of the steps is the content."""

import numpy as np

from _e4_02 import CLAY, CLAY2, CLAY3, GREY, LAST, SEA, box, curve, flat_leaf, layers, leaf, say, w
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e4-02-leaf-to-stone
W, H = w(1), 2.35
PW = 1.24


@figure("e4-02-leaf-to-stone", size=(W, H), aspect="equal",
        alt="Four pictures in a row. One: a leaf sinks through the water of a quiet river bend onto mud. Two: a new layer of fine clay covers the leaf, and small clay grains stick to its surface. Three: many layers lie on"
            " top, arrows press down, and the leaf is a thin film. Four: a block of stone is split along the layer, and the leaf shows on its face.")
def strip(c):
    c.view(0, W, 0, H)
    y0, top = 0.72, 2.24
    xs = [0.02 + k * (PW + 0.103) for k in range(4)]
    for k in range(3):
        c.arrow((xs[k] + PW + 0.005, 1.45), (xs[k + 1] - 0.005, 1.45), color="ink", width=0.9)
    x = xs[0]                                                      # it lands
    box(c, x, y0, x + PW, top - 0.12, SEA)
    layers(c, x, x + PW, [y0 + 0.16, y0 + 0.3], [CLAY2, CLAY], y0)
    c.path([(x, top - 0.12), (x + PW, top - 0.12)], color="water", width=1.1)
    leaf(c, x + 0.34, y0 + 0.92, 0.62, -20, fill=LAST, width=0.6, pairs=5)
    c.path(curve([(x + 0.62, y0 + 0.66), (x + 0.52, y0 + 0.58), (x + 0.68, y0 + 0.49), (x + 0.6, y0 + 0.36)]), color="ink", width=0.9, arrow="->")
    x = xs[1]                                                      # it is covered
    box(c, x, y0, x + PW, top - 0.12, SEA)
    layers(c, x, x + PW, [y0 + 0.16, y0 + 0.3, y0 + 0.58], [CLAY2, CLAY, CLAY3], y0)
    c.path([(x, top - 0.12), (x + PW, top - 0.12)], color="water", width=1.1)
    flat_leaf(c, x + 0.2, y0 + 0.315, 0.84, thick=0.05, droop=0.5)
    rng = np.random.default_rng(4)
    for _ in range(46):
        u, v = x + 0.06 + 1.12 * rng.random(), y0 + 0.66 + 0.68 * rng.random()
        c.path([(u - 0.02, v), (u + 0.02, v + 0.006)], color="muted", width=1.1)
    top_of = lambda u: y0 + 0.36 + 0.021 * np.sin(2.4 * np.pi * (u - 0.2) / 0.84)  # noqa: E731
    for u in np.linspace(0.27, 0.98, 13):
        c.path([(x + u - 0.018, top_of(u)), (x + u + 0.018, top_of(u))], color="ink", width=1.3)
    x = xs[2]                                                      # it is squeezed
    layers(c, x, x + PW, [y0 + 0.13, y0 + 0.24, y0 + 0.34, y0 + 0.5, y0 + 0.66, y0 + 0.8, y0 + 0.98, y0 + 1.12], [CLAY2, CLAY, CLAY3, CLAY2, CLAY, CLAY2, CLAY3, CLAY], y0, wave=0.007)
    flat_leaf(c, x + 0.2, y0 + 0.243, 0.84, thick=0.02, width=0.5)
    for u in (0.3, 0.62, 0.94):
        c.arrow((x + u, top + 0.06), (x + u, top - 0.22), color="ink", width=1.3)
    x = xs[3]                                                      # it is found
    low = np.array([(0.02, 0.3), (0.5, 0.14), (1.2, 0.3), (1.12, 0.62), (0.7, 0.76), (0.1, 0.66)])
    a = np.array([x, y0])
    for d in (-0.14, -0.09, -0.045):
        c.polygon(low + a + np.array([0, d]), fill=CLAY2, color=GREY, width=0.5)
    c.polygon(low + a, fill=CLAY, color="ink", width=0.9)
    leaf(c, x + 0.3, y0 + 0.36, 0.66, 14, fill=LAST, width=0.55, pairs=5)
    up = np.array([(0.12, 1.02), (0.62, 0.92), (1.16, 1.06), (1.1, 1.36), (0.66, 1.44), (0.16, 1.34)])
    for d in (-0.12, -0.08, -0.04):
        c.polygon(up + a + np.array([0, d]), fill=CLAY2, color=GREY, width=0.5)
    c.polygon(up + a, fill=CLAY, color="ink", width=0.9)
    for k, t in enumerate((["It sinks to", "quiet mud"], ["Fine clay", "covers it"], ["The layers", "squeeze it"], ["The stone", "is split"])):
        say(c, xs[k] + PW / 2, 0.5, [f"{k + 1}~~{t[0]}", t[1]])
