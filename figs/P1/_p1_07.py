"""Helpers shared by the figures of P1, Chapter 7, "Leaves catch light and trade gases". One unit of a drawing is one inch on the page.

Colours of the volume: water-carrying cells in series1 with thick walls, sugar-carrying cells in series2 with thin walls, green tissue in
the green of the leaf (plastid)."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
WALL = tint("wall", 0.25)
SKIN = tint("wall", 0.86)
GREEN = tint("plastid", 0.30)
LEAF = tint("plastid", 0.62)
SOFT = tint("plastid", 0.84)
XYLEM = tint("series1", 0.5)
PHLOEM = tint("series2", 0.5)
SOIL = tint("membrane", 0.62)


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
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def turned(pts, at, angle, s=1.0):
    """The points turned by the angle in radians, scaled and moved to `at`."""
    return sh.place(pts, at, math.degrees(angle), s)


def oval(x, y, a, b=0.0, n=60, angle=0.0):
    return turned(sh.blob(a, b or a, rough=0, n=n), (x, y), angle, 1.0)


def curve(pts, n=120):
    """A smooth line through the points with n points at equal steps."""
    p = sh.spline(pts, 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


# ------------------------------------------------------------------------------------------------ cells
def plastids(c, pts, n, size=0.036, inset=0.80, skip=None, color=GREEN):
    """n chloroplasts along the inside of the wall of a cell with the outline pts."""
    p = np.asarray(pts, dtype=float)
    m = p.mean(axis=0)
    q = np.vstack([p, p[:1]])
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    for k in range(n):
        s = (k + 0.5) / n * d[-1]
        x, y = np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])
        x2, y2 = np.interp((s + 0.01) % d[-1], d, q[:, 0]), np.interp((s + 0.01) % d[-1], d, q[:, 1])
        v = np.array([x, y]) - m
        r = np.hypot(*v)
        o = m + v * max(0.0, 1 - (1 - inset) * 0.17 / max(r, 0.02)) if inset < 1 else m + v
        if skip and skip(*o):
            continue
        c.polygon(oval(o[0], o[1], size, size * 0.52, n=14, angle=math.atan2(y2 - y, x2 - x)), fill=color, color=None)


def tall_cell(c, x0, x1, y0, y1, n=12):
    """A palisade cell: a tall box with round corners and chloroplasts along its walls."""
    xs, ys = (x0 + x1) / 2, (y0 + y1) / 2
    p = turned(sh.blob((x1 - x0) / 2, (y1 - y0) / 2, 0, n=48, power=5.0), (xs, ys), 0, 1.0)
    c.polygon(p, fill=SOFT, color=WALL, width=0.8)
    a = (x1 - x0) / 2 - 0.032
    for k in range(n // 2):
        y = y0 + 0.07 + (y1 - y0 - 0.14) * k / (n // 2 - 1)
        for m in (-1, 1):
            c.polygon(oval(xs + m * a, y, 0.040, 0.021, n=14, angle=math.pi / 2), fill=GREEN, color=None)


def round_cell(c, x, y, a, b, n=7, seed=0, rough=0.06, angle=0.0, size=0.036):
    p = turned(sh.blob(a, b, rough, sh.rng(seed), n=40), (x, y), angle, 1.0) if rough else oval(x, y, a, b, angle=angle)
    c.polygon(p, fill=SOFT, color=WALL, width=0.8)
    plastids(c, p, n, size=size, inset=0.70)


def lobed(x, y, a, b, lobes=6, depth=0.13, turn=0.0, n=54):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    r = 1 + depth * np.cos(lobes * t + turn)
    return np.stack([x + a * r * np.cos(t), y + b * r * np.sin(t)], axis=1)


def vein(c, x, y, s, sheath=10, big=False, fill="white"):
    """A cut vein: a ring of large clear cells, water vessels above and sugar cells below."""
    r = 0.30 * s
    for k in range(sheath):
        a = 2 * math.pi * k / sheath + 0.3
        c.polygon(oval(x + r * math.cos(a), y + r * math.sin(a), 0.30 * r * 10 / sheath + 0.012, 0.27 * r, angle=a + math.pi / 2), fill=fill, color=WALL, width=0.8)
    c.circle((x, y), r * 0.80, fill=FAINT, color=None)
    top = [(-0.38, 0.14, 0.26), (0.38, 0.14, 0.26), (0.0, 0.46, 0.18)] if big else [(-0.24, 0.24, 0.21), (0.24, 0.24, 0.21), (0.0, 0.56, 0.15)]
    for dx, dy, q in top:
        c.circle((x + dx * r, y + dy * r), q * r, fill=XYLEM, color="ink", width=1.4)
    for dx, dy, q in [(-0.32, -0.36, 0.15), (0.0, -0.32, 0.16), (0.32, -0.36, 0.15), (-0.17, -0.60, 0.13), (0.17, -0.60, 0.13)]:
        c.circle((x + dx * r, y + dy * r), q * r, fill=PHLOEM, color="ink", width=0.4)


def gate_cut(c, x, y, s=1.0, up=False):
    """A stoma cut across: two small guard cells with a slit between them. (x, y) is the middle of the slit."""
    for m in (-1, 1):
        p = oval(x + m * 0.080 * s, y, 0.058 * s, 0.070 * s)
        c.polygon(p, fill=LEAF, color="ink", width=1.0)
        f = 1 if up else -1
        c.path([(x + m * 0.034 * s, y + f * 0.045 * s), (x + m * 0.016 * s, y + f * 0.090 * s)], color="ink", width=1.1)


# ------------------------------------------------------------------------------------------------ the gate from outside
def guard(open_=1.0, side=1, n=30):
    """One guard cell of a bean from outside, a pair is 1 long: open_ = 0 is shut and 1 is open."""
    t = -np.cos(np.linspace(0, math.pi, n))
    y = 0.5 * t
    gap = 0.135 * open_ * np.clip(1 - (t / 0.66) ** 2, 0, None) ** 0.7
    outer = (0.215 + 0.075 * open_) * np.clip(1 - t ** 2, 0, None) ** 0.5
    return np.vstack([np.stack([side * gap, y], 1), np.stack([side * outer, y], 1)[::-1][1:-1]])


def gate_face(c, x, y, s, open_=1.0, angle=0.0, fill=LEAF, color="ink", width=1.0, spots=True, hole="ink"):
    f = lambda p: turned(np.asarray(p, dtype=float), (x, y), angle, s)
    if open_ > 0:
        a, b = guard(open_, 1), guard(open_, -1)
        k = 30
        c.polygon(f(np.vstack([a[:k], b[:k][::-1]])), fill=hole, color=None)
    for m in (1, -1):
        g = guard(open_, m)
        c.polygon(f(g), fill=fill, color=color, width=width)
        if spots:
            for u in (-0.29, -0.10, 0.10, 0.29):
                xm = m * (0.135 * open_ * max(0, 1 - (2 * u / 0.66) ** 2) ** 0.7 + (0.215 + 0.075 * open_) * (1 - (2 * u) ** 2) ** 0.5) / 2
                c.polygon(f(sh.blob(0.042, 0.030, 0, n=12) + np.array([xm, u])), fill=GREEN, color=None)
    if open_ == 0:
        c.path(f([(0, -0.33), (0, 0.33)]), color=color, width=width * 1.3)


def grass_gate(c, x, y, s, open_=1.0, angle=0.0, helpers=True):
    """A stoma of a grass from outside, 1 long: two guard cells like dumb-bells and a helper cell on each side."""
    f = lambda p: turned(np.asarray(p, dtype=float), (x, y), angle, s)
    g = 0.045 * open_
    if open_ > 0:
        c.polygon(f([(-g, -0.24), (g, -0.24), (g, 0.24), (-g, 0.24)]), fill="ink", color=None)
    for m in (1, -1):
        if helpers:
            c.polygon(f([(m * 0.10, -0.40), (m * 0.21, -0.27), (m * 0.30, 0.0), (m * 0.21, 0.27), (m * 0.10, 0.40)]), fill=SKIN, color=WALL, width=0.7)
        p = [(m * 0.004, -0.30), (m * g, -0.24), (m * g, 0.24), (m * 0.004, 0.30), (m * 0.004, 0.46), (m * 0.07, 0.50), (m * 0.13, 0.42), (m * 0.115, 0.31), (m * (g + 0.055), 0.22),
             (m * (g + 0.055), -0.22), (m * 0.115, -0.31), (m * 0.13, -0.42), (m * 0.07, -0.50), (m * 0.004, -0.46)]
        c.polygon(f(p), fill=LEAF, color="ink", width=0.8)


# ------------------------------------------------------------------------------------------------ plants
def leaflet(c, x, y, s, angle=0.0, fill=LEAF, color="ink", width=0.8, wide=0.36, veins=True, skew=0.0):
    """A leaflet of a bean: broad at the base and pointed at the tip. (x, y) is its base, s its length."""
    half = [(0.0, 0.0), (0.10, 0.62), (0.28, 1.0), (0.52, 0.86), (0.76, 0.46), (0.92, 0.12), (1.0, 0.0)]
    up = sh.spline([(u, v * wide * (1 + skew)) for u, v in half], 8)
    dn = sh.spline([(u, -v * wide * (1 - skew)) for u, v in half], 8)
    f = lambda p: turned(np.asarray(p, dtype=float), (x, y), angle, s)
    c.polygon(f(np.vstack([up, dn[::-1][1:-1]])), fill=fill, color=color, width=width)
    if veins:
        c.path(f([(0, 0), (0.93, 0)]), color=color, width=width * 0.8)
        for u in (0.16, 0.36, 0.56):
            for m in (1, -1):
                c.path(f([(u, 0), (u + 0.17, m * wide * 0.66 * (1 + m * skew) * (1.05 - u * 0.62))]), color=color, width=width * 0.5)


def bean_leaf(c, x, y, s, angle=math.pi / 2, stalk=0.5, fill=LEAF, **kw):
    """A leaf of a bean with its three leaflets. (x, y) is where the leaflets meet; the stalk goes back from there."""
    d = np.array([math.cos(angle), math.sin(angle)])
    p = np.array([x, y])
    if stalk:
        c.path([p - d * stalk * s, p], color=GREEN, width=1.8)
    c.path([p, p + d * 0.24 * s], color=GREEN, width=1.6)
    leaflet(c, *p, 0.78 * s, angle + 1.32, fill=fill, skew=-0.18, **kw)
    leaflet(c, *p, 0.78 * s, angle - 1.32, fill=fill, skew=0.18, **kw)
    leaflet(c, *(p + d * 0.24 * s), 0.88 * s, angle, fill=fill, **kw)


def blade(c, pts, wide, fill=LEAF, color="ink", width=0.7, rib=True):
    """A narrow leaf of a grass along the line pts, widest at the middle and pointed at the end."""
    p = curve(pts, 60)
    t = np.linspace(0, 1, 60)
    v = wide * np.clip(np.minimum((t + 0.10) / 0.35, 1), 0, 1) * np.clip((1.02 - t) / 0.45, 0, 1) ** 0.75
    c.polygon(sh.tube(p, np.maximum(v, 0.004)), fill=fill, color=color, width=width)
    if rib:
        c.path(p[:50], color=color, width=width * 0.6)
