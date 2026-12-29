"""G2, Chapter 1, fig:g2-01-opening-plate (index.md). Threads of DNA on a glass rod, after the words of the paper of 1944."""

import math

import numpy as np

from _g2_01 import FAINT, GREY, WATER, curve_band, inch, thread, tube, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
SKIN = tint("membrane", 0.62)
FLOOR = 0.34


def glass_rod(c, p, q, wide=0.11):
    p, q = np.array(p), np.array(q)
    d = (q - p) / np.hypot(*(q - p))
    n = np.array([-d[1], d[0]]) * wide / 2
    c.path(sh.tube(np.array([p, q]), wide), closed=True, fill="white", color="ink", width=1.0)
    c.path([p + n * 0.35 + d * 0.06, q + n * 0.35 - d * 0.06], color=GREY, width=0.5)


@figure("g2-01-opening-plate", size=(W, H), aspect="equal",
        alt="A glass beaker on a bench, two thirds full of a clear fluid. A hand holds a glass rod that stands slanted in the beaker. Around the lower part of the rod white threads are wound in many "
            "turns, and loose ends of thread float in the fluid. A drop falls from a pipette at the upper left. Beside the beaker stands a rack with three small tubes, two of them cloudy and one clear.")
def plate(c):
    inch(c, W, H)
    c.path([(0, 0.02), (W, 0.02), (W, FLOOR + 0.10), (0, FLOOR + 0.10)], closed=True, fill=FAINT, color=None)
    c.path([(0, FLOOR + 0.10), (W, FLOOR + 0.10)], color="ink", width=0.9)
    # the beaker
    x0, x1, top, level = 0.86, 3.06, 2.52, 1.80
    mid = (x0 + x1) / 2
    r = 0.14
    base = [(x0, FLOOR + r), (x0 + 0.04, FLOOR + 0.04), (x0 + r, FLOOR), (x1 - r, FLOOR), (x1 - 0.04, FLOOR + 0.04), (x1, FLOOR + r)]
    t = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    ring = lambda y, b: np.stack([mid + (x1 - x0) / 2 * np.cos(t), y + b * np.sin(t)], axis=1)
    c.path([(x0, level), *base, (x1, level)], closed=True, fill=WATER, color=None)
    c.path(ring(level, 0.09), closed=True, fill=tint("water", 0.93), color="water", width=0.8)
    c.path(ring(top, 0.10)[:31], color="ink", width=0.8)
    # the rod and the threads
    a, b = np.array([1.62, 0.52]), np.array([3.30, 2.90])
    rs = sh.rng("plate", 4)
    loose = [[(1.72, 0.86), (1.42, 1.06), (1.20, 0.92), (1.06, 1.14), (1.16, 1.36)], [(1.78, 0.62), (2.16, 0.50), (2.40, 0.72), (2.70, 0.62), (2.82, 0.84)],
             [(2.06, 1.10), (2.44, 1.02), (2.56, 1.24), (2.82, 1.20)], [(1.70, 0.74), (1.44, 0.60), (1.20, 0.70), (1.06, 0.56)], [(1.98, 1.26), (1.76, 1.46), (1.50, 1.38), (1.36, 1.56)]]
    for q in loose:
        thread(c, q, 1.6)
    glass_rod(c, a, b)
    d = (b - a) / np.hypot(*(b - a))
    n = np.array([-d[1], d[0]])
    for k in range(26):
        u = 0.10 + 0.034 * k
        h = 0.10 + 0.075 * math.sin(math.pi * (k + 1.5) / 28) + rs.uniform(-0.012, 0.018)
        tilt = 0.05 + rs.uniform(-0.02, 0.02)
        p = a + d * u
        thread(c, [p + n * h - d * tilt, p + n * 0.4 * h - d * 0.01 + d * 0.02, p - n * 0.4 * h + d * 0.02, p - n * h + d * tilt], 1.7)
    # the front of the glass
    c.path([(x0 - 0.05, top + 0.04), (x0, top - 0.03), *base, (x1, top - 0.03), (x1 + 0.05, top + 0.04)], color="ink", width=1.4)
    c.path(ring(top, 0.10)[30:], color="ink", width=0.8)
    for k in range(5):
        y = 0.72 + 0.26 * k
        c.path([(x0 + 0.03, y), (x0 + (0.17 if k % 2 else 0.11), y)], color="muted", width=0.7)
    c.path([(x1 - 0.12, 0.62), (x1 - 0.12, 1.55)], color="white", width=2.0)
    hand(c, b, d, n)
    # the pipette and the drop
    c.path([(0.62, H - 0.02), (1.20, 2.94), (1.23, 2.97), (0.78, H - 0.02)], closed=True, fill="white", color="ink", width=0.9)
    c.path([(0.86, H - 0.18), (1.21, 2.95), (1.08, 3.13), (0.80, H - 0.22)], closed=True, fill=WATER, color=None)
    c.path([(0.62, H - 0.02), (1.20, 2.94), (1.23, 2.97), (0.78, H - 0.02)], color="ink", width=0.9)
    c.spline([(1.27, 2.86), (1.22, 2.74), (1.27, 2.68), (1.32, 2.74)], closed=True, fill=WATER, color="water", width=0.9)
    # the rack
    for k, cloudy in enumerate((True, False, True)):
        x = 3.72 + 0.50 * k
        tube(c, x, FLOOR + 0.12, 0.30, 1.22, 0.62, fill=tint("wall", 0.66) if cloudy else WATER)
        if cloudy:
            q = np.stack([rs.uniform(x - 0.11, x + 0.11, 40), rs.uniform(FLOOR + 0.27, FLOOR + 0.80, 40)], axis=1)
            for p in q:
                c.circle(p, 0.009, n=8, fill="wall", color=None)
    for y in (FLOOR + 0.94, FLOOR + 0.30):
        c.rounded_rect(3.42, y, 5.02, y + 0.10, 0.02, fill=tint("membrane", 0.55), color="ink", width=0.9)
    c.rounded_rect(3.36, FLOOR, 5.08, FLOOR + 0.10, 0.02, fill=tint("membrane", 0.55), color="ink", width=0.9)
    for x in (3.42, 4.94):
        c.path([(x, FLOOR + 0.10), (x + 0.08, FLOOR + 0.10), (x + 0.08, FLOOR + 1.04), (x, FLOOR + 1.04)], closed=True, fill=tint("membrane", 0.45), color="ink", width=0.9)


