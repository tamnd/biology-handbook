"""P1, Chapter 3, fig:p1-03-opening-plate (index.md). Celery, potato, pear and coconut on a board. Not to one scale."""

import math

import numpy as np

from _p1_03 import SKIN_LINE, around, line, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.05
BOARD = tint("series2", 0.86)
GRAIN = tint("series2", 0.66)
PEEL = tint("series2", 0.42)
FLESH = "#F6EBC0"
CELERY = tint("plastid", 0.66)
RIDGE = tint("plastid", 0.25)
PEAR = "#A9B665"
FIBRE = tint("series2", 0.25)
SHELL = tint("ink", 0.15)


def leaflet(c, x, y, s, angle):
    t = np.linspace(-150, 150, 61)
    r = 0.34 + 0.16 * np.abs(np.cos(np.radians(t * 1.5))) ** 0.6 + 0.035 * np.cos(np.radians(t * 12))
    q = np.stack([0.35 + r * np.cos(np.radians(t)), r * np.sin(np.radians(t))], axis=1)
    c.polygon(sh.place(np.vstack([[(0.0, 0.0)], q]), (x, y), angle, s), fill="plastid", color=RIDGE, width=0.6)
    for a in (-55, 0, 55):
        c.path(sh.place([(0.05, 0), (0.35 + 0.30 * math.cos(math.radians(a)), 0.30 * math.sin(math.radians(a)))], (x, y), angle, s), color="white", width=0.5)


def celery(c):
    # the long piece
    y0, y1 = 0.24, 1.44
    u = np.linspace(0, 1, 30)
    x, half = 0.60, 0.17 + 0.07 * (1 - u) ** 2
    y = y0 + (y1 - y0) * u
    top = [(x + 0.17, y1), (x + 0.10, y1 + 0.05), (x + 0.03, y1 - 0.02), (x - 0.05, y1 + 0.05), (x - 0.11, y1), (x - 0.17, y1 + 0.03)]
    c.polygon(np.vstack([np.stack([x + half, y], axis=1), top, np.stack([x - half, y], axis=1)[::-1]]), fill=CELERY, color=RIDGE, width=1.0)
    for k in (-0.66, -0.33, 0.0, 0.33, 0.66):
        c.path(np.stack([x + k * half, y], axis=1), color=RIDGE, width=0.9)
    # the short piece, turned aside
    at = lambda v: sh.place(v, (0.80, 1.94), -24, 1.0)
    low = [(-0.16, -0.27), (-0.09, -0.31), (-0.02, -0.25), (0.05, -0.31), (0.11, -0.26), (0.16, -0.29)]
    c.polygon(at(low + [(0.13, 0.22), (0.07, 0.42), (-0.07, 0.42), (-0.13, 0.22)]), fill=CELERY, color=RIDGE, width=1.0)
    for k in (-0.66, -0.33, 0.0, 0.33, 0.66):
        c.path(at([(k * 0.16, -0.26), (k * 0.13, 0.22), (k * 0.07, 0.42)]), color=RIDGE, width=0.9)
    p = at([(0, 0.42)])[0]
    for a, s, m in ((118, 0.36, 0.10), (66, 0.40, 0.14), (14, 0.36, 0.10)):
        q = around(*p, m, a)
        c.path([p, q], color=RIDGE, width=1.8)
        leaflet(c, *q, s, a)
    # the strings
    b = at(low)
    for (x0, yy), k, sag in ((top[1], 4, 0.05), (top[3], 2, -0.04), (top[5], 0, -0.09)):
        e = b[k]
        c.spline([(x0, yy - 0.03), ((x0 + e[0]) / 2 + sag, (yy + e[1]) / 2 - 0.02), (e[0], e[1] + 0.03)], color="ink", width=0.9)


def potato(c):
    x, y = 1.86, 1.12
    rs = sh.rng("p1-03-potato")
    body = sh.blob(0.62, 0.45, 0.05, rs=rs, n=60) + (x, y)
    c.polygon(body, fill=PEEL, color=SKIN_LINE, width=1.1)
    for a, b in ((-0.42, 0.02), (0.38, -0.20), (0.44, 0.12), (-0.20, -0.30)):
        c.spline([(x + a - 0.05, y + b + 0.01), (x + a, y + b - 0.018), (x + a + 0.05, y + b + 0.01)], color=SKIN_LINE, width=1.1)
    # the bare strip and the peel that hangs over
    mid = curve_(x - 0.24, y + 0.36, x + 0.16, y - 0.33, 0.10)
    c.polygon(sh.tube(mid, 0.24 * np.clip(np.minimum(np.linspace(0, 1, 40), np.linspace(1, 0, 40)) / 0.12, 0.2, 1) ** 0.5), fill=FLESH, color=SKIN_LINE, width=0.9)
    strip = sh.spline([(x + 0.13, y - 0.31), (x + 0.27, y - 0.50), (x + 0.42, y - 0.53), (x + 0.52, y - 0.62), (x + 0.66, y - 0.60)], 10)
    c.polygon(sh.tube(strip, np.linspace(0.22, 0.13, len(strip))), fill=FLESH, color=SKIN_LINE, width=0.9)
    n = sh.normals(strip)
    c.polygon(np.vstack([strip + n * np.linspace(0.11, 0.065, len(strip))[:, None], (strip + n * np.linspace(0.075, 0.03, len(strip))[:, None])[::-1]]), fill=PEEL, color=None)


