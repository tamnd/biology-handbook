"""Helpers shared by the figures of P1, Chapter 1, "A plant is made from air". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
SOIL = tint("membrane", 0.72)
LEAF = tint("plastid", 0.50)
YOUNG = tint("plastid", 0.70)
STEM = tint("plastid", 0.35)
YELLOW = tint("wall", 0.70)
SEED = tint("membrane", 0.55)
ROOT = tint("membrane", 0.35)
WATER = tint("water", 0.84)
SUN = tint("rna", 0.45)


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


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def box(c, x0, y0, x1, y1, fill="white", color="ink", width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


# ------------------------------------------------------------------------------------------------ arrows of the chapter
def gas(c, p, q, color="ink", width=1.3):
    """A gas moves: a dashed arrow."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.hypot(*(q - p))
    c.segment(p, q - 0.10 * d, color=color, width=width, dash="dashed")
    c.arrow(q - 0.13 * d, q, color=color, width=width)


def wet(c, p, q, width=1.1):
    """Water moves: a thin arrow."""
    c.arrow(p, q, color="water", width=width)


def sweet(c, p, q, width=2.6):
    """Sugar moves: a thick arrow."""
    c.arrow(p, q, color="wall", width=width)


def sun(c, x, y, r, rays=12, lo=0, hi=360):
    for a in np.radians(np.linspace(lo, hi, rays, endpoint=hi - lo < 360)):
        c.segment((x + 1.25 * r * math.cos(a), y + 1.25 * r * math.sin(a)), (x + 1.7 * r * math.cos(a), y + 1.7 * r * math.sin(a)), color=SUN, width=1.3)
    c.circle((x, y), r, fill=tint("rna", 0.70), color=SUN, width=1.0)


# ------------------------------------------------------------------------------------------------ leaves
HEART = [(0.0, 0.0), (-0.09, 0.10), (-0.10, 0.25), (0.02, 0.38), (0.22, 0.42), (0.48, 0.32), (0.75, 0.13), (1.0, 0.0)]
OVATE = [(0.0, 0.0), (0.04, 0.16), (0.18, 0.29), (0.38, 0.30), (0.62, 0.18), (0.82, 0.06), (1.0, 0.0)]
LONGISH = [(0.0, 0.0), (0.10, 0.10), (0.32, 0.20), (0.58, 0.19), (0.84, 0.09), (1.0, 0.0)]


def blade(c, half, x, y, s, angle, fill=LEAF, edge="plastid", width=0.8, veins=True, squash=1.0):
    """A leaf with its base at (x, y), its tip in the direction `angle`, and the length s."""
    p = sh.spline(half, 8)
    p = np.vstack([p, (p * [1, -1])[::-1][1:-1]]) * [1, squash]
    q = lambda v: sh.place(np.asarray(v, float), (x, y), angle, s)
    c.polygon(q(p), fill=fill, color=edge, width=width)
    if veins:
        c.path(q([(0.0, 0.0), (0.86, 0.0)]), color=edge, width=0.6)
        if s > 0.24:
            for u in (0.14, 0.34, 0.54):
                for m in (1, -1):
                    c.path(q([(u, 0), (u + 0.15, m * 0.16 * squash * (1.1 - 0.5 * u))]), color=edge, width=0.4)


