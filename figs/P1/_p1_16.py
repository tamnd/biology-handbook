"""Helpers shared by the figures of P1, Chapter 16, "How plants came to be so many". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
LEAF = tint("plastid", 0.45)
SOFT = tint("plastid", 0.72)
FLESH = tint("plastid", 0.86)
BODY = tint("plastid", 0.60)       # the grey-green skin of the two balls
BODYD = tint("plastid", 0.40)
STEM = tint("plastid", 0.30)
WOOD = tint("membrane", 0.55)
CLAY = tint("membrane", 0.45)
SOIL = tint("membrane", 0.78)
PETAL = "#F5CF5C"                  # a real yellow, for the flower of the star cactus
PETALD = "#E0A93A"
RIBS = 8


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


def oval(x, y, a, b=0.0, angle=0.0, n=48):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle, 1.0)


def curve(pts, n=120):
    """A smooth line through the points with n points at equal steps."""
    p = sh.spline(pts, 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def rod(c, pts, wide, fill, width=0.8, taper=1.0, n=60, edge="ink"):
    """A stem or a stalk along the points."""
    p = curve(pts, n)
    c.polygon(sh.tube(p, wide * np.linspace(1, taper, n)), fill=fill, color=edge, width=width)
    return p


def leaf(c, at, angle, long, wide, fill=LEAF, width=0.6, rib=True):
    """A pointed oval leaf from its base at `at`."""
    up = sh.spline([(0, 0), (0.12, 0.30), (0.38, 0.50), (0.68, 0.33), (1.0, 0.0)], 8) * [long, wide]
    c.polygon(sh.place(np.vstack([up, (up * [1, -1])[::-1]]), at, angle), fill=fill, color="ink", width=width)
    if rib:
        c.path(sh.place([(0, 0), (0.85 * long, 0)], at, angle), color="ink", width=0.35)


# ------------------------------------------------------------------------------------------------ the two balls
def _on(lon, lat, r, squash, tilt, depth=0.10):
    """A point of the ribbed ball (degrees) as (x, y, toward the viewer). Rib crests lie at multiples of 45 degrees."""
    a, b, t = math.radians(lon), math.radians(lat), math.radians(tilt)
    k = r * (1 - depth * (0.5 - 0.5 * math.cos(RIBS * a)) * math.cos(b))
    x, y, z = k * math.cos(b) * math.sin(a), squash * k * math.sin(b), k * math.cos(b) * math.cos(a)
    return x, y * math.cos(t) - z * math.sin(t), y * math.sin(t) + z * math.cos(t)


def _seen(lon, r, squash, tilt, lats):
    p = [_on(lon, b, r, squash, tilt) for b in lats]
    return np.array([(q[0], q[1]) for q in p if q[2] > 0.0]).reshape(-1, 2)


def ball(c, x, y, r, kind, tilt=20.0, squash=0.86, width=0.9, fine=True):
    """The ribbed ball from the side, a little from above. kind is "cactus" (woolly dots) or "spurge" (bands and bumps)."""
    at = np.array([x, y])
    pts = np.array([_on(a, b, r, squash, tilt)[:2] for a in np.arange(0, 360, 5.0) for b in np.arange(-90, 91, 6.0)])
    ang, rad = np.arctan2(pts[:, 1], pts[:, 0]), np.hypot(pts[:, 0], pts[:, 1])
    bins = np.linspace(-math.pi, math.pi, 73)
    edge = np.array([rad[(ang >= u) & (ang < v)].max() for u, v in zip(bins[:-1], bins[1:], strict=True)])
    mid = (bins[:-1] + bins[1:]) / 2
    c.polygon(at + sh.spline(np.stack([edge * np.cos(mid), edge * np.sin(mid)], 1), 3, closed=True), fill=BODY, color=None)
    lats = np.arange(84, -89, -4.0)
    for k in range(RIBS):                                             # the shaded side of each rib
        p, q = _seen(45 * k, r, squash, tilt, lats), _seen(45 * k + 22.5, r, squash, tilt, lats)
        if len(p) > 4 and len(q) > 4:
            c.polygon(at + np.vstack([p, q[::-1]]), fill=BODYD, color=None)
    if kind == "spurge" and fine:
        for k in range(RIBS):
            for b in np.arange(66, -60, -11.0):
                s = [_on(45 * k + u, b - 0.35 * (22 - abs(u)), r, squash, tilt) for u in np.linspace(-19, 19, 9)]
                if all(q[2] > 0.05 * r for q in s):
                    c.path(at + np.array([q[:2] for q in s]), color=tint("plastid", 0.88), width=max(0.7, 1.6 * r / 0.6))
    for k in range(RIBS):
        q = _seen(45 * k + 22.5, r, squash, tilt, lats)
        if len(q) > 4:
            c.path(at + q, color="ink", width=width)
    c.polygon(at + sh.spline(np.stack([edge * np.cos(mid), edge * np.sin(mid)], 1), 3, closed=True), fill=None, color="ink", width=width)
    for k in range(RIBS):
        for b in (np.arange(68, -60, -17.0) if kind == "cactus" else np.arange(68, -62, -8.5)):
            px, py, pz = _on(45 * k, b, r, squash, tilt)
            if pz < 0.10 * r:
                continue
            f = math.sqrt(max(pz / r, 0.1))
            if kind == "cactus":
                c.circle((x + px, y + py), 0.062 * r * (0.6 + 0.4 * f), fill="white", color="ink", width=0.5 * width)
            else:
                c.circle((x + px, y + py), 0.028 * r * (0.6 + 0.4 * f), fill="ink", color=None)


def from_above(c, x, y, r, kind, width=1.0):
    """The ball seen from above, with its eight ribs."""
    at = np.array([x, y])
    a = np.radians(np.arange(0, 360, 2.5))
    k = r * (1 - 0.15 * np.abs(np.sin(4 * a)) ** 6)
    c.polygon(at + np.stack([k * np.cos(a), k * np.sin(a)], 1), fill=BODY, color="ink", width=width)
    for i in range(RIBS):
        t0, t1 = math.radians(45 * i), math.radians(45 * i + 22.5)
        u, v = np.array([math.cos(t0), math.sin(t0)]), np.array([math.cos(t1), math.sin(t1)])
        arc = [at + r * (1 - 0.15 * abs(math.sin(4 * t)) ** 6) * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(t0, t1, 10)]
        c.polygon(np.vstack([[at + 0.06 * r * u], arc, [at + 0.06 * r * v]]), fill=BODYD, color=None)
        if kind == "spurge":
            for q in np.arange(0.24, 0.96, 0.105):
                s = [at + r * q * (1 - 0.06 * abs(f)) * np.array([math.cos(t0 + f * 0.30), math.sin(t0 + f * 0.30)]) for f in np.linspace(-1, 1, 9)]
                c.path(s, color=tint("plastid", 0.88), width=1.6)
        c.path([at + 0.07 * r * v, at + 0.855 * r * v], color="ink", width=width)
    a2 = at + np.stack([k * np.cos(a), k * np.sin(a)], 1)
    c.path(a2, color="ink", width=width, closed=True)
    for i in range(RIBS):
        u = np.array([math.cos(math.radians(45 * i)), math.sin(math.radians(45 * i))])
        for q in (np.arange(0.27, 0.95, 0.165) if kind == "cactus" else np.arange(0.18, 0.99, 0.072)):
            c.circle(at + r * q * u, (0.055 if kind == "cactus" else 0.024) * r, fill="white" if kind == "cactus" else "ink", color="ink" if kind == "cactus" else None, width=0.6)
    if kind == "cactus":
        c.circle(at, 0.075 * r, fill="white", color="ink", width=0.6)


def open_flower(c, x, y, s, width=0.7, spread=78.0):
    """The wide yellow flower with many petals from the side, its foot at (x, y), s high."""
    c.polygon([(x - 0.07 * s, y), (x + 0.07 * s, y), (x + 0.17 * s, y + 0.22 * s), (x - 0.17 * s, y + 0.22 * s)], fill=LEAF, color="ink", width=width)
    for n, long, fill, off in ((9, 0.92, PETALD, 0.0), (8, 0.86, PETAL, 0.0), (5, 0.72, PETAL, 0.02)):
        sp = spread if n == 9 else spread * 0.86 if n == 8 else spread * 0.50
        for a in sorted(np.linspace(-sp, sp, n), key=abs, reverse=True):
            leaf(c, (x, y + (0.14 + off) * s), 90 - a, long * s, 0.26 * s, fill=fill, width=width, rib=False)


def cup(c, x, y, s, width=0.7):
    """A small cup of a spurge from the side, its foot at (x, y), s high, with stamens at its mouth."""
    for u in (-0.16, 0.0, 0.16):
        c.path([(x + u * 0.6 * s, y + 0.6 * s), (x + u * s, y + 0.95 * s)], color="ink", width=width)
        c.circle((x + u * s, y + 0.97 * s), 0.07 * s, fill=PETALD, color="ink", width=0.5 * width)
    c.polygon([(x - 0.05 * s, y), (x + 0.05 * s, y), (x + 0.22 * s, y + 0.30 * s), (x + 0.28 * s, y + 0.70 * s), (x - 0.28 * s, y + 0.70 * s), (x - 0.22 * s, y + 0.30 * s)], fill=SOFT, color="ink", width=width)


def dots_ground(c, x0, x1, y, seed=0, n=0, deep=0.10):
    """A line of dry ground with a few stones under it."""
    c.path([(x0, y), (x1, y)], color="ink", width=1.0)
    rs = np.random.RandomState(seed)
    n = n or int((x1 - x0) * 22)
    c.stipple(np.stack([rs.uniform(x0 + 0.02, x1 - 0.02, n), y - 0.02 - rs.uniform(0.01, deep, n)], 1), 0.014, color="ink")


# ------------------------------------------------------------------------------------------------ leafy plants
def shrub(c, x, y, s, thick=0.05, flower="", dry=False, size=1.0, width=0.6):
    """A small woody plant, s high, with its foot at (x, y). thick is the width of its stem as a part of s."""
    fill = WOOD if thick <= 0.09 else STEM
    if dry:
        fill = PALE
    arms = [((0, 0.42 * thick), (0.01, 0.42), (-0.02, 0.86), 1.0), ((0.0, 0.34), (0.16, 0.50), (0.26, 0.74), 0.7), ((0.0, 0.26), (-0.17, 0.42), (-0.29, 0.62), 0.7)]
    if dry:
        arms.append(((0.0, 0.50), (0.09, 0.66), (0.10, 0.80), 0.6))
    lines = []
    for p0, p1, p2, k in arms[::-1]:
        q = [(x + s * u, y + s * v) for u, v in (p0, p1, p2)]
        rod(c, q, max(thick * s * k, 0.014), fill, width=width, taper=0.75)
        lines.append(curve(q, 30))
    if not dry:
        for p in lines:
            long = len(p)
            for j, u in enumerate((0.55, 0.78, 0.98)):
                m = 1 if j % 2 else -1
                for a in ((-38, 38) if u > 0.9 else (m * 58, -m * 46)):
                    leaf(c, p[int(u * (long - 1))], 90 + a, 0.21 * s * size, 0.085 * s * size, width=width * 0.8, rib=False)
    top = lines[-1][-1]
    if flower == "round":
        open_flower(c, top[0], top[1], 0.28 * s, width=0.5)
    elif flower == "cup":
        cup(c, top[0], top[1], 0.20 * s, width=0.5)
    return top


def hand_leaf(c, x, y, s, angle, width=0.6):
    """The leaf of cassava: a stalk and seven long fingers."""
    d = np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])
    e = np.array([x, y]) + 0.55 * s * d
    c.path([(x, y), e], color="ink", width=1.0)
    for k in (-3, 3, -2, 2, -1, 1, 0):
        leaf(c, e, angle + 40 * k, s * (0.62 - 0.055 * abs(k)), 0.15 * s, width=width, rib=False)


def moss(c, x, y, tall, n=8, width=0.5, fill=LEAF):
    """A small leafy moss shoot."""
    c.path([(x, y), (x, y + 0.9 * tall)], color="ink", width=1.1)
    for k in range(n):
        u = 0.05 + 0.82 * k / (n - 1)
        for m in (1, -1):
            leaf(c, (x, y + u * tall), 90 + m * (60 - 30 * u), 0.36 * tall, 0.10 * tall, fill=fill, width=width, rib=False)
    leaf(c, (x, y + 0.80 * tall), 90, 0.30 * tall, 0.09 * tall, fill=fill, width=width, rib=False)


def fern(c, x, y, s, angle=62.0, width=0.5, pairs=8):
    """A fern leaf, s long, that rises from (x, y)."""
    q = lambda p: sh.place(np.asarray(p, float), (x, y), angle, s)
    p = curve(q([(0, 0), (0.5, 0.05), (1.0, -0.06)]), 60)
    c.path(p, color="ink", width=1.0)
    tg = sh.tangents(p)
    for k in range(pairs):
        u = 0.20 + 0.76 * k / (pairs - 1)
        i = int(u * 59)
        a = math.degrees(math.atan2(tg[i][1], tg[i][0]))
        long = s * 0.34 * math.sin(math.pi * (0.22 + 0.74 * u)) ** 0.8
        for m in (1, -1):
            leaf(c, p[i], a + m * 66, long, 0.30 * long + 0.01 * s, width=width, rib=False)


def conifer(c, x, y, s, width=0.7):
    """A conifer as three tiers on a trunk, s high."""
    c.polygon([(x - 0.045 * s, y), (x + 0.045 * s, y), (x + 0.03 * s, y + 0.3 * s), (x - 0.03 * s, y + 0.3 * s)], fill=WOOD, color="ink", width=width)
    for b, h, r in ((0.16, 0.42, 0.33), (0.38, 0.38, 0.26), (0.60, 0.40, 0.18)):
        c.polygon([(x - r * s, y + b * s), (x + r * s, y + b * s), (x, y + (b + h) * s)], fill=STEM, color="ink", width=width)


def daisy(c, x, y, r, n=8, width=0.5, fill=PETAL):
    """A flower from the front."""
    for k in range(n):
        leaf(c, (x, y), 360 / n * k + 90, r, 0.52 * r, fill=fill, width=width, rib=False)
    c.circle((x, y), 0.26 * r, fill=PETALD, color="ink", width=width)


def tube_dot(c, x, y, s, m=1):
    """A tilted laboratory tube, for a DNA sequence."""
    c.polygon(sh.place(np.array([(-0.16, 0.5), (0.16, 0.5), (0.16, -0.2), (0.0, -0.5), (-0.16, -0.2)]), (x, y), 14 * m, s), fill="white", color="ink", width=0.8)
