"""Helpers shared by the figures of P1, Chapter 8, "Plants respire all day and all night". One unit of a drawing is one inch on the page."""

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


# ------------------------------------------------------------------------------------------------ roots
def taper(c, pts, wide, fill=ROOT, tip=0.25):
    p = sh.spline(pts, 12)
    c.polygon(sh.tube(p, wide * np.linspace(1, tip, len(p))), fill=fill, color=None)


def root(c, x, y, length, side=0, wide=0.05, seed="r", spread=0.5, fill=ROOT):
    """A main root that goes down from (x, y), with `side` side roots on both sides in turn."""
    rs = sh.rng("p1-08", seed)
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


# ------------------------------------------------------------------------------------------------ parts of a cell
def chloroplast(c, x, y, a, angle=0.0, detail=False):
    b = 0.52 * a
    q = lambda v: sh.place(np.asarray(v, float), (x, y), angle, 1)
    c.polygon(q(sh.blob(a, b, 0, n=60, power=2.3)), fill=YOUNG, color="plastid", width=1.0)
    for u in (-0.5, 0.0, 0.5):
        for k in range(4):
            v = (k - 1.5) * 0.26 * b
            c.path(q([(u * a - 0.17 * a, v), (u * a + 0.17 * a, v)]), color="plastid", width=1.8)


def mitochondrion(c, x, y, a, angle=0.0):
    """A cut mitochondrion: a long oval with folds of the inner membrane."""
    b = 0.46 * a
    q = lambda v: sh.place(np.asarray(v, float), (x, y), angle, 1)
    c.polygon(q(sh.blob(a, b, 0, n=60, power=2.4)), fill=tint("rna", 0.72), color="ink", width=1.0)
    for k, u in enumerate((-0.6, -0.3, 0.0, 0.3, 0.6)):
        m = 1 if k % 2 else -1
        c.path(q(sh.spline([(u * a - 0.05 * a, m * 0.86 * b), (u * a, -m * 0.35 * b), (u * a + 0.05 * a, m * 0.86 * b)], 8)), color="ink", width=0.8)


# ------------------------------------------------------------------------------------------------ things on the table
def moon(c, x, y, r, back):
    """A thin moon: a light disc with a dark one over it."""
    c.circle((x, y), r, fill="white", color=None)
    c.circle((x + 0.42 * r, y + 0.18 * r), 0.92 * r, fill=back, color=None)


def night_window(c, x0, y0, x1, y1, sky, frame="white"):
    box(c, x0, y0, x1, y1, fill=sky, width=1.0)
    c.circle((x0 + 0.27 * (x1 - x0), y0 + 0.70 * (y1 - y0)), 0.13, fill="white", color=None)
    c.circle((x0 + 0.27 * (x1 - x0) + 0.055, y0 + 0.70 * (y1 - y0) + 0.025), 0.12, fill=sky, color=None)
    xm, ym = (x0 + x1) / 2, y0 + 0.47 * (y1 - y0)
    for a, b in (((xm, y0), (xm, y1)), ((x0, ym), (x1, ym))):
        c.segment(a, b, color=frame, width=3.0)


def pot(c, x, y, wide, high, fill=None):
    """A flower pot that stands on y."""
    f = fill or tint("rna", 0.60)
    c.polygon([(x - 0.38 * wide, y), (x + 0.38 * wide, y), (x + 0.46 * wide, y + 0.80 * high), (x - 0.46 * wide, y + 0.80 * high)], fill=f, color="ink", width=0.9)
    box(c, x - 0.50 * wide, y + 0.78 * high, x + 0.50 * wide, y + high, fill=f, width=0.9)


def potato(c, x, y, s, seed="p", angle=0.0):
    rs = sh.rng("p1-08", "potato", seed)
    p = sh.place(sh.blob(0.5 * s, 0.36 * s, 0.10, rs, n=50), (x, y), angle, 1)
    c.polygon(p, fill=tint("membrane", 0.60), color="ink", width=0.9)
    for u, v in ((-0.25, 0.10), (0.05, -0.12), (0.22, 0.12)):
        e = sh.place(np.array([(u - 0.05, v), (u, v + 0.03), (u + 0.05, v)]) * s, (x, y), angle, 1)
        c.path(e, color="ink", width=0.7)


def sprout(c, x, y, s, angle=0.0):
    """A bean seed that has a short white root."""
    a = math.radians(angle)
    d, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p = np.array([x, y]) + 0.40 * s * d
    taper(c, [p, p + 0.35 * s * d - 0.10 * s * n, p + 0.70 * s * d - 0.45 * s * n], 0.17 * s, fill="white", tip=0.35)
    line(c, p, p + 0.35 * s * d - 0.10 * s * n, p + 0.70 * s * d - 0.45 * s * n, color="ink", width=0.35)
    bean_seed(c, x, y, s, angle)


def flask(c, x, y, wide, high, neck=0.40, seeds=22, size=0.17, seed="f"):
    """A vacuum flask cut lengthwise: two walls with nothing between them, sprouting beans and a loose plug."""
    r = wide / 2
    out = [(x - neck / 2, y + high), (x - neck / 2, y + 0.84 * high), (x - r, y + 0.70 * high), (x - r, y + 0.10 * high), (x - 0.6 * r, y), (x + 0.6 * r, y), (x + r, y + 0.10 * high),
           (x + r, y + 0.70 * high), (x + neck / 2, y + 0.84 * high), (x + neck / 2, y + high)]
    g = 0.09
    ins = [(x - neck / 2 + 0.05, y + high), (x - neck / 2 + 0.05, y + 0.86 * high - 0.03), (x - r + g, y + 0.70 * high - 0.02), (x - r + g, y + 0.10 * high + 0.05), (x - 0.6 * r + 0.03, y + g),
           (x + 0.6 * r - 0.03, y + g), (x + r - g, y + 0.10 * high + 0.05), (x + r - g, y + 0.70 * high - 0.02), (x + neck / 2 - 0.05, y + 0.86 * high - 0.03), (x + neck / 2 - 0.05, y + high)]
    c.polygon(out, fill=tint("ink", 0.72), color="ink", width=1.1)
    c.polygon(ins, fill="white", color="ink", width=0.8)
    rs = sh.rng("p1-08", "flask", seed)
    cols = max(2, int((wide - 2 * g - 0.06) / (1.02 * size)))
    for k in range(seeds):
        i, j = k % cols, k // cols
        u = x + (i - (cols - 1) / 2) * 1.02 * size + (0.18 * size if j % 2 else -0.18 * size)
        a = rs.uniform(-30, 30)
        sprout(c, u, y + g + 0.62 * size + 0.66 * size * j, size, 180 + a if 2 * i >= cols else a)
    c.polygon(sh.blob(neck / 2 - 0.03, 0.10, 0.10, sh.rng("p1-08", "plug", seed), n=40) + np.array([x, y + 0.95 * high]), fill="white", color=GREY, width=0.9)
    return y + g + 0.62 * size + 0.66 * size * (seeds // cols)


def thermometer(c, x, y0, y1, level, wide=0.055):
    """A glass thermometer from y0 to y1, filled up to the share `level`."""
    c.rounded_rect(x - wide / 2, y0, x + wide / 2, y1, wide / 2, fill="white", color="ink", width=0.8)
    c.circle((x, y0 + 0.02), 0.62 * wide, fill="rna", color="ink", width=0.6)
    c.segment((x, y0 + 0.02), (x, y0 + level * (y1 - y0)), color="rna", width=1.8)
