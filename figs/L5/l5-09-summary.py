"""L5, Chapter 9, fig:l5-09-summary (summary.md). From the sign to the animal and to the number."""

import numpy as np

from _l5_09 import MUD, PALE, camera, cat_print, cat_sits, head, leaf, nut, press, put, say, small_mine, w
from bhb.figlib import figure, tint

W, H = w(1), 2.55
COLS = [(0.02, 1.60), (1.86, 3.36), (3.62, W - 0.02)]
LOW, TOP = 0.62, 2.20


@figure("l5-09-summary", size=(W, H), aspect="equal",
        alt="Three steps from left to right. Sign: a print, a nutshell, a leaf with a mine and a camera. Animal: a cat with a question mark. How many: one cat and three "
            "pale cats. Below, a bar gets paler from sure to unsure.")
def summary(c):
    c.view(0, W, 0, H)
    for (a, b), name in zip(COLS, ("Sign", "Animal", "How many"), strict=True):
        head(c, (a + b) / 2, H - 0.14, name)
        c.rounded_rect(a, LOW, b, TOP, 0.08, fill="white", color="muted", width=0.8)
    c.polygon([(0.12, 1.45), (0.78, 1.45), (0.78, 2.10), (0.12, 2.10)], fill=MUD, color=None)
    press(c, cat_print(), put(0.45, 1.79, 0.165), light=0.012)
    nut(c, put(1.18, 1.77, 0.52))
    q = put(0.15, 1.00, 0.60, 8)
    leaf(c, q, width=0.8, veins=5)
    small_mine(c, q)
    camera(c, put(1.20, 1.04, 0.62))
    cat_sits(c, put(2.50, 0.78, 1.10), fill=tint("ink", 0.45))
    c.text((3.10, 1.72), r"\textbf{?}")
    for x, y in ((4.06, 1.44), (4.78, 1.44), (4.78, 0.72)):
        cat_sits(c, put(x, y, 0.62), fill=tint("ink", 0.92), color=tint("ink", 0.55), width=0.7)
    cat_sits(c, put(4.06, 0.72, 0.62), fill=tint("ink", 0.45))
    for (_, a), (b, _) in zip(COLS, COLS[1:], strict=False):
        c.arrow((a + 0.03, 1.41), (b - 0.03, 1.41), width=1.6)
    n = 24
    for k in range(n):
        x0, x1 = np.interp([k, k + 1], [0, n], [0.55, W - 0.72])
        c.polygon([(x0, 0.16), (x1 + 0.004, 0.16), (x1 + 0.004, 0.32), (x0, 0.32)], fill=tint("accent", 0.15 + 0.80 * k / (n - 1)), color=None)
    c.polygon([(0.55, 0.16), (W - 0.72, 0.16), (W - 0.72, 0.32), (0.55, 0.32)], color=PALE, width=0.6)
    say(c, 0.50, 0.24, "sure", pos="left")
    say(c, W - 0.67, 0.24, "unsure", pos="right")
