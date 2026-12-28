"""F12, Chapter 7, fig:f12-07-opening-plate (index.md). One window and one balcony with the guests of a whole day in one picture."""

import numpy as np

from _f12_07 import (CLEAR, FAINT, LIGHT, PALE, RED, SHADE, SOFT, ant, bee, box, closed, flower, gecko, glass, housefly, hoverfly, leaf, line, mosquito, moth, oval,
                     pail, pot, put, spider, w, wasp)
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55


@figure("f12-07-opening-plate", size=(W, H), aspect="equal",
        alt="A kitchen window open to a balcony. On the sill: a bee on a potted flower, a hoverfly in the air beside it, a wasp on the rim of a glass "
            "of sweet drink, three ants in a line, a fly on a slice of melon. A moth circles a lamp, and a gecko sits on the wall below it. Outside, "
            "a mosquito above a bucket of water. A small spider hangs in the upper corner.")
def plate(c):
    c.view(0, W, 0, H)
    X0, X1, Y0, Y1 = 0.22, 3.98, 0.62, 3.38
    box(c, 0.02, 0.02, W - 0.02, H - 0.02, fill=PALE, width=0.7, color="muted")
    # the opening of the window and the balcony behind it
    box(c, X0, Y0, X1, Y1, fill="white", width=2.2)
    c.polygon([(X0, Y0), (X1, Y0), (X1, 1.12), (X0, 1.12)], fill=FAINT, color=None)
    c.path([(X0, 1.12), (X1, 1.12)], color="ink", width=0.7)
    for x in np.arange(X0 + 0.16, X1 - 0.03, 0.20):
        c.path([(x, 1.12), (x, 1.92)], color="muted", width=1.1)
    box(c, X0, 1.90, X1, 1.98, fill=PALE, width=0.8)
    # the bucket on the balcony and the mosquito
    pail(c, 3.42, 0.86, 0.62, 0.62)
    mosquito(c, put(3.36, 2.26, 0.60), 0.9, mark=False)
    # the sill
    box(c, 0.08, 0.46, 4.12, 0.64, fill="white", width=1.2)
    box(c, 0.16, 0.34, 4.04, 0.46, fill=LIGHT, width=1.0)
    # the spider in the upper corner, with a few threads
    for a in ((X0, 2.62), (X0 + 0.26, 2.52), (X0 + 0.62, 2.74), (X0 + 0.80, Y1)):
        c.path([(X0, Y1), a], color="muted", width=0.5)
    for f in (0.35, 0.62, 0.88):
        pts = [np.array((X0, Y1)) + f * (np.array(a) - (X0, Y1)) for a in ((X0, 2.62), (X0 + 0.26, 2.52), (X0 + 0.62, 2.74), (X0 + 0.80, Y1))]
        c.path(pts, color="muted", width=0.5)
    spider(c, put(0.57, 2.98, 0.36, 20), 0.6, mark=False)
    # the pot with flowers, the bee and the hoverfly
    for x, y in ((0.50, 1.62), (0.86, 1.98), (1.22, 1.56)):
        line(c, (0.86, 1.14), ((x + 0.86) / 2, (y + 1.10) / 2), (x, y), width=1.2)
    for m in (-1, 1):
        leaf(c, (0.86, 1.16), (0.86 + m * 0.46, 1.27), 0.10)
        leaf(c, (0.86, 1.30), (0.86 + m * 0.30, 1.52), 0.08)
    pot(c, 0.86, 0.64, 0.66, 0.52)
    flower(c, 0.50, 1.62, 0.15)
    flower(c, 1.22, 1.56, 0.15)
    flower(c, 0.86, 1.98, 0.17)
    bee(c, put(0.92, 2.23, 0.52), 0.8, mark=True)
    hoverfly(c, put(1.66, 2.20, 0.46, 20), 0.75, mark=False)
    # the glass with the wasp on its rim
    glass(c, 1.92, 0.64, 0.46, 0.74)
    wasp(c, put(2.10, 1.555, 0.52), 0.8, mark=False)
    # the melon with the fly
    c.polygon(closed((2.40, 0.70), (2.86, 0.645), (3.30, 0.72), (3.22, 0.90), (2.86, 1.06), (2.48, 0.90)), fill=LIGHT, color="ink", width=1.0)
    c.polygon(closed((2.47, 0.76), (2.86, 0.71), (3.23, 0.77), (3.15, 0.89), (2.86, 0.995), (2.55, 0.88)), fill=SHADE, color="ink", width=0.7)
    for x, y in ((2.60, 0.82), (2.70, 0.88), (3.08, 0.86), (3.13, 0.80), (2.63, 0.76), (3.03, 0.77)):
        c.polygon(oval(x, y, 0.022, 0.012, 60), fill="ink", color=None)
    housefly(c, put(2.86, 0.90, 0.40, 70), 0.65, mark=False)
    # three ants on the edge of the sill
    for x in (2.72, 3.12, 3.52):
        ant(c, put(x, 0.545, 0.33), 0.6, mark=False)
    # the lamp on the wall, the moth on its circle and the gecko
    lx, ly = 4.72, 2.84
    ring = np.linspace(np.radians(205), np.radians(-55), 60)
    c.path(np.stack([lx + 0.50 * np.cos(ring), ly + 0.50 * np.sin(ring)], axis=1), color="accent", width=1.0, dash="dashed")
    c.path([(lx, H - 0.03), (lx, ly + 0.14)], color="ink", width=1.4)
    c.circle((lx, ly - 0.06), 0.125, fill="white", color="ink", width=0.9)
    c.polygon([(lx - 0.24, ly - 0.03), (lx - 0.10, ly + 0.17), (lx + 0.10, ly + 0.17), (lx + 0.24, ly - 0.03)], fill=SOFT, color="ink", width=1.0)
    moth(c, put(lx - 0.33, ly - 0.43, 0.44, 35), 0.65, mark=False)
    gecko(c, put(4.74, 1.50, 1.05, 12), 1.0, mark=False)
