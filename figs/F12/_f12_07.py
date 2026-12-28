"""Helpers shared by the figures of F12, Chapter 7, "Visitors". One unit of a drawing is one inch on the page.

Each animal is drawn from points in its own box, about one unit long, and `put` moves, turns and scales it. An animal from
the side looks to the right, and an animal from above has its head at the top. With mark=True, the one mark that tells the
animal apart is in the accent colour.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "F12"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.62)
LIGHT = tint("ink", 0.80)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
WATER = tint("muted", 0.84)
CLEAR = tint("muted", 0.95)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.40)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, turn=0.0, n=48):
    u = np.linspace(0, 2 * np.pi, n, endpoint=False)
    p = np.stack([a * np.cos(u), (b or a) * np.sin(u)], axis=1)
    return sh.place(p, (x, y), turn) if turn else p + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def mirror(half, n=8):
    """A closed outline from its right half, given from the top to the bottom, both on the line x = 0."""
    p = sh.spline(half, n)
    return np.vstack([p, (p * [-1, 1])[::-1][1:-1]])


def shape(c, q, pts, fill=GREY, width=0.9, k=1.0, color="ink"):
    c.polygon(q(pts), fill=fill, color=color, width=width * k)


def box(c, x0, y0, x1, y1, fill="white", width=0.9, color="ink"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def blade(a, b, thin, wide, power=0.8):
    """The outline of a wing from its root a to its tip b."""
    a, b = np.array(a, float), np.array(b, float)
    t = np.linspace(0, 1, 26)
    return sh.tube(a + (b - a) * t[:, None], thin + wide * np.sin(np.pi * t**1.25 * 0.92) ** power)


def bands(c, q, outline, xs, lean=0.0, wide=2.6, k=1.0, color=DARK):
    """Dark bands across a lying outline at the places xs, kept inside its edge."""
    p = np.asarray(outline)
    for x in xs:
        hit = []
        for a, b in zip(p, np.roll(p, -1, axis=0)):
            if (a[0] - x) * (b[0] - x) < 0:
                hit.append(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))
        if len(hit) >= 2:
            lo, hi = min(hit) + 0.012, max(hit) - 0.012
            c.spline(list(q([(x + lean, lo), (x, (lo + hi) / 2), (x + lean, hi)])), color=color, width=wide * k)


# ------------------------------------------------------------------------------------------------ the nine visitors
def bee(c, q, k=1.0, mark=True):
    """A honey bee from the side: furry, with a lump of pollen on the hind leg."""
    for pts in ([(0.20, -0.02), (0.27, -0.16), (0.22, -0.27), (0.29, -0.30)], [(0.10, -0.05), (0.12, -0.20), (0.06, -0.30), (0.12, -0.33)]):
        line(c, *q(pts), width=1.6 * k)
    line(c, *q([(0.0, -0.05), (-0.06, -0.17), (-0.16, -0.24), (-0.13, -0.35), (-0.06, -0.37)]), width=1.8 * k)
    body = closed((0.02, 0.10), (-0.14, 0.17), (-0.32, 0.12), (-0.48, -0.04), (-0.36, -0.13), (-0.16, -0.13), (0.0, -0.06))
    shape(c, q, body, tint("ink", 0.72), 1.0, k)
    bands(c, q, body, (-0.10, -0.20, -0.30, -0.39), -0.02, 3.0, k)
    for a, b, wide in (((0.08, 0.14), (-0.42, 0.42), 0.17), ((0.03, 0.11), (-0.34, 0.24), 0.11)):
        shape(c, q, blade(a, b, 0.02, wide), CLEAR, 0.8, k)
    line(c, *q([(0.05, 0.16), (-0.14, 0.27), (-0.34, 0.38)]), width=0.5 * k)
    chest = oval(0.13, 0.05, 0.165, 0.15)
    for a in np.linspace(0, 2 * np.pi, 34, endpoint=False):
        u = np.array([np.cos(a), np.sin(a)])
        c.path(q([(0.13 + 0.155 * u[0], 0.05 + 0.14 * u[1]), (0.13 + 0.215 * u[0], 0.05 + 0.20 * u[1])]), color="ink", width=0.6 * k)
    shape(c, q, chest, SOFT, 0.7, k)
    shape(c, q, closed((0.27, 0.13), (0.37, 0.12), (0.41, 0.0), (0.36, -0.12), (0.28, -0.06)), SOFT, 0.9, k)
    shape(c, q, oval(0.345, 0.02, 0.033, 0.075, 12), DARK, 0.5, k)
    line(c, *q([(0.38, 0.10), (0.46, 0.16), (0.52, 0.06)]), width=1.2 * k)
    line(c, *q([(0.37, -0.11), (0.40, -0.18)]), width=1.0 * k)
    if mark is not None:
        shape(c, q, oval(-0.125, -0.225, 0.088, 0.066, 60), RED if mark else LIGHT, 0.9, k)


def wasp(c, q, k=1.0, mark=True):
    """A common wasp from the side: smooth, with a waist like a thread."""
    for pts in ([(0.22, -0.02), (0.30, -0.15), (0.26, -0.28), (0.33, -0.31)], [(0.13, -0.05), (0.13, -0.20), (0.06, -0.31), (0.12, -0.34)],
                [(0.05, -0.05), (-0.04, -0.18), (-0.16, -0.30), (-0.10, -0.35)]):
        line(c, *q(pts), width=1.4 * k)
    c.path(q([(0.03, 0.035), (-0.075, 0.025)]), color="accent" if mark else "ink", width=(3.4 if mark else 2.0) * k)
    tail = closed((-0.07, 0.035), (-0.12, 0.13), (-0.24, 0.15), (-0.40, 0.05), (-0.56, -0.13), (-0.38, -0.11), (-0.18, -0.10), (-0.10, -0.05), n=8)
    shape(c, q, tail, "white", 1.0, k)
    bands(c, q, tail, (-0.12, -0.21, -0.30, -0.39, -0.47), -0.03, 3.0, k)
    for a, b, wide in (((0.13, 0.15), (-0.40, 0.40), 0.11), ((0.09, 0.14), (-0.30, 0.29), 0.07)):
        shape(c, q, blade(a, b, 0.02, wide), CLEAR, 0.8, k)
    line(c, *q([(0.10, 0.17), (-0.12, 0.28), (-0.34, 0.375)]), width=0.5 * k)
    shape(c, q, oval(0.15, 0.05, 0.13, 0.115), DARK, 0.9, k)
    c.path(q([(0.21, 0.15), (0.25, 0.10)]), color="white", width=1.4 * k)
    shape(c, q, closed((0.29, 0.14), (0.38, 0.12), (0.41, 0.0), (0.35, -0.10), (0.29, -0.04)), LIGHT, 0.9, k)
    shape(c, q, oval(0.33, 0.055, 0.032, 0.062, 8), DARK, 0.5, k)
    line(c, *q([(0.37, 0.11), (0.45, 0.20), (0.56, 0.14)]), width=1.5 * k)


def hoverfly(c, q, k=1.0, mark=True):
    """A hoverfly from above: one pair of wings, large eyes, a broad banded body."""
    for m in (1, -1):
        for a, b in (((0.10, 0.18), (0.24, 0.30)), ((0.11, 0.05), (0.25, -0.10)), ((0.08, 0.0), (0.18, -0.30))):
            c.path(q(np.array([a, ((a[0] + b[0]) / 2 + 0.03, (a[1] + b[1]) / 2 + 0.02), b]) * [m, 1]), color="ink", width=1.0 * k)
    body = mirror([(0, 0.02), (0.13, 0.0), (0.18, -0.14), (0.15, -0.33), (0.06, -0.46), (0, -0.48)])
    shape(c, q, body, "white", 1.0, k)
    for y in (-0.05, -0.17, -0.29, -0.39):
        a = {-0.05: 0.135, -0.17: 0.165, -0.29: 0.145, -0.39: 0.095}[y]
        c.path(q([(-a, y - 0.01), (0, y + 0.01), (a, y - 0.01)]), color=DARK, width=3.2 * k)
    for m in (1, -1):
        shape(c, q, blade((0.09, 0.14), (0.58, 0.02), 0.03, 0.15) * [m, 1], SHADE if mark else CLEAR, 0.9, k)
        line(c, *q(np.array([(0.12, 0.15), (0.34, 0.12), (0.53, 0.05)]) * [m, 1]), width=0.5 * k)
    shape(c, q, oval(0, 0.13, 0.135, 0.13), GREY, 0.9, k)
    shape(c, q, oval(0, 0.31, 0.15, 0.085), GREY, 0.7, k)
    for m in (1, -1):
        shape(c, q, oval(m * 0.085, 0.31, 0.078, 0.092, -12 * m), RED if mark else SOFT, 0.8, k)
        c.path(q(np.array([(0.02, 0.38), (0.04, 0.43)]) * [m, 1]), color="ink", width=1.0 * k)


def housefly(c, q, k=1.0, mark=True):
    """A house fly from above: four dark stripes on the back."""
    for m in (1, -1):
        for a, b, d in (((0.10, 0.18), (0.24, 0.28), (0.28, 0.40)), ((0.13, 0.08), (0.32, 0.04), (0.42, -0.06)), ((0.10, 0.0), (0.24, -0.16), (0.32, -0.34))):
            c.path(q(np.array([a, b, d]) * [m, 1]), color="ink", width=1.3 * k)
    shape(c, q, mirror([(0, 0.02), (0.15, 0.0), (0.18, -0.14), (0.12, -0.30), (0, -0.36)]), SOFT, 0.9, k)
    for m in (1, -1):
        shape(c, q, blade((0.09, 0.08), (0.30, -0.46), 0.03, 0.20) * [m, 1], CLEAR, 0.9, k)
        line(c, *q(np.array([(0.11, 0.06), (0.21, -0.18), (0.27, -0.42)]) * [m, 1]), width=0.5 * k)
        line(c, *q(np.array([(0.10, 0.02), (0.13, -0.20), (0.20, -0.40)]) * [m, 1]), width=0.5 * k)
    shape(c, q, mirror([(0, 0.27), (0.11, 0.25), (0.165, 0.12), (0.14, -0.02), (0.05, -0.08), (0, -0.09)]), LIGHT, 0.9, k)
    for x in (-0.095, -0.033, 0.033, 0.095):
        d = 0.03 if abs(x) > 0.05 else 0.0
        c.path(q([(x, 0.225 - d), (x * 0.95, -0.03 + d)]), color="accent" if mark else "ink", width=2.0 * k)
    shape(c, q, oval(0, 0.35, 0.14, 0.085), LIGHT, 0.8, k)
    for m in (1, -1):
        shape(c, q, oval(m * 0.095, 0.35, 0.052, 0.085, -8 * m), GREY, 0.7, k)


def mosquito(c, q, k=1.0, mark=True, tone=None):
    """A mosquito from the side, with bent back and needle. tone colours its body."""
    for pts in ([(0.16, 0.06), (0.26, 0.22), (0.38, 0.02), (0.44, -0.30)], [(0.10, 0.04), (0.06, 0.20), (0.10, -0.06), (0.13, -0.31)],
                [(0.03, 0.05), (-0.14, 0.24), (-0.28, 0.02), (-0.34, -0.29)]):
        c.path(q(pts), color="ink", width=1.1 * k)
        for a, b in zip(pts[1:], pts[2:]):
            for u in (0.35, 0.70):
                p, r = np.array(a) + (np.array(b) - a) * u, np.array(a) + (np.array(b) - a) * (u + 0.10)
                c.path(q([p, r]), color="white", width=0.8 * k)
    line(c, *q([(0.02, 0.06), (-0.18, 0.0), (-0.38, -0.09)]), width=5.2 * k, color=tone or DARK)
    for x, y in ((-0.08, 0.035), (-0.17, 0.005), (-0.26, -0.035)):
        c.path(q([(x, y - 0.035), (x + 0.005, y + 0.04)]), color="white", width=1.1 * k)
    shape(c, q, blade((0.07, 0.14), (-0.42, 0.06), 0.02, 0.09), CLEAR, 0.8, k)
    shape(c, q, closed((0.02, 0.04), (0.02, 0.13), (0.10, 0.19), (0.19, 0.14), (0.20, 0.05), (0.11, 0.0)), tone or GREY, 0.9, k)
    c.path(q([(0.27, 0.02), (0.50, -0.17)]), color="accent" if mark else "ink", width=(2.4 if mark else 1.4) * k)
    shape(c, q, oval(0.255, 0.045, 0.058, 0.055), tone or DARK, 0.7, k)
    line(c, *q([(0.29, 0.06), (0.40, 0.09), (0.50, 0.02)]), width=0.8 * k)


def ant(c, q, k=1.0, mark=True):
    """A garden ant from the side, with bent feelers."""
    for pts in ([(0.10, 0.0), (0.20, 0.08), (0.27, -0.10), (0.33, -0.20)], [(0.04, 0.0), (0.03, 0.10), (0.05, -0.08), (0.07, -0.20)],
                [(-0.02, 0.0), (-0.15, 0.10), (-0.24, -0.08), (-0.32, -0.20)]):
        c.path(q(pts), color="ink", width=1.4 * k)
    c.path(q([(-0.08, -0.01), (-0.18, -0.02)]), color="ink", width=2.0 * k)
    shape(c, q, closed((-0.10, -0.02), (-0.12, 0.07), (-0.155, -0.02), n=6), GREY, 0.7, k)
    tail = closed((-0.17, 0.0), (-0.24, 0.11), (-0.38, 0.11), (-0.50, -0.02), (-0.38, -0.12), (-0.24, -0.10))
    shape(c, q, tail, GREY, 0.9, k)
    bands(c, q, tail, (-0.29, -0.39), -0.02, 0.8, k, "ink")
    shape(c, q, closed((-0.09, -0.03), (-0.05, 0.05), (0.06, 0.09), (0.16, 0.05), (0.15, -0.02), (0.02, -0.05)), GREY, 0.9, k)
    shape(c, q, closed((0.15, 0.06), (0.22, 0.14), (0.33, 0.10), (0.38, -0.02), (0.30, -0.06), (0.19, -0.01)), GREY, 0.9, k)
    shape(c, q, oval(0.275, 0.065, 0.022, 0.028), "ink", 0.3, k)
    for dx in (0.0, 0.05):
        c.path(q([(0.30 + dx * 0.4, 0.09 - dx * 0.4), (0.40 + dx, 0.27 - dx), (0.56 + dx, 0.13 - dx)]), color="accent" if mark else "ink", width=(2.0 if mark else 1.2) * k)


def moth(c, q, k=1.0, mark=True):
    """A moth from above with open wings, the scales drawn as short dashes."""
    for m in (1, -1):
        back = closed((0.03, 0.02), (0.30, 0.02), (0.44, -0.12), (0.34, -0.31), (0.16, -0.33), (0.05, -0.14)) * [m, 1]
        fore = closed((0.03, 0.14), (0.28, 0.30), (0.54, 0.34), (0.55, 0.20), (0.40, 0.03), (0.16, -0.02), (0.04, 0.0)) * [m, 1]
        shape(c, q, back, SHADE if mark else FAINT, 0.9, k)
        shape(c, q, fore, SHADE if mark else LIGHT, 0.9, k)
        rs = sh.rng("f12-07", "scales")
        for region in (fore, back):
            b = sh.box(region)
            for _ in range(64):
                p = np.array([rs.uniform(b[0], b[1]), rs.uniform(b[2], b[3])])
                d = np.array([m * 0.030, 0.008])
                if sh.inside(region, np.array([p - d, p + 2 * d])).all():
                    c.path(q([p, p + d]), color="accent" if mark else GREY, width=0.7 * k)
        shape(c, q, oval(m * 0.33, 0.19, 0.045), "white", 0.7, k)
        line(c, *q(np.array([(0.02, 0.20), (0.09, 0.32), (0.20, 0.40)]) * [m, 1]), width=1.0 * k)
        for u in np.linspace(0.25, 0.95, 7):
            p = np.array([0.02 + 0.18 * u, 0.20 + 0.24 * u - 0.04 * u * u])
            c.path(q(np.array([p, p + [0.035, -0.015]]) * [m, 1]), color="ink", width=0.5 * k)
    shape(c, q, mirror([(0, 0.05), (0.065, 0.0), (0.06, -0.20), (0.02, -0.34), (0, -0.35)]), SOFT, 0.8, k)
    for y in (-0.07, -0.14, -0.21, -0.27):
        c.path(q([(-0.05, y), (0.05, y)]), color="ink", width=0.5 * k)
    shape(c, q, oval(0, 0.09, 0.085, 0.10), SOFT, 0.8, k)
    shape(c, q, oval(0, 0.205, 0.055, 0.045), GREY, 0.7, k)


def gecko(c, q, k=1.0, mark=True):
    """A house gecko from above, head at the top: broad toes and a long tail."""
    for m in (1, -1):
        for root, knee, foot, turn in (((0.07, 0.17), (0.21, 0.21), (0.25, 0.36), 78), ((0.06, -0.10), (0.21, -0.07), (0.27, -0.23), -55)):
            c.polygon(q(sh.tube(sh.spline([root, knee, foot], 10), 0.052) * [m, 1]), fill=LIGHT, color="ink", width=0.8 * k)
            for d in (-60, -30, 0, 30, 60):
                a = np.radians(turn + d)
                u = np.array([np.cos(a), np.sin(a)])
                p = np.array(foot) + u * 0.058
                c.polygon(q(oval(*p, 0.040, 0.021, turn + d, 20) * [m, 1]), fill=RED if mark else LIGHT, color="ink", width=0.6 * k)
    trunk = sh.spline([(0, 0.24), (0.0, 0.05), (0.0, -0.14), (0.03, -0.32), (-0.04, -0.52), (0.02, -0.72)], 14)
    t = np.linspace(0, 1, len(trunk))
    wide = np.interp(t, [0, 0.15, 0.35, 0.50, 0.58, 0.72, 1.0], [0.10, 0.15, 0.165, 0.11, 0.085, 0.07, 0.012])
    c.polygon(q(sh.tube(trunk, wide)), fill=LIGHT, color="ink", width=0.9 * k)
    shape(c, q, mirror([(0, 0.47), (0.055, 0.43), (0.095, 0.33), (0.075, 0.24), (0, 0.22)]), LIGHT, 0.9, k)
    for m in (1, -1):
        shape(c, q, oval(m * 0.066, 0.365, 0.024, 0.03), "ink", 0.4, k)
    for x, y in ((0.03, 0.12), (-0.04, 0.05), (0.035, -0.02), (-0.03, -0.09), (0.01, 0.19)):
        shape(c, q, oval(x, y, 0.020, 0.014), SOFT, 0.0, k, None)


def spider(c, q, k=1.0, mark=True):
    """A spider from above: eight legs, two parts of the body, no feelers."""
    for m in (1, -1):
        for pts in ([(0.06, 0.16), (0.20, 0.36), (0.30, 0.52)], [(0.09, 0.12), (0.32, 0.24), (0.48, 0.30)],
                    [(0.09, 0.06), (0.32, 0.02), (0.46, -0.16)], [(0.06, 0.02), (0.22, -0.16), (0.30, -0.44)]):
            c.path(q(np.array(pts) * [m, 1]), color="accent" if mark else "ink", width=(2.0 if mark else 1.1) * k)
        c.path(q(np.array([(0.035, 0.20), (0.055, 0.27), (0.03, 0.31)]) * [m, 1]), color="ink", width=1.1 * k)
    shape(c, q, mirror([(0, 0.02), (0.11, -0.03), (0.16, -0.16), (0.10, -0.31), (0, -0.36)]), SOFT, 0.9, k)
    for y, a in ((-0.09, 0.06), (-0.16, 0.07), (-0.23, 0.05)):
        c.path(q([(-a, y - 0.02), (0, y + 0.015), (a, y - 0.02)]), color="ink", width=0.7 * k)
    shape(c, q, mirror([(0, 0.22), (0.06, 0.19), (0.10, 0.09), (0.06, 0.0), (0, -0.02)]), GREY, 0.9, k)


# ------------------------------------------------------------------------------------------------ the young of the mosquito
def larva(c, x, y, s, side=1, color=GREY, k=1.0):
    """A wriggler that hangs head down with its breathing tube at the surface, the point (x, y)."""
    p = sh.spline([(0.0, 0.0), (0.05, -0.10), (0.14, -0.22), (0.20, -0.42), (0.19, -0.62)], 8) * [side, 1] * s + [x, y]
    t = np.linspace(0, 1, len(p))
    for u in (0.35, 0.50, 0.65):
        i = int(u * (len(p) - 1))
        for m in (1, -1):
            c.path([p[i], p[i] + np.array([m * 0.11, -0.03]) * s], color="ink", width=0.5 * k)
    c.polygon(sh.tube(p, np.interp(t, [0, 0.12, 0.22, 0.6, 1.0], [0.030, 0.035, 0.075, 0.10, 0.13]) * s), fill=color, color="ink", width=0.8 * k)
    q = p[-1]
    for m in (1, -1):
        c.path([q + np.array([m * 0.05, -0.02]) * s, q + np.array([m * 0.15, 0.03]) * s], color="ink", width=0.6 * k)
    c.polygon(oval(q[0], q[1] - 0.05 * s, 0.085 * s, 0.075 * s), fill=color, color="ink", width=0.8 * k)
    for m in (1, -1):
        c.path([q + np.array([m * 0.03, -0.12]) * s, q + np.array([m * 0.05, -0.18]) * s], color="ink", width=0.8 * k)


def pupa(c, x, y, s, side=1, color=GREY, k=1.0):
    """A pupa like a comma, with its two breathing horns at the surface, the point (x, y)."""
    q = lambda pts: np.asarray(pts, float) * [side, 1] * s + [x, y]
    tail = sh.spline([(0.10, -0.24), (-0.10, -0.34), (-0.20, -0.48), (-0.08, -0.62), (0.08, -0.62)], 8)
    c.polygon(q(sh.tube(tail, np.linspace(0.20, 0.07, len(tail)))), fill=color, color="ink", width=0.8 * k)
    c.polygon(q(oval(0.10, -0.625, 0.07, 0.04, 10)), fill="white", color="ink", width=0.7 * k)
    for i in (12, 17, 22, 27):
        a = tail[i]
        c.path(q([a + [-0.04, 0.05], a + [0.05, -0.04]]), color="ink", width=0.5 * k)
    c.polygon(q(oval(0.10, -0.20, 0.20, 0.165, -20)), fill=color, color="ink", width=0.9 * k)
    c.path(q([(0.04, -0.06), (0.0, 0.0)]), color="ink", width=1.8 * k)
    c.path(q([(0.14, -0.05), (0.12, 0.0)]), color="ink", width=1.8 * k)
    c.polygon(q(oval(0.20, -0.21, 0.035, 0.045)), fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ things of the home
def pail(c, x, y, wide, high, water=0.6, cut=False, fill="white", wet=WATER, handle=True, k=1.0):
    """A bucket on the ground at (x, y), the middle of its foot. Returns the height of the water."""
    a, b = wide * 0.38, wide * 0.5
    side = lambda u: a + (b - a) * u
    ys = y + high * water
    if cut:
        c.polygon([(x - a, y), (x + a, y), (x + side(water), ys), (x - side(water), ys)], fill=wet, color=None)
        c.path([(x - b, y + high), (x - a, y), (x + a, y), (x + b, y + high)], color="ink", width=2.0 * k)
        c.path([(x - side(water), ys), (x + side(water), ys)], color="ink", width=0.7 * k)
        return ys
    if handle:
        t = np.linspace(0, np.pi, 24)
        c.path(np.stack([x + b * np.cos(t), y + high + 0.42 * wide * np.sin(t)], axis=1), color="ink", width=1.1 * k)
    c.polygon([(x - b, y + high), (x - a, y), (x + a, y), (x + b, y + high)], fill=fill, color="ink", width=1.0 * k)
    c.polygon(oval(x, y + high, b, 0.13 * wide), fill="white", color="ink", width=1.0 * k)
    if water:
        c.polygon(oval(x, y + high - 0.012, b * 0.88, 0.088 * wide), fill=wet, color="ink", width=0.6 * k)
    return y + high


def glass(c, x, y, wide, high, drink=SHADE, lid=False, k=1.0):
    """A glass of a sweet drink, the middle of its foot at (x, y)."""
    a, b = wide * 0.40, wide * 0.5
    s = lambda u: a + (b - a) * u
    c.polygon([(x - s(0.05) * 0.9, y + 0.05 * high), (x + s(0.05) * 0.9, y + 0.05 * high), (x + s(0.72) * 0.94, y + 0.72 * high), (x - s(0.72) * 0.94, y + 0.72 * high)],
              fill=drink, color=None)
    c.path([(x - b, y + high), (x - a, y), (x + a, y), (x + b, y + high)], color="ink", width=1.2 * k)
    c.path([(x - s(0.72) * 0.94, y + 0.72 * high), (x + s(0.72) * 0.94, y + 0.72 * high)], color="ink", width=0.6 * k)
    if lid:
        c.rounded_rect(x - b - 0.03, y + high - 0.005, x + b + 0.03, y + high + 0.07, 0.025, color="ink", width=1.0 * k, fill=RED)
        c.polygon(oval(x, y + high + 0.095, 0.035, 0.028), fill=RED, color="ink", width=0.8 * k)


def pot(c, x, y, wide, high, fill=LIGHT, k=1.0):
    c.polygon([(x - wide * 0.42, y + high * 0.75), (x - wide * 0.30, y), (x + wide * 0.30, y), (x + wide * 0.42, y + high * 0.75)], fill=fill, color="ink", width=1.0 * k)
    box(c, x - wide * 0.5, y + high * 0.75, x + wide * 0.5, y + high, fill=fill, width=1.0 * k)


def flower(c, x, y, r, color=PALE, n=6, k=1.0):
    for a in np.arange(n) * 360 / n + 15:
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        c.polygon(oval(x + u[0] * r * 0.62, y + u[1] * r * 0.62, r * 0.42, r * 0.26, a), fill=color, color="ink", width=0.7 * k)
    c.circle((x, y), r * 0.28, fill=SOFT, color="ink", width=0.7 * k)


def leaf(c, a, b, wide, fill=FAINT, k=1.0):
    c.polygon(blade(a, b, 0.004, wide), fill=fill, color="ink", width=0.7 * k)
    c.path([a, tuple(np.array(a) + 0.8 * (np.array(b) - np.array(a)))], color="ink", width=0.4 * k)


def nest(c, x, y, r, combs, torn=False, k=1.0):
    """A paper nest cut open: a striped cover, layers of cells, a door below."""
    t = np.radians(np.linspace(-80, 260, 90))
    rough = 1 + 0.018 * np.sin(t * 9)
    outer = np.stack([x + r * np.cos(t) * rough, y + r * 1.06 * np.sin(t) * rough], axis=1)
    inner = np.stack([x + r * 0.84 * np.cos(t), y + r * 0.90 * np.sin(t)], axis=1)
    c.polygon(np.vstack([outer, inner[::-1]]), fill=LIGHT, color="ink", width=0.9 * k)
    for f in (0.89, 0.95):
        c.path(np.stack([x + r * f * np.cos(t), y + r * (f + 0.06) * np.sin(t)], axis=1), color="ink", width=0.35 * k)
    for j in range(combs):
        yy = y + r * (0.62 - 1.10 * j / max(combs - 1, 1)) if combs > 1 else y
        half = 0.80 * r * np.sqrt(max(0.05, 1 - ((yy - y) / (0.92 * r)) ** 2))
        n = max(3, int(round(2 * half / 0.075)))
        e = np.linspace(x - half, x + half, n + 1)
        d = 0.085
        for i in range(n):
            if torn and (i * 7 + j * 5) % 4 == 0:
                continue
            c.path([(e[i], yy), (e[i], yy - d)], color="ink", width=0.6 * k)
            c.path([(e[i + 1], yy), (e[i + 1], yy - d)], color="ink", width=0.6 * k)
        c.path([(x - half, yy), (x + half, yy)], color="ink", width=1.3 * k)
        if j < combs - 1:
            step = r * 1.10 / (combs - 1)
            c.path([(x, yy), (x, yy - step)], color="ink", width=0.9 * k)
    if torn:
        for px, py, a, b, turn in ((0.66, 0.52, 0.30, 0.17, 40), (-0.86, -0.22, 0.24, 0.15, 80), (0.52, -0.82, 0.25, 0.14, -40)):
            hole = sh.blob(a * r, b * r, rough=0.16, rs=sh.rng("f12-07", "torn", str(px)), n=26)
            c.polygon(sh.place(hole, (x + px * r, y + py * r), turn), fill="white", color=None)