def three(c, x, y, s, angle, stalk=0.45, fill=LEAF, stem=STEM):
    """A leaf of three leaflets on its stalk. The stalk starts at (x, y); s is the length of a leaflet."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    p = np.array([x, y]) + d * stalk
    line(c, (x, y), p, p + d * 0.30 * s, color=stem, width=1.3)
    for m in (1, -1):
        blade(c, OVATE, *p, s * 0.92, angle + m * 82, fill=fill)
    blade(c, OVATE, *(p + d * 0.30 * s), s, angle, fill=fill)


def oak_leaf(c, x, y, s, angle, fill=LEAF):
    """A lobed leaf that is narrow at its base."""
    u = np.linspace(0, 1, 120)
    v = 0.27 * np.sin(np.pi * u**1.35) ** 0.75 * (0.74 + 0.26 * np.cos(2 * np.pi * (4.0 * u - 0.45)))
    v[-1] = 0
    p = np.vstack([np.stack([u, v], 1), np.stack([u, -v], 1)[::-1][1:-1]])
    q = lambda k: sh.place(np.asarray(k, float), (x, y), angle, s)
    c.polygon(q(p), fill=fill, color="plastid", width=0.7)
    c.path(q([(0, 0), (0.9, 0)]), color="plastid", width=0.5)


# ------------------------------------------------------------------------------------------------ roots
def taper(c, pts, wide, fill=ROOT, tip=0.25):
    p = sh.spline(pts, 12)
    c.polygon(sh.tube(p, wide * np.linspace(1, tip, len(p))), fill=fill, color=None)


def root(c, x, y, length, side=0, wide=0.05, seed="r", spread=0.5, fill=ROOT):
    """A main root that goes down from (x, y), with `side` side roots on both sides in turn."""
    rs = sh.rng("p1-01", seed)
    main = [(x, y), (x + 0.02, y - 0.35 * length), (x - 0.015, y - 0.7 * length), (x + 0.02, y - length)]
    for k in range(side):
        t = 0.10 + 0.68 * k / max(side - 1, 1)
        m = 1 if k % 2 else -1
        r = spread * length * (1.0 - 0.55 * t) * rs.uniform(0.8, 1.1)
        a, b = x + 0.01, y - t * length
        taper(c, [(a, b), (a + m * 0.45 * r, b - 0.16 * r), (a + m * r, b - 0.55 * r)], wide * 0.5, fill=fill, tip=0.4)
    taper(c, main, wide, fill=fill)


# ------------------------------------------------------------------------------------------------ the bean
def bean_seed(c, x, y, s, angle=0.0, fill=SEED):
    """A dry bean, s long, with its dent upward."""
    p = sh.spline([(-0.5, 0.0), (-0.38, 0.22), (-0.16, 0.24), (0.0, 0.17), (0.16, 0.24), (0.38, 0.22), (0.5, 0.0), (0.32, -0.25), (0.0, -0.31), (-0.32, -0.25)], 8, closed=True)
    q = lambda v: sh.place(np.asarray(v, float), (x, y), angle, s)
    c.polygon(q(p), fill=fill, color="ink", width=0.8)
    c.path(q([(-0.05, 0.13), (0.05, 0.13)]), color="ink", width=1.1)


def seed_leaves(c, x, y, s, spread=38, fill=YELLOW):
    """Two thick seed leaves, s long, on both sides of the stem."""
    for m in (1, -1):
        p = sh.spline([(0.0, 0.0), (0.25, 0.21), (0.65, 0.24), (1.0, 0.03), (0.68, -0.13), (0.25, -0.11)], 8, closed=True) * [1, m]
        c.polygon(sh.place(p, (x, y), 90 - m * spread, s), fill=fill, color="ink", width=0.8)


def bean_plant(c, x, y, tall, leaves=4, size=0.42, pair=0.36, wide=1.0, fill=LEAF):
    """A green bean plant on the soil line y: a pair of single leaves, then leaves of three leaflets one at a time."""
    n = leaves
    up = [(x, y), (x + 0.015, y + 0.33 * tall), (x - 0.02, y + 0.66 * tall), (x + 0.01, y + tall)]
    p = sh.spline(up, 20)
    at = lambda t: p[int(round(t * (len(p) - 1)))]
    for k in range(n):
        t = 0.44 + 0.52 * k / max(n - 1, 1)
        m = 1 if k % 2 else -1
        s = size * (1.0 - 0.38 * k / max(n - 1, 1))
        three(c, *at(t), s, 90 - m * (62 - 22 * t), stalk=0.52 * wide * (1.05 - 0.45 * t), fill=fill)
    c.polygon(sh.tube(p, 0.055 * np.linspace(1, 0.55, len(p))), fill=STEM, color=None)
    q = at(0.27)
    for m in (1, -1):
        e = q + np.array([m * 0.16, 0.05])
        line(c, q, e, color=STEM, width=1.3)
        blade(c, HEART, *e, pair, 90 - m * 98, fill=fill)
    return at


# ------------------------------------------------------------------------------------------------ the other plants
def periwinkle(c, pts, s=0.20, pairs=6, fill=LEAF):
    """A shoot of the lesser periwinkle: smooth oval leaves in pairs along a thin stem."""
    p = sh.spline(pts, 20)
    c.path(p, color=STEM, width=1.4)
    d = np.gradient(p, axis=0)
    for k in range(pairs):
        i = int((0.16 + 0.80 * k / (pairs - 1)) * (len(p) - 1))
        a = math.degrees(math.atan2(d[i][1], d[i][0]))
        z = s * (1 - 0.30 * k / (pairs - 1))
        for m in (1, -1):
            blade(c, LONGISH, *p[i], z, a + m * (62 if k < pairs - 1 else 30), fill=fill, width=0.6, squash=1.15)


def maize(c, x, y, tall):
    """A maize plant: a stiff stem, long bent leaves in two rows, one ear and a tassel."""
    for k in range(7):
        t = 0.12 + 0.105 * k
        m = 1 if k % 2 else -1
        r = tall * (0.27 + 0.10 * math.sin(math.pi * (k + 1) / 8))
        p = sh.spline([(x, y + t * tall), (x + m * 0.45 * r, y + t * tall + 0.52 * r), (x + m * 0.85 * r, y + t * tall + 0.50 * r), (x + m * 1.15 * r, y + t * tall + 0.08 * r)], 14)
        u = np.linspace(0, 1, len(p))
        c.polygon(sh.tube(p, 0.050 * tall * (0.55 + 0.9 * u) * np.clip((1 - u) * 1.8, 0, 1)), fill=LEAF, color="plastid", width=0.6)
    c.polygon(sh.tube(np.array([[x, y], [x, y + 0.5 * tall], [x, y + 0.92 * tall]]), 0.030 * tall * np.array([1.2, 1.0, 0.6])), fill=STEM, color="plastid", width=0.5)
    c.polygon(sh.place(sh.blob(0.085 * tall, 0.028 * tall, 0, n=30), (x + 0.045 * tall, y + 0.47 * tall), 66, 1), fill=YELLOW, color="plastid", width=0.7)
    for a in (58, 74, 90, 106, 122):
        q = math.radians(a)
        c.segment((x, y + 0.90 * tall), (x + 0.14 * tall * math.cos(q), y + 0.90 * tall + 0.13 * tall * math.sin(q)), color=tint("membrane", 0.25), width=1.3)


# ------------------------------------------------------------------------------------------------ molecules
def ball(c, x, y, r, kind, marked=False):
    """An atom: carbon is dark, oxygen has a ring, hydrogen is small and white. A marked atom is filled and has a dot."""
    if kind == "C":
        c.circle((x, y), r, fill=GREY, color="ink", width=0.8)
    elif kind == "H":
        c.circle((x, y), 0.62 * r, fill="white", color="ink", width=0.8)
    else:
        c.circle((x, y), r, fill="accent" if marked else "white", color="ink", width=1.0)
        if marked:
            c.circle((x, y), 0.32 * r, fill="white", color=None)
        else:
            c.circle((x, y), 0.55 * r, fill="white", color="ink", width=0.6)


def co2(c, x, y, r, marked=False):
    ball(c, x - 1.7 * r, y, r, "O", marked)
    ball(c, x + 1.7 * r, y, r, "O", marked)
    ball(c, x, y, r, "C")


def h2o(c, x, y, r, marked=False):
    for m in (1, -1):
        ball(c, x + m * 1.15 * r, y - 0.85 * r, r, "H")
    ball(c, x, y, r, "O", marked)


def o2(c, x, y, r, marked=False):
    ball(c, x - 0.85 * r, y, r, "O", marked)
    ball(c, x + 0.85 * r, y, r, "O", marked)


def ring(c, x, y, r, fill=YELLOW, width=1.0, flat=0.0):
    """A sugar ring: six sides."""
    a = np.radians(np.arange(0, 360, 60) + flat)
    c.polygon(np.stack([x + r * np.cos(a), y + r * np.sin(a)], 1), fill=fill, color="wall", width=width)


# ------------------------------------------------------------------------------------------------ parts of a cell
def chloroplast(c, x, y, a, angle=0.0, detail=False):
    b = 0.52 * a
    q = lambda v: sh.place(np.asarray(v, float), (x, y), angle, 1)
    c.polygon(q(sh.blob(a, b, 0, n=60, power=2.3)), fill=YOUNG, color="plastid", width=1.0)
    if detail:
        c.path(q(np.vstack([sh.blob(a * 0.93, b * 0.90, 0, n=60, power=2.3)] * 1)), color="plastid", width=0.5)
        for u, n in ((-0.56, 5), (0.0, 6), (0.56, 5)):
            for k in range(n):
                v = (k - (n - 1) / 2) * 0.17 * b
                c.path(q([(u * a - 0.17 * a, v), (u * a + 0.17 * a, v)]), color="plastid", width=2.2)
        for v in (-0.085 * b, 0.255 * b):
            c.path(q([(-0.56 * a, v), (0.56 * a, v)]), color="plastid", width=0.8)
    else:
        for u in (-0.45, 0.0, 0.45):
            c.path(q([(u * a, -0.45 * b), (u * a, 0.45 * b)]), color="plastid", width=1.6)
