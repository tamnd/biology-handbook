"""P1, Chapter 7, fig:p1-07-pores (section 2). The same small square of leaf skin on both sides of a bean, a rice and a lotus leaf.

Each square is 0.2 mm wide, so it holds 0.04 square millimetres. Bean: 66 above and 225 below in a square millimetre [@egesa2024], so 3 and 9 pores.
Rice IR64: 621 above and 733 below [@ouyang2017], so 25 and 29. Lotus: nearly all above [@gobo2023]; the drawing gives no count for it."""

import numpy as np

from _p1_07 import PALE, SKIN, WALL, gate_face, grass_gate, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
S = 1.28
GAP = 0.12
BEAN_UP = [(0.30, 0.95, 20), (0.92, 0.60, 80), (0.38, 0.28, 140)]
BEAN_LOW = [(0.20, 1.06, 10), (0.66, 1.10, 75), (1.08, 0.98, 130), (0.38, 0.72, 100), (0.85, 0.68, 25), (0.18, 0.36, 60), (0.58, 0.32, 150), (1.06, 0.40, 90), (0.86, 0.14, 0)]


def tiles(c, x, y, seed):
    """Wavy cells of the skin of a bean, as a faint net."""
    rng = np.random.default_rng(seed)
    n = 5
    g = S / n
    P = {(i, j): (x + i * g + (rng.normal(0, 0.030) if 0 < i < n else 0), y + j * g + (rng.normal(0, 0.030) if 0 < j < n else 0)) for i in range(n + 1) for j in range(n + 1)}
    for i in range(n + 1):
        for j in range(n + 1):
            for a, b in ((1, 0), (0, 1)):
                if i + a <= n and j + b <= n and not ((a and j in (0, n)) or (b and i in (0, n))):
                    p, q = np.array(P[i, j]), np.array(P[i + a, j + b])
                    d = q - p
                    o = np.array([-d[1], d[0]])
                    c.spline([p, p + d * 0.25 + o * 0.16, p + d * 0.5, p + d * 0.75 - o * 0.16, q], color=WALL, width=0.6)


def square(c, x, y, seed=None):
    c.rounded_rect(x, y, x + S, y + S, 0.02, fill=SKIN, color="ink", width=0.8)
    if seed is not None:
        tiles(c, x, y, seed)


def rice(c, x, y, rows):
    """Rows of long cells with the pores in some rows. rows is a list of (column, number of pores)."""
    m = 12
    g = S / m
    for i in range(1, m):
        c.segment((x + i * g, y + 0.01), (x + i * g, y + S - 0.01), color=WALL, width=0.5)
    for k, (i, n) in enumerate(rows):
        for j in range(n):
            yy = y + S * (j + 0.5 + (0.08 if k % 2 else -0.08)) / n
            grass_gate(c, x + (i + 0.5) * g, yy, 0.135, 1.0, helpers=True)


@figure("p1-07-pores", size=(W, H), aspect="equal",
        alt="Six squares of leaf skin in two rows, upper side above and lower side below. Bean: 3 pores on the upper side and 9 on the lower side, scattered. "
            "Rice: 25 small pores on the upper side and 29 on the lower side, in straight rows. Lotus: many scattered pores on the upper side "
            "and none on the lower side.")
def pores(c):
    c.view(0, W, 0, H)
    X = (0.80, 2.33, 3.86)
    YU, YL = 1.86, 0.34
    for x, t in zip(X, ("bean", "rice", "lotus")):
        head(c, x + S / 2, 3.36, t)
    say(c, 0.70, YU + S / 2, "upper side", pos="left")
    say(c, 0.70, YL + S / 2, "lower side", pos="left")
    for y, spots, seed in ((YU, BEAN_UP, 1), (YL, BEAN_LOW, 2)):
        square(c, X[0], y, seed)
        for a, b, g in spots:
            c.circle((X[0] + a, y + b), 0.115, fill=SKIN, color=None)
            gate_face(c, X[0] + a, y + b, 0.21, 0.9, angle=np.radians(g), spots=False, width=0.8)
    for y, rows in ((YU, [(1, 6), (2, 6), (5, 6), (8, 7)]), (YL, [(1, 7), (4, 7), (7, 7), (10, 8)])):
        square(c, X[1], y)
        rice(c, X[1], y, rows)
    square(c, X[2], YU, 5)
    rng = np.random.default_rng(11)
    for i in range(4):
        for j in range(4):
            gate_face(c, X[2] + S * (i + 0.5) / 4 + rng.normal(0, 0.025), YU + S * (j + 0.5) / 4 + rng.normal(0, 0.025), 0.16, 0.9, angle=rng.uniform(0, 3.1), spots=False, width=0.7)
    square(c, X[2], YL, 6)
    c.segment((X[0], 0.20), (X[0] + S / 2, 0.20), color="ink", width=1.6)
    say(c, X[0] + S / 2 + 0.06, 0.20, "0.1 mm", pos="right")
