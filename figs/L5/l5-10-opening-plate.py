"""L5, Chapter 10, fig:l5-10-opening-plate (index.md). One old wall after rain with four kinds of growth."""

import numpy as np

from _l5_10 import CODE, CLEAR, DARK, FAINT, GREY, MID, PALE, SOFT, cushion, lens, line, mushroom, put, rosette, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.45
BASE, TOP, ROW = 0.46, 2.70, 0.32


def wall(c):
    rng = np.random.default_rng(4)
    for j in range(7):
        y0, y1 = BASE + j * ROW, BASE + (j + 1) * ROW
        xs = np.arange(-0.62 + (0.31 if j % 2 else 0.0), W + 0.62, 0.62)
        for x in xs:
            a, b = max(x + 0.012, 0.02), min(x + 0.608, W - 0.02)
            if b - a < 0.06:
                continue
            e = rng.uniform(-0.012, 0.012, 4)
            fill = (FAINT, PALE, CLEAR, FAINT)[rng.integers(4)]
            c.polygon([(a, y0 + 0.014 + e[0]), (b, y0 + 0.014 + e[1]), (b, y1 - 0.014 + e[2]), (a, y1 - 0.014 + e[3])], fill=fill, color="muted", width=0.7)
    c.path([(0.02, TOP + 0.005), (W - 0.02, TOP + 0.005)], color="ink", width=1.1)


def film(c):
    rng = np.random.default_rng(9)
    for _ in range(520):
        x = rng.uniform(0.05, W - 0.05)
        y = BASE + 0.03 + abs(rng.normal(0, 0.20 + 0.07 * np.sin(2.1 * x)))
        if y < BASE + 0.62:
            c.circle((x, y), rng.uniform(0.010, 0.022), fill=GREY, color=None)


@figure("l5-10-opening-plate", size=(W, H), aspect="equal",
        alt="An old brick wall seen from the front. On its top sits a round cushion of moss with thin stalks that carry small capsules. In the middle of the wall "
            "are three flat rosettes with lobed edges and cups, one of them large. Near the foot small grains form a film on the bricks. At the right a piece of an "
            "old beam lies in the wall, and four small caps on stems grow from it. A hand lens lies on the ground at the left.")
def plate(c):
    c.view(0, W, 0, H)
    wall(c)
    film(c)
    cushion(c, 1.35, TOP, 0.62, 0.36, seed=2, stalks=8, tufts=230)
    rosette(c, 2.55, 1.78, 0.46, seed=3, lobes=27, cups=18)
    rosette(c, 3.33, 1.28, 0.23, seed=5, lobes=18, cups=6)
    rosette(c, 1.55, 1.50, 0.18, seed=8, lobes=16, cups=5)
    x0, y0, y1 = 3.98, 1.50, 1.92
    c.polygon([(x0, y0), (W - 0.02, y0 + 0.01), (W - 0.02, y1), (x0 + 0.02, y1)], fill=SOFT, color="ink", width=1.2)
    for k, yy in enumerate((0.07, 0.15, 0.24, 0.33)):
        line(c, (x0 + 0.03, y0 + yy), (4.40, y0 + yy + 0.02), (4.85, y0 + yy - 0.02), (W - 0.03, y0 + yy + 0.01), color=DARK, width=0.7)
    for x, y, s, a in ((4.93, y1 - 0.02, 0.60, -7), (4.24, y1 - 0.02, 0.56, 9), (4.76, y1 - 0.03, 0.42, 6), (4.50, y1 - 0.03, 0.74, -2)):
        mushroom(c, put(x, y, s, a), fill=MID, wide=0.11, gills=14, k=0.85)
    c.path([(0.02, BASE - 0.005), (W - 0.02, BASE - 0.005)], color="ink", width=1.4)
    rng = np.random.default_rng(3)
    for x in np.arange(0.1, W - 0.1, 0.17):
        s = rng.uniform(0.05, 0.11)
        c.path([(x, BASE - 0.05 - s * 0.6), (x + 0.03, BASE - 0.05), (x + 0.05, BASE - 0.05 - s * 0.8)], color="muted", width=0.7)
    lens(c, 0.55, 0.20, 0.155, angle=8)
