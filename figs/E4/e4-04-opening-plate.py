"""E4, Chapter 4, fig:e4-04-opening-plate (index.md). A river before the oxygen, and a lens with the grains of its sand.

The land is restored and invented. The grains follow the description of the Koegas sandstones by Johnson and co-workers (2014):
fine quartz sand with smaller round grains of pyrite and uraninite."""

import math

import numpy as np

from _e4_04 import BRASS, BRASS_EDGE, CODE, QUARTZ, clip, curve, cut_corners, oval, pale, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
X1 = 3.02               # the right edge of the landscape
LENS, R = (4.17, 1.72), 1.06


def ridge(c, pts, fill, base, width=0.6):
    top = curve(pts, n=10)
    c.polygon(np.concatenate([top, [(top[-1][0], base), (top[0][0], base)]]), fill=fill, color=None)
    c.path(top, color="ink", width=width)


def grains(c):
    rng = sh.rng("e4-04-plate", 5)
    seeds = []
    for _ in range(9000):                      # quartz first, then the small grains between them
        small = len([s for s in seeds if s[2] > 0.15]) >= 17
        a, r = 2 * math.pi * rng.rand(), (R + 0.12) * math.sqrt(rng.rand())
        size = 0.058 + 0.03 * rng.rand() if small else 0.18 + 0.05 * rng.rand()
        p = np.array([r * math.cos(a), r * math.sin(a)])
        if all(np.hypot(*(p - q[:2])) > (0.98 if small else 1.05) * (size + q[2]) for q in seeds):
            seeds.append(np.array([p[0], p[1], size]))
        if len(seeds) > 48:
            break
    lens = [np.array([R * math.cos(t), R * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 72, endpoint=False)]
    dark = min((s for s in seeds if s[2] < 0.15), key=lambda s: np.hypot(s[0] + 0.32, s[1] + 0.1))
    for s in seeds:
        p, r = s[:2], s[2]
        if r > 0.15:
            poly = [p + 0.62 * np.array(d) for d in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            for q in seeds:
                d = q[:2] - p
                n = float(np.hypot(*d))
                if 0 < n < 1.0:
                    poly = clip(poly, p + d * r / (r + q[2]) - d / n * 0.014, d / n)
            poly = cut_corners(poly, 0.12)
            fill, edge = (QUARTZ if rng.rand() < 0.7 else tint("rna", 0.84)), "muted"
        else:
            poly = [p + np.array(q) for q in sh.blob(r * 0.98, r * (0.8 + 0.18 * rng.rand()), rough=0.03, n=30)]
            fill, edge = (tint("ink", 0.05), "ink") if s is dark else (BRASS, BRASS_EDGE)
        for k in range(36):
            u = np.array([math.cos(k * math.pi / 18), math.sin(k * math.pi / 18)])
            if np.dot(p, u) + r > R - 0.35:
                poly = clip(poly, u * R, u) if poly else poly
        if len(poly) > 2:
            c.polygon([np.array(LENS) + q for q in poly], fill=fill, color=edge, width=0.6)
            if r < 0.15 and np.hypot(*p) + r < R:
                t = np.radians(np.linspace(110, 165, 8))
                c.path(np.stack([LENS[0] + p[0] + 0.6 * r * np.cos(t), LENS[1] + p[1] + 0.55 * r * np.sin(t)], axis=1), color="white", width=0.8)
    return lens, dark


@figure("e4-04-opening-plate", size=(W, H), aspect="equal",
        alt="On the left a wide river runs between bare grey hills under a hazy sky, with bars of sand, no plants and a far volcano. On the right a round lens shows the sand enlarged: pale"
            " quartz grains with corners, and between them smaller, smooth, round grains of brass-coloured pyrite and one small black grain of uraninite. A bar shows one tenth of a millimetre.")
def plate(c):
    c.view(0, W, 0, H)
    y0, y1, hor = 0.3, H - 0.08, 2.02
    c.polygon([(0.04, hor - 0.1), (X1, hor - 0.1), (X1, y1), (0.04, y1)], fill=tint("rna", 0.84), color=None)
    c.polygon([(0.04, hor + 0.52), (X1, hor + 0.52), (X1, y1), (0.04, y1)], fill=tint("rna", 0.9), color=None)
    c.circle((0.62, 2.78), 0.13, fill=tint("rna", 0.6), color=None, n=40)
    # the far volcano and its smoke
    for x, y, a, b in ((2.2, 2.66, 0.09, 0.07), (2.33, 2.78, 0.13, 0.09), (2.53, 2.87, 0.17, 0.1), (2.78, 2.93, 0.19, 0.1)):
        c.polygon(oval(x, y, a, b), fill=tint("muted", 0.72), color=None)
    ridge(c, [(1.5, 1.98), (1.8, 2.16), (2.02, 2.42), (2.12, 2.56), (2.24, 2.55), (2.36, 2.38), (2.62, 2.14), (X1, 2.0)], tint("muted", 0.62), 1.9)
    ridge(c, [(0.04, 2.3), (0.3, 2.42), (0.62, 2.3), (0.95, 2.36), (1.3, 2.14), (1.75, 2.06), (2.2, 2.1), (2.6, 2.04), (X1, 2.16)], tint("muted", 0.5), 1.8)
    ridge(c, [(0.04, 1.98), (0.4, 2.12), (0.8, 2.0), (1.2, 1.92), (1.6, 1.88), (2.1, 1.89), (2.5, 1.96), (X1, 1.88)], tint("muted", 0.36), 1.7)
    # the plain and the river in it
    c.polygon([(0.04, y0), (X1, y0), (X1, 1.84), (0.04, 1.84)], fill=pale(0.72), color=None)
    left = curve([(1.72, 1.86), (1.55, 1.76), (1.95, 1.6), (1.35, 1.36), (0.5, 1.12), (0.75, 0.82), (0.12, 0.5), (0.04, 0.44)], n=10)
    right = curve([(1.8, 1.86), (1.72, 1.77), (2.28, 1.62), (2.2, 1.36), (1.7, 1.14), (2.35, 0.86), (2.62, 0.52), (2.66, y0)], n=10)
    c.polygon(np.concatenate([left, [(0.04, y0), (2.66, y0)], right[::-1]]), fill=tint("water", 0.55), color=None)
    c.path(left, color="ink", width=0.6)
    c.path(right, color="ink", width=0.6)
    for pts in ([(1.42, 1.3), (1.7, 1.38), (1.98, 1.36), (1.78, 1.27), (1.5, 1.24)], [(0.72, 0.66), (1.15, 0.86), (1.75, 0.82), (2.02, 0.68), (1.5, 0.54), (1.0, 0.52)], [(1.72, 1.62), (1.88, 1.68), (2.08, 1.66), (1.95, 1.6)]):
        c.polygon(curve(pts, n=8, closed=True), fill=pale(0.62), color="ink", width=0.5)
    for x, y, n in ((0.55, 0.42, 0.3), (1.5, 0.42, 0.45), (2.2, 0.62, 0.25), (1.05, 1.06, 0.3), (1.3, 1.02, 0.2), (1.62, 1.5, 0.22), (2.0, 1.48, 0.12), (0.45, 0.6, 0.18)):
        u = np.linspace(0, 1, 20)
        c.path(np.stack([x + n * u, y + 0.012 * np.sin(u * 9)], axis=1), color="water", width=0.6)
    rng = sh.rng("e4-04-plain", 2)
    for _ in range(26):                         # stones on the plain
        x, y = 0.1 + 2.85 * rng.rand(), 0.36 + 1.35 * rng.rand()
        lx = np.interp(y, left[::-1, 1], left[::-1, 0])
        rx = np.interp(y, right[::-1, 1], right[::-1, 0])
        if x < lx - 0.1 or (x > rx + 0.1 and x < X1 - 0.08):
            c.polygon(oval(x, y, 0.018 + 0.03 * (1.8 - y) * rng.rand(), 0.014 + 0.014 * (1.8 - y)), fill=tint("muted", 0.45), color="ink", width=0.4)
    c.polygon([(0.04, y0), (X1, y0), (X1, y1), (0.04, y1)], fill=None, color="ink", width=0.8)
    # the lens
    spot = np.array([1.42, 0.7])
    d = np.array(LENS) - spot
    n = float(np.hypot(*d))
    a0 = math.atan2(d[1], d[0])
    for s in (1, -1):
        t = a0 + s * (math.pi / 2 + math.asin((R - 0.07) / n))
        u = np.array([math.cos(t), math.sin(t)])
        c.segment(spot + 0.07 * u, np.array(LENS) + R * u, color="ink", width=0.6)
    c.circle(tuple(spot), 0.07, fill="white", color="ink", width=1.0, n=40)
    c.circle(LENS, R, fill=tint("ink", 0.62), color=None, n=90)
    lens, dark = grains(c)
    c.circle(LENS, R, fill=None, color="ink", width=1.8, n=90)
    say(c, LENS[0], 3.02, "sand of the river, enlarged")
    c.segment((LENS[0] - 0.62, 0.5), (LENS[0] - 0.62 + 0.21, 0.5), color="ink", width=2.0)
    say(c, LENS[0] - 0.38, 0.5, "0.1 mm", pos="right")
    say(c, 1.53, 0.14, "the land, restored")
    say(c, LENS[0], 0.14, "grains as they are found")
