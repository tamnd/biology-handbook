"""Helpers shared by the figures of L5, Chapter 11, "Water life". One unit of a drawing is one inch on the page.

Each animal is drawn in its own box, about one unit long, and `put` moves, turns and scales it. Larvae and the water slater are seen from
above with the head at the top. The snail, the tadpole, the water flea and the bugs with oars are seen from the side.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
MID = tint("ink", 0.62)
LIGHT = tint("ink", 0.80)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)
WATER = tint("water", 0.86)
DEEP = tint("water", 0.72)
AIR = tint("water", 0.45)
LEAF = tint("plastid", 0.55)
STEM = tint("plastid", 0.25)
MUD = tint("ink", 0.70)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def mirror(half, n=8):
    """A closed outline from its right half, given from the top to the bottom, both on the line x = 0."""
    p = sh.spline(half, n)
    return np.vstack([p, (p * [-1, 1])[::-1][1:-1]])


def leaf(a, b, wide, n=24):
    """A leaf from a to b, pointed at both ends."""
    a, b = np.array(a, float), np.array(b, float)
    t = np.linspace(0, 1, n)
    h = 0.5 * wide * np.sin(np.pi * t) ** 0.8
    d = (b - a) / np.hypot(*(b - a))
    m = a + (b - a) * t[:, None]
    nrm = np.array([-d[1], d[0]])
    return np.vstack([m + nrm * h[:, None], (m - nrm * h[:, None])[::-1]])


def sixlegs(c, q, y, k, size=1.0, wide=1.15):
    """Three pairs of jointed legs on a thorax whose middle is at the height y."""
    for m in (1, -1):
        for a, b, d in (((0.05, 0.09), (0.20, 0.20), (0.27, 0.36)), ((0.06, 0.02), (0.26, 0.05), (0.38, -0.05)), ((0.06, -0.05), (0.23, -0.12), (0.33, -0.33))):
            line(c, *q(np.array([a, b, d]) * [m * size, size] + [0, y]), width=wide * k)


# ------------------------------------------------------------------------------------------------ larvae from above
def mayfly(c, q, k=1.0, gill=PALE):
    """A mayfly larva: slim, seven pairs of leaf-shaped gills, three tail threads."""
    sixlegs(c, q, 0.27, k, 0.62, 1.0)
    for x in (-0.17, 0.0, 0.17):
        line(c, *q([(0.0, -0.18), (x * 0.55, -0.36), (x, -0.55)]), width=0.8 * k)
    for m in (1, -1):
        for i in range(7):
            y = 0.13 - 0.046 * i
            c.polygon(q(leaf((m * 0.035, y), (m * (0.155 - 0.007 * i), y - 0.055), 0.062)), fill=gill, color="ink", width=0.6 * k)
        line(c, *q([(m * 0.03, 0.47), (m * 0.07, 0.58), (m * 0.13, 0.66)]), width=0.7 * k)
    c.polygon(q(mirror([(0, 0.17), (0.058, 0.15), (0.05, 0.0), (0.028, -0.17), (0, -0.20)])), fill=GREY, color="ink", width=0.8 * k)
    for i in range(6):
        y = 0.105 - 0.046 * i
        c.path(q([(-0.052 + 0.003 * i, y), (0.052 - 0.003 * i, y)]), color="ink", width=0.5 * k)
    c.polygon(q(mirror([(0, 0.38), (0.075, 0.36), (0.092, 0.25), (0.066, 0.15), (0, 0.13)])), fill=MID, color="ink", width=0.8 * k)
    c.polygon(q(mirror([(0, 0.50), (0.06, 0.485), (0.085, 0.43), (0.06, 0.375), (0, 0.365)])), fill=GREY, color="ink", width=0.8 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.066, 0.435, 0.022, 0.03, n=16)), fill="ink", color=None)


def damselfly(c, q, k=1.0):
    """A damselfly larva: slender, eyes at the sides, three leaf-shaped plates at the tail."""
    sixlegs(c, q, 0.24, k, 0.85, 1.0)
    for x in (-0.17, 0.17, 0.0):
        c.polygon(q(leaf((0.0, -0.20), (x, -0.52), 0.10)), fill=PALE, color="ink", width=0.7 * k)
        c.path(q([(x * 0.1, -0.23), (x * 0.9, -0.48)]), color="ink", width=0.4 * k)
    c.polygon(q(mirror([(0, 0.17), (0.040, 0.15), (0.034, -0.05), (0.026, -0.20), (0, -0.215)])), fill=GREY, color="ink", width=0.8 * k)
    for i in range(8):
        c.path(q([(-0.034, 0.10 - 0.037 * i), (0.034, 0.10 - 0.037 * i)]), color="ink", width=0.45 * k)
    c.polygon(q(mirror([(0, 0.35), (0.06, 0.33), (0.075, 0.24), (0.05, 0.13), (0, 0.11)])), fill=MID, color="ink", width=0.8 * k)
    c.polygon(q(mirror([(0, 0.455), (0.07, 0.45), (0.115, 0.40), (0.06, 0.345), (0, 0.335)])), fill=GREY, color="ink", width=0.8 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.105, 0.40, 0.035, 0.04, n=16)), fill="ink", color=None)


def dragonfly(c, q, k=1.0, fill=MID):
    """A dragonfly larva: stout, large eyes, wing pads, short points at the end."""
    sixlegs(c, q, 0.17, k, 1.05, 1.4)
    c.polygon(q(mirror([(0, 0.13), (0.10, 0.10), (0.165, -0.06), (0.155, -0.24), (0.075, -0.40), (0.035, -0.49), (0, -0.44)])), fill=fill, color="ink", width=0.9 * k)
    for i in range(7):
        y = 0.0 - 0.06 * i
        h = float(np.interp(y, [-0.42, -0.24, -0.06, 0.05], [0.06, 0.15, 0.16, 0.13]))
        line(c, *q([(-h, y), (0, y - 0.018), (h, y)]), width=0.5 * k)
    for m in (1, -1):
        c.polygon(q(leaf((m * 0.05, 0.16), (m * 0.085, -0.13), 0.085)), fill=LIGHT, color="ink", width=0.6 * k)
    c.polygon(q(mirror([(0, 0.29), (0.09, 0.28), (0.12, 0.20), (0.09, 0.10), (0, 0.07)])), fill=GREY, color="ink", width=0.9 * k)
    c.polygon(q(mirror([(0, 0.46), (0.09, 0.45), (0.15, 0.37), (0.10, 0.28), (0, 0.265)])), fill=fill, color="ink", width=0.9 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.118, 0.385, 0.047, 0.058, n=20)), fill="ink", color=None)
        line(c, *q([(m * 0.04, 0.455), (m * 0.06, 0.50), (m * 0.09, 0.53)]), width=0.8 * k)


def slater(c, q, k=1.0):
    """A water slater: flat, seven pairs of legs, two long feelers, two forks at the tail."""
    for m in (1, -1):
        for i in range(7):
            y = 0.21 - 0.075 * i
            up = 0.10 - 0.035 * i
            line(c, *q([(m * 0.10, y), (m * 0.21, y + up * 0.9), (m * 0.29, y + up * 0.5 - 0.02 * i)]), width=0.9 * k)
        line(c, *q([(m * 0.04, 0.33), (m * 0.14, 0.48), (m * 0.32, 0.60)]), width=0.8 * k)
        line(c, *q([(m * 0.03, 0.33), (m * 0.06, 0.42), (m * 0.10, 0.45)]), width=0.8 * k)
        line(c, *q([(m * 0.03, -0.42), (m * 0.06, -0.50), (m * 0.12, -0.56)]), width=1.0 * k)
    c.polygon(q(mirror([(0, 0.27), (0.10, 0.26), (0.135, 0.10), (0.145, -0.10), (0.125, -0.32), (0.07, -0.43), (0, -0.445)])), fill=MID, color="ink", width=0.8 * k)
    for i in range(7):
        y = 0.20 - 0.075 * i
        line(c, *q([(-0.125, y - 0.015), (0, y), (0.125, y - 0.015)]), width=0.55 * k)
    c.polygon(q(mirror([(0, 0.355), (0.07, 0.345), (0.09, 0.29), (0.07, 0.25), (0, 0.245)])), fill=GREY, color="ink", width=0.8 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.055, 0.31, 0.013, n=12)), fill="ink", color=None)


def worm(c, q, k=1.0):
    t = np.linspace(0, 1, 60)
    mid = np.stack([-0.48 + 0.96 * t, 0.13 * np.sin(2.3 * np.pi * t)], axis=1)
    wide = 0.085 * np.sin(np.pi * np.clip(0.10 + 0.82 * t, 0, 1)) ** 0.5
    c.polygon(q(sh.tube(mid, wide)), fill=SHADE, color="ink", width=0.8 * k)
    n = sh.normals(mid)
    for i in range(5, 56, 4):
        c.path(q([mid[i] - n[i] * wide[i] * 0.45, mid[i] + n[i] * wide[i] * 0.45]), color="ink", width=0.4 * k)


def mosquito(c, q, k=1.0):
    """A mosquito larva that hangs from the surface at (0, 0.5), head down."""
    mid = sh.spline([(0.035, 0.30), (0.03, 0.12), (0.0, -0.08), (-0.05, -0.24)], 10)
    for i in range(3, len(mid) - 2, 4):
        for m in (1, -1):
            c.path(q([mid[i] + [m * 0.03, 0], mid[i] + [m * 0.115, 0.03]]), color="ink", width=0.45 * k)
    c.polygon(q(sh.tube(sh.spline([(0.035, 0.29), (0.02, 0.40), (0.0, 0.50)], 6), 0.045)), fill=DARK, color="ink", width=0.6 * k)
    c.polygon(q(leaf((0.05, 0.30), (0.17, 0.385), 0.05)), fill=PALE, color="ink", width=0.6 * k)
    c.polygon(q(sh.tube(mid, np.linspace(0.075, 0.095, len(mid)))), fill=GREY, color="ink", width=0.8 * k)
    for i in range(4, len(mid) - 2, 4):
        c.path(q([mid[i] - [0.042, 0], mid[i] + [0.042, 0]]), color="ink", width=0.5 * k)
    c.polygon(q(oval(-0.065, -0.29, 0.085, 0.075)), fill=GREY, color="ink", width=0.8 * k)
    c.polygon(q(oval(-0.085, -0.415, 0.062, 0.058)), fill=MID, color="ink", width=0.8 * k)
    for m in (1, -1):
        c.polygon(q(oval(-0.085 + m * 0.042, -0.405, 0.012, 0.016, n=12)), fill="ink", color=None)
        for e in (0, 1):
            line(c, *q([(-0.085 + m * 0.025, -0.465), (-0.085 + m * (0.05 + 0.03 * e), -0.51 + 0.012 * e)]), width=0.7 * k)
        for e in (0.0, 0.05):
            c.path(q([(-0.065 + m * 0.075, -0.30 + e), (-0.065 + m * 0.15, -0.29 + 1.5 * e)]), color="ink", width=0.5 * k)


# ------------------------------------------------------------------------------------------------ from the side
def flea(c, q, k=1.0, inner=True):
    """A water flea: a clear shell with a point, one dark eye, two branched arms."""
    c.polygon(q(closed((-0.05, 0.36), (0.13, 0.30), (0.25, 0.08), (0.22, -0.18), (0.08, -0.34), (0.02, -0.52), (-0.02, -0.34), (-0.16, -0.20), (-0.20, 0.02), (-0.15, 0.15), (-0.24, 0.24), (-0.18, 0.34), n=8)),
              fill="white", color="ink", width=1.0 * k)
    if inner:
        line(c, *q([(-0.16, 0.25), (-0.03, 0.24), (0.10, 0.14), (0.15, -0.06), (0.08, -0.22), (-0.03, -0.27)]), color=STEM, width=3.0 * k)
        for x, y in ((-0.09, -0.02), (-0.06, -0.09), (-0.03, -0.16)):
            line(c, *q([(x + 0.10, y + 0.04), (x, y), (x - 0.045, y - 0.05)]), width=0.7 * k)
        for x, y in ((0.19, 0.05), (0.195, -0.05)):
            c.polygon(q(oval(x - 0.005, y, 0.026, n=14)), fill=SHADE, color="ink", width=0.5 * k)
    c.polygon(q(oval(-0.145, 0.275, 0.042, n=20)), fill="ink", color=None)
    for top in ((0.02, 0.62), (-0.30, 0.60)):
        a = np.array([-0.035, 0.235])
        b = a + (np.array(top) - a) * 0.52
        line(c, *q([a, b]), width=2.0 * k)
        for turn in (0.10, -0.10):
            d = np.array(top) + [turn, -0.02]
            line(c, *q([b, (b + d) / 2 + [turn * 0.2, 0], d]), width=1.1 * k)
            for f in (-0.05, 0.0, 0.05):
                c.path(q([d, d + [f + turn * 0.5, 0.075]]), color="ink", width=0.5 * k)


def oarbug(c, q, back=True, air=False, k=1.0):
    """A bug with oars, head to the right: the backswimmer with its belly up, or the water boatman with its belly down."""
    f = np.array([1, 1 if back else -1])
    p = lambda pts: q(np.array(pts, float) * f)
    line(c, *p([(-0.02, 0.05), (0.13, 0.26), (0.02, 0.40), (-0.14, 0.50)]), width=2.0 * k)
    for t in np.linspace(0.1, 1.0, 9):
        a = np.array([0.10, 0.31]) * (1 - t) + np.array([-0.14, 0.50]) * t
        c.path(p([a, a + [-0.085, -0.045]]), color="ink", width=0.5 * k)
    for x in (0.20, 0.10):
        line(c, *p([(x, 0.06), (x + 0.07, 0.17), (x + 0.02, 0.26)]), width=1.1 * k)
    if back:
        body = [(0.46, 0.02), (0.36, -0.11), (0.08, -0.185), (-0.25, -0.13), (-0.48, -0.01), (-0.25, 0.055), (0.10, 0.075), (0.36, 0.085)]
    else:
        body = [(0.44, 0.02), (0.36, -0.10), (0.08, -0.145), (-0.25, -0.115), (-0.48, -0.02), (-0.25, 0.045), (0.10, 0.065), (0.36, 0.085)]
    c.polygon(p(closed(*body)), fill=LIGHT if back else MID, color="ink", width=0.9 * k)
    if back:
        line(c, *p([(0.30, -0.02), (0.0, -0.065), (-0.42, -0.012)]), width=0.7 * k)
    else:
        for x in np.linspace(-0.30, 0.18, 7):
            line(c, *p([(x, -0.10), (x + 0.03, -0.055), (x + 0.01, -0.01)]), width=0.55 * k)
    if air:
        c.polygon(p(closed((0.26, 0.085), (0.05, 0.085), (-0.25, 0.062), (-0.49, 0.0), (-0.52, 0.05), (-0.26, 0.135), (0.05, 0.155), (0.25, 0.13))), fill=AIR, color="water", width=0.8 * k)
    c.path(p([(0.31, 0.075), (0.29, -0.02), (0.31, -0.125)]), color="ink", width=0.8 * k)
    c.polygon(p(oval(0.385, 0.0, 0.05, 0.065, n=20)), fill="ink", color=None)


def snail(c, q, k=1.0):
    """A pond snail that creeps to the right: a coiled shell with a point."""
    c.polygon(q(closed((-0.36, -0.30), (0.0, -0.33), (0.34, -0.30), (0.47, -0.20), (0.42, -0.09), (0.22, -0.06), (-0.12, -0.12), n=8)), fill=GREY, color="ink", width=0.9 * k)
    for a, b in (((0.40, -0.10), (0.50, 0.07)), ((0.33, -0.08), (0.36, 0.11))):
        line(c, *q([a, b]), width=1.8 * k)
    c.polygon(q(closed((0.29, 0.06), (0.24, -0.16), (0.02, -0.235), (-0.20, -0.17), (-0.34, -0.02), (-0.50, 0.23), (-0.28, 0.23), (-0.05, 0.27), (0.18, 0.22), n=8)), fill=LIGHT, color="ink", width=1.0 * k)
    for a, m, b in (((-0.05, 0.27), (-0.10, 0.03), (-0.22, -0.155)), ((-0.25, 0.235), (-0.27, 0.11), (-0.355, -0.0)), ((-0.375, 0.235), (-0.385, 0.17), (-0.425, 0.11))):
        line(c, *q([a, m, b]), width=0.9 * k)
    line(c, *q([(0.26, 0.10), (0.13, 0.03), (0.11, -0.10), (0.20, -0.17)]), width=0.7 * k)


def tadpole(c, q, k=1.0):
    """A tadpole, head to the right."""
    c.polygon(q(closed((0.02, 0.10), (-0.20, 0.15), (-0.40, 0.10), (-0.56, 0.0), (-0.40, -0.09), (-0.20, -0.13), (0.02, -0.09), n=8)), fill=LIGHT, color="ink", width=0.7 * k)
    line(c, *q([(0.05, 0.0), (-0.25, 0.01), (-0.52, 0.0)]), color=GREY, width=2.4 * k)
    c.polygon(q(closed((0.44, 0.0), (0.36, 0.13), (0.16, 0.17), (-0.03, 0.09), (-0.05, -0.08), (0.12, -0.17), (0.34, -0.13), n=8)), fill=DARK, color="ink", width=0.9 * k)
    c.polygon(q(oval(0.31, 0.045, 0.034, n=16)), fill="white", color="ink", width=0.5 * k)
    c.polygon(q(oval(0.315, 0.045, 0.016, n=12)), fill="ink", color=None)


def skater(c, q, k=1.0):
    """A pond skater on the surface, which is the line y = 0, head to the right."""
    for dx, dy in ((0.04, 0.03), (0.0, 0.0)):
        line(c, *q([(0.03 + dx, 0.16), (0.20 + dx, 0.33 + dy), (0.46 + dx, 0.03 + dy), (0.56 + dx, 0.005 + dy)]), width=1.3 * k)
        line(c, *q([(-0.06 - dx, 0.16), (-0.24 - dx, 0.33 + dy), (-0.50 - dx, 0.03 + dy), (-0.60 - dx, 0.005 + dy)]), width=1.3 * k)
    line(c, *q([(0.20, 0.15), (0.29, 0.13), (0.33, 0.02)]), width=1.2 * k)
    line(c, *q([(0.33, 0.20), (0.40, 0.27), (0.47, 0.25)]), width=0.8 * k)
    c.polygon(q(sh.tube(sh.spline([(-0.34, 0.15), (0.0, 0.17), (0.34, 0.185)], 10), 0.075)), fill=DARK, color="ink", width=0.8 * k)
    c.polygon(q(oval(0.345, 0.20, 0.032, n=14)), fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ plants and things
def plant(c, x, y0, y1, lean=0.0, n=8, size=0.20, k=1.0):
    """A water plant: a stem with pairs of narrow leaves."""
    t = np.linspace(0, 1, 30)
    mid = np.stack([x + lean * t**1.6 + 0.03 * np.sin(6 * t), y0 + (y1 - y0) * t], axis=1)
    for i in range(n):
        j = int(3 + (len(mid) - 4) * i / max(n - 1, 1))
        s = size * (1.05 - 0.45 * i / n)
        for m in (1, -1):
            c.polygon(leaf(mid[j], mid[j] + [m * s, s * 0.55], 0.34 * s), fill=LEAF, color=STEM, width=0.5 * k)
    c.path(mid, color=STEM, width=2.0 * k)


def duckweed(c, x, y, s=1.0, n=3):
    for i in range(n):
        a = x + 0.105 * s * i
        c.path([(a, y), (a + 0.012 * s, y - 0.09 * s), (a - 0.006 * s, y - 0.18 * s)], color=STEM, width=0.7)
        c.polygon(oval(a, y + 0.008, 0.05 * s, 0.021 * s, n=20), fill=LEAF, color=STEM, width=0.7)


def tray(c, x, y, wide, deep=0.16, water=True, angle=0.0):
    """A white tray from the side and a little from above, its middle at (x, y)."""
    q = put(x, y, wide, angle)
    r = deep / wide
    top = np.array([(-0.5, 0.10), (0.5, 0.10), (0.42, 0.30), (-0.42, 0.30)])
    c.polygon(q(np.vstack([(-0.5, 0.10), (0.5, 0.10), (0.45, 0.10 - r), (-0.45, 0.10 - r)])), fill="white", color="ink", width=1.1)
    c.polygon(q(top), fill="white", color="ink", width=1.1)
    c.polygon(q(top * [0.90, 0.80] + [0, 0.04]), fill=WATER if water else "white", color="muted", width=0.6)


def net(c, x, y, s=1.0, angle=0.0, flip=False):
    """A pond net: a handle, a ring seen from the side, a bag."""
    q = put(x, y, s, angle, flip)
    c.path(q([(0.0, 0.0), (0.85, 0.62)]), color="ink", width=2.6)
    bag = closed((-0.21, 0.16), (-0.33, 0.02), (-0.34, -0.17), (-0.19, -0.25), (-0.02, -0.18), (0.10, -0.12), n=8)
    c.polygon(q(bag), fill="white", color="ink", width=0.8)
    for t in (0.2, 0.4, 0.6, 0.8):
        a = np.array([-0.21, 0.16]) * (1 - t) + np.array([0.10, -0.12]) * t
        b = np.array([-0.38, 0.0]) * (1 - t) + np.array([-0.08, -0.23]) * t
        c.path(q([a, (a + b) / 2 + [-0.02, -0.03], b * 0.97]), color="muted", width=0.6)
    for t in (0.35, 0.68):
        a = np.array([-0.21, 0.16]) * (1 - t) + np.array([-0.35, -0.16]) * t
        b = np.array([0.10, -0.12]) * (1 - t) + np.array([-0.16, -0.25]) * t
        c.path(q([a, b]), color="muted", width=0.6)
    t = np.linspace(0, 2 * np.pi, 40)
    ring = np.stack([0.21 * np.cos(t), 0.055 * np.sin(t)], axis=1)
    c.polygon(q(sh.place(ring, (-0.055, 0.02), -42)), fill=FAINT, color="ink", width=1.6)
