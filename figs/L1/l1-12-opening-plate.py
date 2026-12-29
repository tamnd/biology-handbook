"""L1, Chapter 12, fig:l1-12-opening-plate (index.md). One slope in the first summer after a fire and thirty-five years
later. Our own drawing; it shows no real place."""

import numpy as np

from _l1_12 import ASH, CODE, SOIL, lump, pine, say, seedling, snag, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
TRUNKS = [0.30, 0.86, 1.36, 1.98, 2.55, 3.06, 3.70, 4.28, 4.92]


def slope(x, base):
    return base + 0.26 * x / W + 0.05 * np.sin(1.4 * x)


def hill(c, base, floor, fill):
    x = np.linspace(0, W, 60)
    c.polygon([(0, floor), *zip(x, slope(x, base), strict=True), (W, floor)], fill=fill, color=None)
    c.path(np.stack([x, slope(x, base)], axis=1), color="ink", width=1.0)


@figure("l1-12-opening-plate", size=(W, H), aspect="equal",
        alt="Two drawings of the same gentle slope, one above the other. The upper one, the first summer, shows nine bare black trunks standing on grey ground, with a few tiny green"
            " seedlings at their feet. The lower one, thirty-five years later, shows a close row of many young green pines on the same slope. Three grey fallen trunks lie between them,"
            " and one dead trunk still stands.")
def opening_plate(c):
    c.view(0, W, 0, H)
    g = sh.rng("plate", 1)
    top = 1.98
    hill(c, top, 1.80, ASH)
    for k, x in enumerate(TRUNKS):
        snag(c, x, slope(x, top) - 0.03, 0.98 + g.uniform(-0.12, 0.12), key=f"u{k}", lean=g.uniform(-0.05, 0.05), twigs=6)
    for x in (0.55, 1.12, 1.62, 1.75, 2.28, 2.82, 3.36, 3.48, 4.02, 4.60, 4.72):
        seedling(c, x, slope(x, top) - 0.05, 0.10)
    say(c, 0.02, 3.42, "the first summer", pos="right")

    low = 0.16
    hill(c, low, 0.0, tint("plastid", 0.86))
    grey = tint("ink", 0.55)
    snag(c, 3.72, slope(3.72, low), 1.02, fill=grey, key="old", twigs=6, lean=0.04)
    for k, x in enumerate(np.linspace(0.14, W - 0.12, 25)):
        if abs(x - 3.72) < 0.09:
            continue
        pine(c, x, slope(x, low) - 0.01 + g.uniform(0, 0.03), g.uniform(0.58, 0.84), half=0.115, key=f"y{k}", bare=0.30, width=0.5)
    for x, long, tilt in ((0.62, 0.72, 0.03), (2.30, 0.80, 0.02), (4.25, 0.70, 0.02)):
        y = slope(x, low) - 0.09
        c.polygon([(x, y - 0.028), (x + long, y + tilt - 0.012), (x + long, y + tilt + 0.012), (x, y + 0.028)], fill=grey, color="ink", width=0.6)
    say(c, 0.02, 1.52, "thirty-five years later", pos="right")
