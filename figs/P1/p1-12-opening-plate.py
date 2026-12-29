"""P1, Chapter 12, fig:p1-12-opening-plate (index.md). One wall in the dry season and in the rain, with a moss, a fern and a bean."""

import numpy as np

from _p1_12 import BROWN, BROWNS, GREEN, GREENS, bean_plant, frond, moss_shoot, nodding, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4
LOW, TOP = 0.48, 1.86
BRICK, JOINT = tint("series2", 0.86), tint("ink", 0.62)


def wall(c):
    c.polygon([(0, LOW), (W, LOW), (W, TOP), (0, TOP)], fill=BRICK, color=None)
    rows, long = 6, 0.56
    h = (TOP - LOW) / rows
    for k in range(rows + 1):
        c.path([(0, LOW + k * h), (W, LOW + k * h)], color=JOINT, width=0.8)
    for k in range(rows):
        x = 0.14 + (long / 2 if k % 2 else 0)
        while x < W:
            c.path([(x, LOW + k * h), (x, LOW + (k + 1) * h)], color=JOINT, width=0.8)
            x += long
    c.path([(0, LOW), (W, LOW)], color="ink", width=1.4)
    c.path([(0, TOP), (W, TOP)], color="ink", width=1.4)


@figure("p1-12-opening-plate", size=(W, H), aspect="equal",
        alt="A brick wall beside a street. On the left half of its top the sun shines, and a cushion of moss is brown and shrunken, with its leaves pressed to the "
            "stems. On the right half rain falls, and the same moss is green and open. Thin stalks with nodding capsules stand above the green cushion. A fern with "
            "a divided leaf grows from a crack below. On the ground stands a pot with a young bean plant.")
def plate(c):
    c.view(0, W, 0, H)
    rs = sh.rng("rain", 1)
    # sun on the left, cloud and rain on the right
    c.circle((0.62, 2.96), 0.21, fill=tint("series2", 0.55), color="ink", width=0.9)
    for a in np.radians(np.arange(0, 360, 30)):
        d = np.array([np.cos(a), np.sin(a)])
        c.path([np.array([0.62, 2.96]) + 0.27 * d, np.array([0.62, 2.96]) + 0.37 * d], color="ink", width=0.9)
    for k in range(95):
        x, y = rs.uniform(2.78, 5.20), rs.uniform(TOP + 0.06, 3.0)
        c.path([(x, y), (x - 0.03, y - 0.11)], color=tint("water", 0.25), width=0.8)
    puffs = [(u, 2.96 + r, r) for u, r in ((3.10, 0.13), (3.38, 0.19), (3.74, 0.16), (4.08, 0.20), (4.46, 0.18), (4.78, 0.13))]
    for x, y, r in puffs:
        c.circle((x, y), r, fill=tint("ink", 0.72), color="ink", width=1.6)
    for x, y, r in puffs:
        c.circle((x, y), r - 0.012, fill=tint("ink", 0.72), color=None)
    c.polygon([(3.10, 2.96), (4.78, 2.96), (4.78, 3.12), (3.10, 3.12)], fill=tint("ink", 0.72), color=None)
    c.path([(3.10, 2.96), (4.78, 2.96)], color="ink", width=0.9)
    wall(c)
    # the same cushion dry and wet
    n = 11
    for back in (1, 0):
        for k in range(n):
            u = (k + 0.5 * back) / (n - 1)
            tall = 0.30 + 0.17 * np.sin(np.pi * min(u, 1)) + rs.uniform(-0.03, 0.03) + 0.06 * back
            moss_shoot(c, 0.32 + 1.95 * u, TOP - 0.02, 0.78 * tall, wet=False, fill=BROWN if back else BROWNS, rows=5, leaf=0.17, lean=rs.uniform(-0.05, 0.05), threads=False, width=0.4)
    n = 10
    for k in (1, 3, 4, 6, 7, 8):
        u = k / (n - 1)
        nodding(c, 2.94 + 1.95 * u, TOP + 0.22, 0.56 + 0.10 * np.sin(3 * k), side=1 if k % 2 else -1, s=0.17, fill=BROWN, width=1.0)
    for back in (1, 0):
        for k in range(n):
            u = (k + 0.5 * back) / (n - 1)
            tall = 0.30 + 0.17 * np.sin(np.pi * min(u, 1)) + rs.uniform(-0.03, 0.03) + 0.06 * back
            moss_shoot(c, 2.94 + 1.95 * u, TOP - 0.02, tall, wet=True, fill=GREEN if back else GREENS, rows=5, leaf=0.17, lean=rs.uniform(-0.04, 0.04), threads=False, width=0.4)
    # a fern from a crack
    x, y = 3.92, 0.94
    c.spline([(x - 0.16, y + 0.02), (x - 0.05, y + 0.03), (x + 0.06, y - 0.01), (x + 0.17, y + 0.01)], color="ink", width=3.0)
    for pts, wide in (([(x, y), (x - 0.18, y + 0.42), (x - 0.50, y + 0.66), (x - 0.92, y + 0.62)], 0.36),
                      ([(x, y), (x + 0.18, y + 0.44), (x + 0.48, y + 0.70), (x + 0.90, y + 0.68)], 0.36),
                      ([(x, y), (x + 0.30, y + 0.16), (x + 0.66, y + 0.10), (x + 0.98, y - 0.12)], 0.30),
                      ([(x, y), (x - 0.28, y + 0.14), (x - 0.62, y + 0.06), (x - 0.92, y - 0.18)], 0.30)):
        frond(c, pts, wide, pairs=12, fill=GREEN, lobes=4, bare=0.16, width=0.35)
    # the pot with a bean
    x, y = 1.32, 0.16
    c.polygon([(x - 0.24, y), (x + 0.24, y), (x + 0.31, y + 0.40), (x - 0.31, y + 0.40)], fill=tint("series2", 0.35), color="ink", width=1.1)
    c.polygon([(x - 0.35, y + 0.38), (x + 0.35, y + 0.38), (x + 0.35, y + 0.49), (x - 0.35, y + 0.49)], fill=tint("series2", 0.35), color="ink", width=1.1)
    bean_plant(c, x, y + 0.49, 0.84, fill=GREEN, stem=GREENS, leaves=2, size=0.95)
    c.path([(0, 0.10), (W, 0.10)], color=JOINT, width=0.8)