def hand(c, b, d, n):
    """A hand from the right that holds the rod like a pen, near its upper end."""
    g = b - d * 0.42
    sleeve = [(4.42, 2.52), (5.29, 2.72), (5.29, 3.40), (4.36, 3.12)]
    back = [(g[0] + 0.12, g[1] + 0.10), (3.52, 3.02), (3.86, 3.14), (4.40, 3.06), (4.46, 2.60), (4.10, 2.44), (3.76, 2.28), (3.46, 2.24), (3.30, 2.34)]
    for k, (e, mid, r0) in enumerate((((3.06, 2.14), (3.34, 2.16), (3.76, 2.36)), ((3.02, 2.28), (3.30, 2.34), (3.74, 2.52)))):
        c.path(curve_band([r0, mid, e], 0.17), closed=True, fill=tint("membrane", 0.56), color="ink", width=0.9)
    c.spline(back, closed=True, fill=SKIN, color="ink", width=1.0)
    c.path(curve_band([(3.92, 2.98), (3.50, 2.98), (3.22, 2.72), (3.00, 2.44)], 0.19), closed=True, fill=SKIN, color="ink", width=1.0)
    c.path(curve_band([(3.96, 2.62), (3.64, 2.56), (3.36, 2.52), (3.06, 2.36)], 0.18), closed=True, fill=SKIN, color="ink", width=1.0)
    c.spline([(3.72, 2.96), (3.90, 2.90), (4.05, 2.92)], color=None, fill=SKIN)
    c.path(oval_patch(3.98, 2.80, 0.17, 0.22), closed=True, fill=SKIN, color=None)
    c.path(sleeve, closed=True, fill="white", color="ink", width=1.0)
    c.path([(4.52, 2.56), (4.47, 3.14)], color="ink", width=0.6)


def oval_patch(x, y, a, b):
    return sh.blob(a, b, rough=0, n=40) + np.array([x, y])
