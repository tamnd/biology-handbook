"""L1, Chapter 13, fig:l1-13-forest-places (04-many-places-in-one-forest.md). A cut through a slope with three places, and the share of species tied to the soil."""

import numpy as np

from _l1_13 import BLUE, CODE, WOOD, lines, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.7
BARS = [("La Planada", 36), ("Barro Colorado", 40), ("Yasuni", 51)]


def ground(x):
    return 0.62 + 0.78 / (1 + np.exp((x - 1.45) / 0.36))


@figure("l1-13-forest-places", size=(W, H), aspect="equal",
        alt="Left: a cut through a slope with trees. On the ridge at the left stand trees of one shape, at the wet foot beside a stream palms, and halfway down lies a fallen trunk in a gap where light falls on seedlings. Right: three bars for"
            " the share of species tied to nutrients of the soil: La Planada 36 percent, Barro Colorado 40 percent, Yasuni 51 percent. A dashed line at 11 percent marks what chance gives.")
def places(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.03, 3.12, 60)
    c.polygon([(0.03, 0.36), *zip(x, ground(x)), (3.12, 0.36)], fill=tint(WOOD, 0.75), color="ink", width=0.8)
    c.polygon([(2.86, 0.645), (3.12, 0.63), (3.12, 0.5), (2.98, 0.47)], fill=tint(BLUE, 0.4), color=BLUE, width=0.7)
    for px, s in ((0.42, 0.88), (0.95, 0.80)):
        tree(c, "umbrella", px, ground(px) - 0.02, s)
    # the light gap
    for px in (1.36, 1.52, 1.68):
        c.path([(px + 0.06, 2.06), (px, ground(px) + 0.28)], color="accent", width=1.0, arrow="->")
    c.polygon([(1.22, ground(1.22) + 0.01), (1.84, ground(1.84) + 0.01), (1.84, ground(1.84) + 0.08), (1.22, ground(1.22) + 0.1)], fill=tint(WOOD, 0.3), color="ink", width=0.6)
    for px in (1.30, 1.46, 1.62, 1.77):
        tree(c, "small", px, ground(px) + 0.06, 0.17, width=0.4)
    tree(c, "round", 2.08, ground(2.08) - 0.02, 1.15)
    for px, s in ((2.42, 1.0), (2.76, 1.12)):
        tree(c, "palm", px, ground(px) - 0.02, s)
    c.text((0.55, 2.42), "\\strut dry ridge")
    c.text((1.62, 2.22), "\\strut light gap", color="accent")
    c.text((2.65, 2.42), "\\strut wet foot")
    c.text((1.55, 0.18), "\\strut a cut through a slope", color="mutedtext")
    # the bars: 0.027 inches for one percent
    x0, y0, k = 3.62, 0.62, 0.027
    c.segment((x0 - 0.04, y0), (W - 0.02, y0), color="ink", width=0.8)
    for n, (name, v) in enumerate(BARS):
        a = x0 + 0.08 + 0.53 * n
        c.polygon([(a, y0), (a + 0.36, y0), (a + 0.36, y0 + k * v), (a, y0 + k * v)], fill=tint("muted", 0.45), color="ink", width=0.7)
        c.text((a + 0.18, y0 + k * v), f"\\strut {v}\\%", pos="above", gap=1)
        lines(c, a + 0.18, 0.46, name.split())
    c.path([(x0 - 0.04, y0 + k * 11), (W - 0.02, y0 + k * 11)], color="accent", width=1.1, dash="dashed")
    c.text((4.44, 2.52), "\\strut species tied to soil")
    c.text((4.44, 2.30), "\\strut dashed: by chance", color="accent")
