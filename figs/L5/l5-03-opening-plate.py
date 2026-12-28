"""L5, Chapter 3, fig:l5-03-opening-plate (index.md). One weed as a blurred picture on a telephone and as a drawing on a page."""

import numpy as np

from _l5_03 import CODE, bar, curve_leaf, fruit, oval, page, put, say, soft, w, weed  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3


@figure("l5-03-opening-plate", size=(W, H), aspect="equal",
        alt="On the left a telephone shows a blurred pale flower on dark leaves, and nothing else can be made out. On the right lies a page of a notebook with a pencil "
            "drawing of a weed: a stem, leaves in pairs with three toothed leaflets each, a flower head with five white rays, and one dark fruit drawn large with two hooks "
            "at its end. Beside them stand the words: leaves in pairs, 3 leaflets, fruit with 2 hooks, and a bar marked 5 cm under the plant.")
def opening_plate(c):
    c.view(0, W, 0, H)
    # the telephone
    x0, x1, y0, y1 = 0.06, 1.50, 0.30, 3.02
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=1.8, fill="white")
    sx0, sx1, sy0, sy1 = x0 + 0.09, x1 - 0.09, y0 + 0.30, y1 - 0.20
    c.polygon([(sx0, sy0), (sx1, sy0), (sx1, sy1), (sx0, sy1)], fill=tint("ink", 0.45), color="ink", width=0.8)
    for i, (a, b, wide, v) in enumerate((((0.20, 0.70), (0.80, 1.35), 0.36, 0.38), ((1.36, 0.80), (0.85, 1.45), 0.34, 0.52), ((0.19, 2.62), (0.75, 2.05), 0.34, 0.40),
                                         ((1.37, 2.68), (0.90, 1.95), 0.36, 0.36), ((0.20, 1.35), (0.62, 1.80), 0.26, 0.52), ((0.55, 0.66), (1.20, 0.98), 0.24, 0.54))):
        c.polygon(curve_leaf(a, b, wide), fill=tint("ink", v), color=None)
    blot = oval(0, 0, 1.0, 0.86)
    for g, v in zip(np.linspace(1.0, 0.45, 10), np.linspace(0.48, 1.0, 10), strict=True):
        c.polygon(put(0.80, 1.62, 0.44 * g, 20)(blot), fill=tint("ink", v), color=None)
    soft(c, oval(0, 0, 1.0), 0.84, 1.60, 0.10, k0=0.93, k1=0.75, ink="accent", grow=1.4)
    c.circle(((x0 + x1) / 2, y0 + 0.15), 0.085, color="ink", width=1.0, fill="white")
    # the page
    px0, px1, py0, py1 = 1.82, W - 0.07, 0.14, 3.12
    page(c, px0, py0, px1, py1)
    x, y, s = 2.88, 0.69, 2.26
    weed(c, x, y, s, 0.95, fill="white")
    bar(c, px0 + 0.16, 0.34, 0.42)
    say(c, px0 + 0.64, 0.34, "5 cm", pos="right")
    tx = 4.02
    say(c, tx, 2.68, r"\textbf{3} leaflets", pos="right")
    say(c, tx, 2.42, "leaves in pairs", pos="right")
    fruit(c, (4.62, 0.98), 1.02, 0, 1.3)
    say(c, 4.62, 0.76, "one fruit,", pos="center")
    say(c, 4.62, 0.54, r"\textbf{2} hooks", pos="center")
