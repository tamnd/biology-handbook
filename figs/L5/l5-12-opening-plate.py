"""L5, Chapter 12, fig:l5-12-opening-plate (index.md). A lawn with patches of daisies, and a square in the air. Our own
drawing."""

import numpy as np

from _l5_12 import BLUE, CODE, GREEN, WOOD, daisy, grass, lines, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
HORIZON = 2.05
CLEAR = ((0.35, 1.45, 0.7, 1.05), (3.5, 4.7, 1.05, 1.55))         # no grass under a label


@figure("l5-12-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a lawn in a park. White daisies grow in three patches, with grass between them. A square frame"
            " hangs in the air above the lawn, and a dashed line shows its path from the front edge. Labels read: the"
            " square, daisies, and where will it land?")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, HORIZON), (W, HORIZON), (W, H), (0, H)], fill=tint(BLUE, 0.88), color=None)
    c.polygon([(0, 0), (W, 0), (W, HORIZON), (0, HORIZON)], fill=tint(GREEN, 0.78), color=None)
    c.polygon([(0, HORIZON - 0.04), (W, HORIZON - 0.04), (W, HORIZON + 0.2), (0, HORIZON + 0.2)], fill=tint(GREEN, 0.3), color="ink", width=0.7)
    for x, s in ((0.55, 0.95), (3.55, 0.9), (4.75, 1.0)):
        tree(c, x, HORIZON - 0.02, s)
    rng = np.random.default_rng(5)
    for a, b in zip(rng.uniform(0.1, W - 0.1, 60), rng.uniform(0.05, 1.8, 60)):
        s = 0.17 - 0.055 * b
        if not any(x0 < a < x1 and y0 < b < y1 for x0, x1, y0, y1 in CLEAR):
            grass(c, a, b, s, width=0.5)
    for x0, y0, dx, dy, n in ((1.0, 1.42, 0.36, 0.12, 22), (2.75, 0.75, 0.3, 0.13, 15), (4.55, 0.22, 0.28, 0.1, 9)):
        pts = sorted(zip(rng.normal(x0, dx, n), np.clip(rng.normal(y0, dy, n), 0.06, 1.72)), key=lambda p: -p[1])
        for a, b in pts:
            daisy(c, a, b, 0.34 - 0.09 * b)
    t = np.linspace(0, 1, 30)
    c.path(np.stack([1.3 + 1.35 * t, 0.12 + 3.15 * t - 1.12 * t ** 2], axis=1)[:27], color="muted", width=1.0, dash="dashed")
    sq = np.array([(2.35, 2.02), (2.98, 2.2), (3.06, 1.68), (2.43, 1.5)])
    sq = sq + (0.02, 0.35)
    c.polygon(sq, color="accent", width=2.6)
    lines(c, 2.3, 2.7, ["the square"], pos="left")
    lines(c, 0.88, 0.9, ["daisies"])
    lines(c, 4.0, 1.42, ["where will", "it land?"])
