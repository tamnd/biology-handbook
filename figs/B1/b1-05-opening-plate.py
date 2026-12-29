"""B1, Chapter 5, fig:b1-05-opening-plate (index.md). A jar of mud in a window, with a second jar in a paper bag."""

import numpy as np

from _b1_05 import BLACK, GREEN, MUD, PALE, PURPLE, RUST, TOP, WATER, jar, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3


def patch(c, pts, fill):
    c.polygon(sh.spline(pts, 8, closed=True), fill=fill, color=None)


@figure("b1-05-opening-plate", size=(W, H), aspect="equal",
        alt="A tall clear jar stands on a window sill. Behind it are a window frame and the outline of a plant. The jar holds mud and a layer of water at the top, "
            "under a loose lid. From the bottom up, the mud is black with strips of paper, then has green and purple patches, then a rust-coloured band, then pale "
            "mud. The water is tinted green. A paper bag beside it holds a second jar.")
def plate(c):
    c.view(0, W, 0, H)
    sill = 0.34
    # the window
    c.polygon([(0.12, sill), (W - 0.12, sill), (W - 0.12, H - 0.06), (0.12, H - 0.06)], fill=tint("water", 0.90), color="muted", width=1.6)
    for x, u in ((0.24, 3.02), (3.18, W - 0.24)):
        c.path([(x, sill), (x, H - 0.18), (u, H - 0.18), (u, sill)], color="muted", width=0.9)
    c.polygon([(0.0, 0.10), (W, 0.10), (W, sill), (0.0, sill)], fill=PALE, color="ink", width=1.0)
    # the plant outside
    leaf = np.array([(0, 0), (0.10, 0.09), (0.26, 0.11), (0.44, 0.0), (0.26, -0.11), (0.10, -0.09)])
    pale = tint("plastid", 0.72)
    c.spline([(0.80, sill), (0.84, 1.1), (0.76, 1.9), (0.86, 2.6)], color=pale, width=2.0)
    for x, y, a in ((0.83, 0.95, 28), (0.83, 1.15, 152), (0.79, 1.55, 25), (0.78, 1.75, 155), (0.78, 2.08, 30), (0.81, 2.28, 150), (0.86, 2.58, 82)):
        c.polygon(sh.spline(sh.place(leaf, (x, y), a), 6, closed=True), fill=pale, color=None)
    # the jar
    x, wide, high = 2.30, 1.10, 2.46
    ys = jar(c, x, sill, wide, high, [(0.72, BLACK), (0.62, MUD), (0.26, RUST), (0.14, TOP), (0.34, WATER)])
    x0, x1 = x - wide / 2 + 0.02, x + wide / 2 - 0.02
    a, b = ys[1], ys[2]
    patch(c, [(x0, a - 0.02), (x0 + 0.02, a + 0.30), (x0 + 0.26, a + 0.24), (x0 + 0.44, a + 0.30), (x0 + 0.56, a + 0.10), (x0 + 0.40, a - 0.02)], GREEN)
    patch(c, [(x1, a + 0.02), (x1, a + 0.24), (x1 - 0.18, a + 0.22), (x1 - 0.30, a + 0.06)], GREEN)
    patch(c, [(x0 + 0.34, b - 0.26), (x0 + 0.56, b - 0.03), (x0 + 0.86, b - 0.05), (x1 - 0.01, b - 0.20), (x1 - 0.06, b - 0.36), (x0 + 0.72, b - 0.40)], PURPLE)
    patch(c, [(x0 + 0.01, b - 0.20), (x0 + 0.06, b - 0.04), (x0 + 0.24, b - 0.06), (x0 + 0.18, b - 0.22)], PURPLE)
    c.polygon([(x0, sill + 0.02), (x1, sill + 0.02), (x1, a), (x0 + 0.70, a + 0.05), (x0 + 0.34, a - 0.03), (x0, a + 0.02)], fill=BLACK, color=None)
    for u, v, t in ((0.20, 0.16, 20), (0.62, 0.30, -14), (0.86, 0.14, 38), (0.34, 0.44, -30), (0.76, 0.52, 10)):
        c.polygon(sh.place([(-0.13, -0.022), (0.13, -0.022), (0.13, 0.022), (-0.13, 0.022)], (x0 + u, sill + v), t), fill=tint("ink", 0.72), color=None)
    for u, v in ((0.12, 0.40), (0.50, 0.14), (0.52, 0.55), (0.98, 0.40), (0.94, 0.66)):
        c.circle((x0 + u, sill + v), 0.026, fill="white", color="ink", width=0.6)
    rng = np.random.default_rng(5)
    for u in np.linspace(0.05, wide - 0.09, 17):
        s = rng.choice((-1, 1)) * 0.018
        c.spline([(x0 + u, ys[3]), (x0 + u + s, ys[3] + 0.035), (x0 + u - s, ys[3] + 0.075), (x0 + u, ys[3] + 0.115)], color="white", width=0.9)
    c.path([(x - wide / 2, sill + high), (x - wide / 2, sill), (x + wide / 2, sill), (x + wide / 2, sill + high)], color="ink", width=1.5)
    c.path([(x0 + 0.09, sill + 0.30), (x0 + 0.09, sill + high - 0.36)], color="white", width=1.6, opacity=0.6)
    # the paper bag, open enough to show the lid of the second jar
    bag = tint("membrane", 0.68)
    u0, u1, t = 3.40, 4.72, 2.30
    c.rounded_rect(3.51, sill + 2.10, 4.61, sill + 2.46, 0.02, fill="white", color="ink", width=1.2)
    c.rounded_rect(3.47, sill + 2.475, 4.65, sill + 2.545, 0.02, fill="white", color="ink", width=1.0)
    n = 12
    zig = [(u1 - (u1 - u0) * k / (2 * n), sill + t + (0.05 if k % 2 else 0.0)) for k in range(2 * n + 1)]
    c.polygon([(u0 + 0.04, sill), (u1 - 0.04, sill), *zig], fill=bag, color="ink", width=1.1)
    c.path([(u1 - 0.24, sill + 0.02), (u1 - 0.22, sill + 1.2), (u1 - 0.20, sill + t + 0.02)], color="membrane", width=0.7)
    c.path([(u0 + 0.05, sill + 0.34), (u1 - 0.24, sill + 0.34), (u1 - 0.05, sill + 0.20)], color="membrane", width=0.7)