def curve_(x0, y0, x1, y1, bow):
    t = np.linspace(0, 1, 40)
    return np.stack([x0 + (x1 - x0) * t + bow * np.sin(np.pi * t), y0 + (y1 - y0) * t], axis=1)


def pear(c):
    x, y = 3.12, 1.20
    half = [(0.0, 0.92), (0.10, 0.90), (0.18, 0.74), (0.24, 0.48), (0.40, 0.18), (0.50, -0.14), (0.45, -0.44), (0.26, -0.62), (0.07, -0.64), (0.0, -0.60)]
    p = sh.spline(half, 8)
    q = np.vstack([p, (p * [-1, 1])[::-1][1:-1]]) * 0.92
    line(c, (x, y + 0.82), (x + 0.03, y + 0.98), (x + 0.11, y + 1.10), color=SKIN_LINE, width=3.0)
    c.polygon(q + (x, y), fill=PEAR, color=SKIN_LINE, width=1.1)
    c.polygon(q * [0.90, 0.93] + (x, y), fill=FLESH, color=None)
    c.path([(x, y + 0.78), (x, y + 0.14)], color=GRAIN, width=0.9)
    c.path([(x, y - 0.46), (x, y - 0.54)], color=SKIN_LINE, width=2.0)
    core = sh.spline([(0, 0.14), (0.16, 0.02), (0.20, -0.16), (0.12, -0.36), (0, -0.44), (-0.12, -0.36), (-0.20, -0.16), (-0.16, 0.02)], 8, closed=True) + (x, y)
    c.polygon(core, fill=tint("wall", 0.72), color=GRAIN, width=0.8)
    for m in (1, -1):
        s = sh.spline([(0, 0.11), (0.045, 0.0), (0.04, -0.07), (0, -0.10), (-0.04, -0.07), (-0.045, 0.0)], 6, closed=True)
        c.polygon(sh.place(s, (x + m * 0.085, y - 0.15), -m * 12), fill=SHELL, color="ink", width=0.6)
    rs = sh.rng("p1-03-grit")
    dots = []
    for _ in range(400):
        a, r = rs.uniform(0, 360), 0.16 + 0.17 * rs.uniform() ** 1.7
        p = np.array([r * math.cos(math.radians(a)), -0.15 + 1.45 * r * math.sin(math.radians(a))])
        if not sh.inside(core - (x, y), p[None] * 0.93 + [0, -0.01])[0] and all(np.hypot(*(p - d)) > 0.035 for d in dots) and len(dots) < 75 and sh.inside(q * 0.84, p[None])[0]:
            dots.append(p)
    c.stipple(np.array(dots) + (x, y), 0.022, color=tint("ink", 0.25), layer=2)


def coconut(c):
    x, y = 4.41, 1.20
    rs = sh.rng("p1-03-coir")
    c.polygon(sh.blob(0.76, 0.83, 0.03, rs=rs, n=60) + (x, y), fill=tint("series2", 0.45), color=SKIN_LINE, width=1.2)
    for k in range(150):
        a, r = rs.uniform(0, 360), rs.uniform(0.50, 0.70)
        long = rs.uniform(8, 20)
        c.spline([around(x, y, r * (1 + 0.05 * math.sin(2 * math.radians(a + d))) + 0.012 * rs.normal(), a + d) * [1, 1.0] for d in np.linspace(0, long, 4)], color=FIBRE if k % 3 else GRAIN, width=0.5)
    c.polygon(oval(x, y, 0.475, 0.50), fill=SHELL, color="ink", width=0.8)
    c.polygon(oval(x, y, 0.435, 0.46), fill="white", color=None)
    c.polygon(oval(x, y, 0.315, 0.34), fill=tint("ink", 0.84), color=tint("ink", 0.55), width=0.7)
    c.polygon(sh.spline([around(x, y, 0.30, a) for a in np.linspace(35, 175, 12)] + [around(x, y + 0.03, 0.22, a) for a in np.linspace(165, 45, 8)], 4, closed=True), fill=tint("ink", 0.72), color=None)


@figure("p1-03-opening-plate", size=(W, H), aspect="equal",
        alt="Four plant parts lie in a row on a wooden board. From left to right: a stalk of celery, broken near its leafy top, with three thin strings that hang "
            "between the two pieces; a potato with a strip of brown peel turned back from the yellow flesh; half a pear with a core, two seeds and small dots around "
            "the core; and half a coconut with its thick coat of fibres, its thin hard shell and its white flesh.")
def plate(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.02, 0.04, W - 0.02, H - 0.03, 0.12, fill=BOARD, color=GRAIN, width=1.2)
    rs = sh.rng("p1-03-board")
    for y in np.arange(0.22, H - 0.12, 0.235):
        u = np.linspace(0.07, W - 0.07, 14)
        c.spline(np.stack([u, y + 0.018 * np.cumsum(rs.normal(size=14)) * 0.5], axis=1), color=GRAIN, width=0.5)
    celery(c)
    potato(c)
    pear(c)
    coconut(c)
