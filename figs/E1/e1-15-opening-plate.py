"""E1, Chapter 15, fig:e1-15-opening-plate (index.md). A rough-skinned newt shows its underside to a garter snake. Our own
drawing, not to scale."""

import random

from _e1_15 import CODE, LEAF, SKIN, fern, lines, newt, snake, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3


@figure("e1-15-opening-plate", size=(W, H), aspect="equal",
        alt="A newt with a warty brown back lifts its chin and tail and shows its orange underside. Facing it, a long garter"
            " snake with light stripes raises its head and puts out its tongue. Ferns stand behind them.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0.5), (W, 0.5), (W, 1.35), (3.9, 1.42), (2.4, 1.3), (1.0, 1.4), (0, 1.32)], fill=tint(SKIN, 0.86), color=None)
    c.spline([(0, 1.32), (1.0, 1.4), (2.4, 1.3), (3.9, 1.42), (W, 1.35)], color=tint(SKIN, 0.5), width=0.8)
    for x, s, lean in ((0.35, 1.5, 0.3), (0.72, 1.75, -0.25), (0.95, 1.3, 0.45), (4.5, 1.45, 0.3), (4.75, 1.75, -0.3), (4.1, 1.2, 0.3)):
        fern(c, x, 1.33, s, lean=lean)
    for x, s, lean in ((2.2, 0.75, 0.3), (2.32, 0.9, -0.25)):
        fern(c, x, 1.31, s, lean=lean, colour=tint(LEAF, 0.72))
    rng = random.Random(5)
    for _ in range(70):
        x, y = rng.uniform(0.05, W - 0.05), rng.uniform(0.55, 1.25)
        c.path([(x, y), (x + rng.uniform(0.03, 0.09), y + rng.uniform(-0.02, 0.02))], color=tint(SKIN, 0.45), width=0.8)
    newt(c, 1.22, 0.72, 1.02)
    snake(c, 2.78, 0.66, 0.92)
    lines(c, 1.1, 0.35, ["rough-skinned newt,", "poison in the skin"])
    lines(c, 3.95, 0.35, ["garter snake,", "resists the poison"])
