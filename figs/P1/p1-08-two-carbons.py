"""P1, Chapter 8, fig:p1-08-two-carbons (section 3). A maize leaf in air with carbon-13 only: dark and light (after loreto2001)."""

import numpy as np

from _p1_08 import LEAF, STEM, WATER, box, gas, head, moon, say, sh, sun, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95
X = (0.02, 2.73)                             # the left edges of the two boxes
BW, Y0, Y1 = 2.54, 0.42, 2.62
LY = 1.10
R = 0.055


def dot(c, x, y, heavy):
    c.circle((x, y), R, fill="ink" if heavy else "white", color="ink", width=1.1)


def leaf(c, x0, x1, y):
    """A piece of a long leaf that goes through the box."""
    u = np.linspace(0, 1, 40)
    mid = y + 0.05 * np.sin(np.pi * u)
    half = 0.20 + 0.02 * np.sin(np.pi * u)
    x = x0 + (x1 - x0) * u
    c.polygon(np.vstack([np.stack([x, mid + half], 1), np.stack([x, mid - half], 1)[::-1]]), fill=LEAF, color="plastid", width=1.0)
    for v in (-0.55, 0.55):
        c.path(np.stack([x, mid + v * half], 1), color=STEM, width=0.5)


@figure("p1-08-two-carbons", size=(W, H), aspect="equal",
        alt="Two drawings of a glass box with a piece of a long maize leaf. Left, in the dark: dashed arrows with open circles leave the leaf. Right, in the light: arrows with "
            "filled circles go into the leaf from the air, a few open circles leave the leaf, and a curved arrow inside the leaf shows open circles that are caught again. A key "
            "says: open circle, carbon-12 of the leaf; filled circle, carbon-13 of the air.")
def two(c):
    c.view(0, W, 0, H)
    for x0, name in zip(X, ("dark", "light"), strict=True):
        head(c, x0 + BW / 2, H - 0.12, name)
        c.rounded_rect(x0, Y0, x0 + BW, Y1, 0.07, fill=WATER if name == "light" else tint("ink", 0.80), color="ink", width=1.2)
        leaf(c, x0 + 0.10, x0 + BW - 0.10, LY)
    a, b = X
    moon(c, a + BW - 0.28, Y1 - 0.28, 0.14, tint("ink", 0.80))
    sun(c, b + BW - 0.30, Y1 - 0.30, 0.10, rays=10)
    for u in (0.45, 1.00, 1.55, 2.10):
        gas(c, (a + u, LY + 0.32), (a + u, LY + 0.80))
        dot(c, a + u, LY + 0.93, False)
    for u in (0.35, 0.85, 1.35):
        dot(c, b + u, LY + 1.22, True)
        gas(c, (b + u, LY + 1.10), (b + u, LY + 0.32))
    gas(c, (b + 1.92, LY + 0.32), (b + 1.92, LY + 0.80))
    dot(c, b + 1.92, LY + 0.93, False)
    # caught again inside the leaf
    for u in (0.50, 0.76, 1.66):
        dot(c, b + u, LY - 0.05, False)
    p = sh.spline([(b + 1.58, LY + 0.00), (b + 1.42, LY + 0.12), (b + 1.12, LY + 0.12), (b + 0.92, LY - 0.03)], 10)
    c.path(p[:-4], color="ink", width=1.3)
    c.arrow(p[-6], p[-1], color="ink", width=1.3)
    say(c, b + 1.24, Y0 + 0.24, "caught again")
    for x, heavy, words in ((0.60, False, "carbon-12 of the leaf"), (3.00, True, "carbon-13 of the air")):
        dot(c, x, 0.15, heavy)
        say(c, x + 0.13, 0.15, words, pos="right")
