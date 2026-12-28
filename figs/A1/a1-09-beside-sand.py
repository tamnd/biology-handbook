"""A1, Chapter 9, fig:a1-09-beside-sand (section 5). A water bear of 0.32 mm and a grain of sand 0.5 mm wide. One unit is one inch, and 1 mm is
5.2 inches in the picture."""

import numpy as np

from _a1_09 import STONE, bear, line, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.80
MM = 5.2
BEAR, GRAIN = 0.32, 0.5


@figure("a1-09-beside-sand", size=(W, H), aspect="equal",
        alt="A drawing of a water bear from the side, beside a rounded grain of sand. The animal has a blunt head with a small eye, a body with shallow folds, "
            "and four pairs of short legs with claws, of which the near four are drawn. The last leg points backwards. It is 0.32 millimetres long, and the grain "
            "is 0.5 millimetres wide. A scale bar below shows 0.1 millimetres.")
def beside_sand(c):
    c.view(0, W, 0, H)
    y0 = 0.55
    rs = sh.rng("a1-09", "sand")
    g = sh.blob(1.0, 0.80, 0.10, rs, n=60, modes=(2, 5), power=2.5)
    g[:, 0] = (g[:, 0] - g[:, 0].min()) / np.ptp(g[:, 0]) * GRAIN * MM
    g[:, 1] = (g[:, 1] - g[:, 1].min()) / np.ptp(g[:, 1]) * 2.12
    x1 = W - 0.12 - GRAIN * MM
    c.spline(g + (x1, y0), closed=True, fill=STONE, color="ink", width=1.2)
    for p in ([(0.55, 1.62), (0.95, 1.80), (1.50, 1.74)], [(1.75, 1.45), (2.05, 1.12), (2.10, 0.80)], [(0.40, 0.80), (0.62, 0.52), (1.00, 0.40)]):
        line(c, *(np.array(p) + (x1, y0)), color="white", width=1.6)
    c.segment((0.02, y0 - 0.01), (W - 0.02, y0 - 0.01), color="muted", width=0.9)
    s = BEAR * MM / 1.0
    bear(c, 0.32 + s / 2, y0 + 0.325 * s, s, edge="accent", width=1.3)
    say(c, 0.32 + s / 2, y0 + 0.30 * s + 0.62, "water bear")
    say(c, x1 + GRAIN * MM / 2, y0 + 1.12, "grain of sand")
    c.segment((0.32, 0.28), (0.32 + 0.1 * MM, 0.28), color="ink", width=2.2)
    say(c, 0.32 + 0.1 * MM + 0.08, 0.28, "0.1 mm", pos="right")
