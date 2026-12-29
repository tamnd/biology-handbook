"""E4, Chapter 2, fig:e4-02-opening-plate (index.md). A piece of clay split along a layer: a leaf on one half and its print on
the other. Our own drawing of a leaf that never existed; it follows no single specimen."""

import numpy as np

from _e4_02 import CLAY, CLAY2, CLAY3, GREY, LAST, curve, lead, leaf, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45


def slab(c, pts, fill, thick=0.2, seed=0):
    """A flat piece of clay from above, with its broken front edge and the layers in it."""
    p = np.array(pts, float)
    low = p + np.array([0.0, -thick])
    c.polygon(curve(low, n=3, closed=True), fill=CLAY2, color="ink", width=0.8)
    for k in (0.75, 0.5, 0.25):
        c.polygon(curve(p + np.array([0.0, -thick * k]), n=3, closed=True), fill=tint("muted", 0.60 + 0.12 * (k == 0.5)), color=GREY, width=0.5)
    c.polygon(curve(p, n=3, closed=True), fill=fill, color="ink", width=1.0)


@figure("e4-02-opening-plate", size=(W, H), aspect="equal",
        alt="A split piece of grey clay, its two halves side by side like an open book. On the left "
            "lies a dark reddish leaf with a toothed edge, eight pairs of side veins and three small "
            "holes. On the right is its print, turned over as in a mirror, with the same three holes. "
            "A bar shows two centimetres.")
def plate(c):
    c.view(0, W, 0, H)
    slab(c, [(0.12, 0.92), (0.75, 0.62), (1.45, 0.72), (2.1, 0.60), (2.50, 0.86), (2.46, 1.6), (2.56, 2.3), (2.36, 2.86), (1.6, 2.98), (0.9, 2.84), (0.28, 2.92), (0.10, 2.2), (0.2, 1.5)], CLAY)
    slab(c, [(2.80, 0.84), (3.3, 0.62), (4.0, 0.74), (4.65, 0.60), (5.14, 0.88), (5.06, 1.5), (5.18, 2.2), (5.0, 2.9), (4.4, 2.82), (3.7, 2.98), (2.96, 2.88), (2.76, 2.3), (2.86, 1.6)], CLAY)
    bites = ((0.33, 0.13, 0.026), (0.52, -0.12, 0.034), (0.66, 0.09, 0.02))
    leaf(c, 0.62, 1.22, 1.93, 40, fill=LAST, bites=bites, ground=CLAY)
    leaf(c, 4.68, 1.22, 1.93, -40, flip=True, fill=CLAY3, vein=GREY, edge=GREY, bites=bites, ground=CLAY, bite_edge=GREY)
    say(c, 1.32, 3.24, "the leaf, a thin brown film")
    say(c, 3.96, 3.24, "its print in the clay above")
    lead(c, (0.84, 2.5), (0.95, 1.9))
    c.path([(2.02, 0.98), (2.42, 0.98)], color="ink", width=2.2)
    say(c, 0.84, 2.62, "a bite")
    c.text((2.22, 1.12), "2~cm", pos="center")
    say(c, 2.65, 0.18, "Each thin layer was the mud of one flood or one season.", color="mutedtext")
