"""G2, Chapter 14, fig:g2-14-opening-plate (index.md). A spotted ear of maize and one kernel under the lens. The pattern of the ear is invented."""

import math

import numpy as np

from _g2_14 import CREAM, KERNEL, PURPLE, inch, scatter, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
TILT = 7.0
AT = (2.46, 2.18)          # the middle of the ear
LONG = 4.25


def radius(u):
    """Half the thickness of the ear at the place u from 0 (its foot) to 1 (its tip)."""
    return 0.80 * np.interp(u, [0, 0.05, 0.16, 0.42, 0.62, 0.78, 0.89, 0.96, 1.0], [0.70, 0.86, 0.97, 1.0, 0.93, 0.76, 0.54, 0.32, 0.10])


def ear(pts):
    p = np.asarray(pts, float)
    a = math.radians(TILT)
    x, y = p[:, 0] - LONG / 2, p[:, 1]
    return np.stack([AT[0] + x * math.cos(a) - y * math.sin(a), AT[1] + x * math.sin(a) + y * math.cos(a)], axis=1)


def leaf(c, pts, color="wall", k=0.55, ribs=5):
    """A husk leaf between two curved edges."""
    a, b = (sh.resample(sh.spline(np.array(q, float), 14), n=40) for q in pts)
    c.path(np.vstack([a, b[::-1]]), closed=True, fill=tint(color, k), color=color, width=1.0)
    for j in range(1, ribs + 1):
        t = j / (ribs + 1)
        c.spline(a * (1 - t) + b * t, color=tint(color, k - 0.28), width=0.6)


def one(c, x0, x1, y0, y1, kind, n, light):
    """A kernel seen from its top on the ear."""
    mx, my, a, b = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    base = {0: CREAM, 1: PURPLE, 2: CREAM, 3: CREAM}[kind]
    shape = sh.blob(a * 0.97, b * 0.96, rough=0, n=28, power=3.0) + np.array([mx, my])
    edge = tint("membrane", 0.15) if kind != 1 else tint("protein", 0.0)
    c.path(ear(shape), closed=True, fill=base, color=edge, width=0.6)
    if kind in (2, 3) and b > 0.030:
        rs = sh.rng("ear", n)
        got = []
        many, r = (int(rs.randint(9, 15)), 0.012) if kind == 2 else (int(rs.randint(2, 4)), 0.030)
        for _ in range(200):
            if len(got) == many:
                break
            u, v = rs.uniform(-0.72, 0.72, 2)
            p = np.array([mx + u * a, my + v * b])
            if all(np.hypot(*(p - q)) > 2.1 * r for q in got):
                got.append(p)
        for p in got:
            flat = min(1.0, b / 0.085)
            c.path(ear(sh.blob(r, r * flat, rough=0, n=12) + p), closed=True, fill=PURPLE, color=None)
    if light > 0.55:
        c.path(ear(sh.blob(a * 0.34, b * 0.16, rough=0, n=14) + np.array([mx - a * 0.18, my + b * 0.52])), closed=True, fill="white", color=None, opacity=0.55 if kind != 1 else 0.35)


@figure("g2-14-opening-plate", size=(W, H), aspect="equal",
        alt="An ear of maize lies across the picture with its husk folded back. Its kernels stand in rows. Some are pale yellow, some are dark purple, and many are pale with purple spots, some with a "
            "few large spots and some with many small ones. Below at the right a lens shows one kernel enlarged, with spots of two sizes.")
def plate(c):
    inch(c, W, H)
    # the husk behind the ear
    leaf(c, ([(0.62, 1.96), (0.30, 1.50), (0.40, 0.72), (1.10, 0.30)], [(0.95, 1.55), (0.86, 1.15), (0.92, 0.72), (1.10, 0.30)]))
    leaf(c, ([(0.70, 2.10), (0.45, 2.75), (0.90, 3.22), (2.00, 3.36)], [(0.95, 2.35), (0.95, 2.78), (1.30, 3.05), (2.00, 3.36)]), k=0.62)
    leaf(c, ([(0.66, 1.80), (0.90, 1.05), (1.75, 0.62), (2.95, 0.52)], [(0.95, 1.52), (1.20, 1.15), (1.85, 0.86), (2.95, 0.52)]), k=0.66)
    # the body of the ear
    u = np.linspace(0.075, 1, 60)
    top = np.stack([u * LONG, radius(u)], axis=1)
    c.path(ear(np.vstack([top, (top * [1, -1])[::-1]])), closed=True, fill=tint("membrane", 0.45), color="membrane", width=0.8)
    # rows of kernels, seen from the side: the rows at the edge are narrow
    rows = 9
    ang = np.linspace(-math.pi / 2, math.pi / 2, rows + 1)
    rs = sh.rng("ear", "kinds")
    wide = 0.166
    n = 0
    order = sorted(range(rows), key=lambda k: -abs(k - (rows - 1) / 2))
    for k in order:
        x = 0.27 + (0.5 * wide if k % 2 else 0.0)
        while x + wide < LONG:
            r = float(radius((x + wide / 2) / LONG))
            y0, y1 = r * math.sin(ang[k]), r * math.sin(ang[k + 1])
            if y1 - y0 < 0.022:
                break
            kind = int(rs.choice([0, 1, 2, 3], p=[0.27, 0.20, 0.34, 0.19]))
            n += 1
            one(c, x, x + wide, y0, y1, kind, n, math.cos((ang[k] + ang[k + 1]) / 2))
            x += wide
    # the leaf in front of its foot and the stalk
    leaf(c, ([(0.02, 1.98), (0.18, 2.24), (0.44, 2.60), (0.82, 2.78)], [(0.02, 1.66), (0.26, 1.56), (0.50, 1.32), (0.72, 1.08)]), k=0.50, ribs=7)
    c.path([(0.0, 1.98), (0.06, 1.98), (0.06, 1.66), (0.0, 1.66)], closed=True, fill=tint("wall", 0.25), color="wall", width=0.8)
    # the lens
    x, y, r = 4.05, 0.86, 0.78
    c.path([(x - 0.55, y - 0.56), (x - 1.02, y - 0.80)], color="ink", width=8.0)
    c.path([(x - 0.56, y - 0.565), (x - 1.01, y - 0.795)], color=tint("membrane", 0.35), width=6.0)
    c.circle((x, y), r, fill=tint("water", 0.94), color="ink", width=2.6)
    c.circle((x, y), r - 0.045, color=tint("ink", 0.55), width=0.8)
    s = 1.12
    q = np.array(sh.spline(KERNEL, 8, closed=True)) * s + [x, y - 0.01]
    c.path(q, closed=True, fill=CREAM, color=None)
    big = [(-0.18, 0.22, 0.105), (0.20, 0.02, 0.085), (0.02, -0.28, 0.075)]
    small = [p for p in scatter(4, 60, 0.018, gap=0.022) if all(math.hypot(p[0] - a, p[1] - b) > t + 0.05 for a, b, t in big)]
    for a, b, t in big + small:
        c.path(sh.place(sh.blob(t, t * 0.9, rough=0.05, rs=sh.rng("lens", int(1e4 * a)), n=26), (a, b)) * s + [x, y - 0.01], closed=True, fill=PURPLE, color=None)
    c.path(q, closed=True, color=tint("membrane", 0.0), width=1.4)
    c.path(sh.place(sh.blob(0.10, 0.030, rough=0, n=20), (x + 0.20, y + 0.42), -16), closed=True, fill="white", color=None, opacity=0.8)
