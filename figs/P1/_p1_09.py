"""Helpers shared by the figures of P1, Chapter 9, "Minerals, not meals". One unit of a drawing is one inch on the page.

The bean is drawn as it grows: a pair of single heart-shaped first leaves that stand opposite each other, then leaves with three leaflets, one at each node, on
alternate sides. A pale leaf is a leaf that lacks a mineral; a word beside it says so."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
GREEN = tint("plastid", 0.32)
MIDDLE = tint("plastid", 0.62)
SICK = tint("wall", 0.70)
WATER = tint("water", 0.80)
STEM = tint("plastid", 0.45)
ROOT = tint("ink", 0.35)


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


def ray(p, deg, r):
    """The point at the distance r from p in the direction deg."""
    return np.array([p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg))])


# ------------------------------------------------------------------------------------------------ leaves
EGG = [(0.0, 0.0), (0.06, 0.17), (0.20, 0.31), (0.38, 0.33), (0.60, 0.23), (0.82, 0.08), (1.0, 0.0)]
HEART = [(0.05, 0.0), (-0.05, 0.13), (0.00, 0.29), (0.16, 0.40), (0.38, 0.38), (0.62, 0.25), (0.84, 0.08), (1.0, 0.0)]
ARROW = [(0.10, 0.0), (-0.12, 0.10), (-0.24, 0.25), (-0.05, 0.22), (0.15, 0.20), (0.45, 0.13), (0.75, 0.06), (1.0, 0.0)]


def blade(c, base, deg, long, half=EGG, wide=1.0, fill=GREEN, veins="white", edge="plastid", width=0.6):
    """A leaf blade with its base at `base`, its tip in the direction deg, and its midrib and side veins."""
    p = sh.spline(half, 6)
    p = np.vstack([p, (p * [1, -1])[::-1][1:-1]]) * [1, wide]
    c.polygon(sh.place(p, base, deg, long), fill=fill, color=edge, width=width)
    if veins:
        q = lambda pts: sh.place(np.array(pts, float), base, deg, long)
        c.path(q([(0.04, 0.0), (0.93, 0.0)]), color=veins, width=0.7)
        for u in (0.16, 0.36, 0.56):
            h = 0.72 * float(np.interp(u + 0.16, [a for a, _ in half][2:], [b for _, b in half][2:])) * wide
            for m in (1, -1):
                c.path(q([(u, 0.0), (u + 0.16, m * h)]), color=veins, width=0.45)


def three(c, node, deg, stalk, long, droop=25, fill=GREEN, veins="white", edge="plastid", stem=STEM):
    """A bean leaf of three leaflets on its stalk: two side leaflets that stand opposite each other and one at the end."""
    side = 1 if math.cos(math.radians(deg)) >= 0 else -1
    a = ray(node, deg, stalk)
    d = deg - side * droop
    b = ray(a, d, 0.30 * long)
    line(c, node, a, b, color=stem, width=1.2)
    for m in (72, -72):
        blade(c, a, d + m, 0.86 * long, wide=0.95, fill=fill, veins=veins, edge=edge)
    blade(c, b, d, long, fill=fill, veins=veins, edge=edge)


def pair(c, node, long, fill=GREEN, veins="white", edge="plastid", stalk=0.10, stem=STEM, deg=20, droop=45):
    """The first two leaves of a bean: single, heart-shaped, opposite each other."""
    for m in (1, -1):
        a = ray(node, deg if m == 1 else 180 - deg, stalk)
        line(c, node, a, color=stem, width=1.1)
        blade(c, a, deg - droop if m == 1 else 180 - deg + droop, long, HEART, fill=fill, veins=veins, edge=edge)


def roots(c, x, y, deep, wide, n=7, color=ROOT, width=1.0, seed=3):
    """A main root with side roots, from (x, y) down."""
    r = np.random.RandomState(seed)
    main = [(x, y), (x + 0.02 * wide, y - 0.35 * deep), (x - 0.04 * wide, y - 0.7 * deep), (x + 0.03 * wide, y - deep)]
    p = sh.spline(main, 12)
    line(c, *main, color=color, width=width * 1.3)
    for k in range(n):
        u = 0.10 + 0.72 * k / max(n - 1, 1)
        q = p[int(u * (len(p) - 1))]
        m = 1 if k % 2 else -1
        a = wide / 2 * (1 - 0.45 * u) * (0.8 + 0.2 * r.rand())
        line(c, q, (q[0] + m * 0.55 * a, q[1] - 0.10 * deep), (q[0] + m * a, q[1] - (0.24 + 0.08 * r.rand()) * deep), color=color, width=width * 0.7)


def bean(c, x, y, high, leaves, first=None, first_at=0.30, long=0.34, stem=STEM, tip=True):
    """A bean plant with its stem base at (x, y). leaves = [(share of the height, side, size, fill, veins)]; first = (fill, size) of the pair of single leaves."""
    f = lambda u: np.array([x + 0.03 * high * math.sin(5 * u), y + u * high])
    line(c, *[f(u) for u in np.linspace(0, 1, 9)], color=stem, width=1.8)
    if first:
        pair(c, f(first_at), first[1], fill=first[0])
    for u, m, s, fill, veins in leaves:
        three(c, f(u), 52 if m > 0 else 128, 0.55 * s * long / 0.34 * 0.42, s * long, fill=fill, veins=veins)
    if tip:
        blade(c, f(1), 78, 0.10, fill=leaves[-1][3] if leaves else GREEN, veins=None)


def jar(c, x, y, wide=0.62, high=0.86, level=0.80, wool=True):
    """A jar with water, its foot at y and its middle at x. Draw the roots after it, and the plant last."""
    a, b = x - wide / 2, x + wide / 2
    n = 0.36 * wide
    c.rounded_rect(a + 0.02, y + 0.02, b - 0.02, y + level * high * 0.92, 0.06, fill=WATER, color=None)
    c.path([(a + 0.02, y + level * high * 0.92), (b - 0.02, y + level * high * 0.92)], color="water", width=0.7)
    s = [(x - n, y + high), (x - n, y + 0.93 * high), (a, y + 0.82 * high), (a, y + 0.06), (a + 0.06, y), (b - 0.06, y), (b, y + 0.06), (b, y + 0.82 * high), (x + n, y + 0.93 * high), (x + n, y + high)]
    c.path(s, color="ink", width=1.0)
    if wool:
        c.polygon(sh.blob(n * 0.98, 0.055, rough=0.12, n=40, rs=np.random.RandomState(5)) + np.array([x, y + 0.985 * high]), fill="white", color="ink", width=0.6)


def sack(c, x, y, wide, high, words=("16", "16", "8"), size=""):
    """A paper sack with its foot at y and its middle at x, and three numbers on it."""
    a, b = x - wide / 2, x + wide / 2
    p = [(a + 0.02, y), (b - 0.02, y), (b + 0.02, y + 0.30 * high), (b, y + 0.70 * high), (b - 0.03, y + high), (a + 0.03, y + high), (a, y + 0.70 * high), (a - 0.02, y + 0.30 * high)]
    c.polygon(sh.spline(p, 6, closed=True), fill=PALE, color="ink", width=0.9)
    c.path([(a + 0.03, y + 0.88 * high), (b - 0.03, y + 0.88 * high)], color="ink", width=0.6, dash="dashed")
    if words:
        c.text((x, y + 0.34 * high), r"\textbf{" + "-".join(words) + "}", size=size)
    blade(c, (x - 0.13 * high, y + 0.55 * high), 28, 0.30 * high, fill=GREEN)


def barrel(c, x, y, wide, tops, high, water=True, names=None):
    """A barrel whose staves reach to different heights (shares of high). The water stands at the lowest one."""
    n = len(tops)
    d = wide / n
    low = min(tops)
    for k, t in enumerate(tops):
        u = x - wide / 2 + k * d
        c.polygon([(u, y), (u + d, y), (u + d, y + t * high), (u, y + t * high)], fill=tint("membrane", 0.72) if t > low else tint("accent", 0.72), color="ink", width=0.8)
        if names:
            say(c, u + d / 2, y + 0.16 * high, names[k])
    for q in (0.05, 0.34):
        c.path([(x - wide / 2 - 0.01, y + q * high), (x + wide / 2 + 0.01, y + q * high)], color="ink", width=1.6)
    if water:
        k = tops.index(low)
        u = x - wide / 2 + (k + 0.5) * d
        c.spline([(u - 0.3 * d, y + low * high + 0.02), (u, y + low * high + 0.05), (u + 0.3 * d, y + low * high + 0.02)], color="water", width=1.4)


def fish(c, x, y, s, flip=False, dead=False, color=GREY):
    m = -1 if flip else 1
    v = -1 if dead else 1
    q = lambda pts: [(x + m * a * s, y + v * b * s) for a, b in pts]
    c.polygon(sh.spline(q([(0.5, 0.0), (0.25, 0.15), (-0.05, 0.16), (-0.32, 0.04), (-0.32, -0.04), (-0.05, -0.15), (0.25, -0.14)]), 6, closed=True), fill=color, color=color, width=0.4)
    c.polygon(q([(-0.28, 0.0), (-0.52, 0.17), (-0.46, 0.0), (-0.52, -0.17)]), fill=color, color=color, width=0.4)
    e = q([(0.30, 0.04)])[0]
    if dead:
        for g in (1, -1):
            c.path([(e[0] - 0.04 * s, e[1] - g * 0.04 * s), (e[0] + 0.04 * s, e[1] + g * 0.04 * s)], color="white", width=0.7)
    else:
        c.circle(e, 0.03 * s, fill="white", color=None)


def two_basins(x, y, s, n=200):
    """The outline of a lake with two basins and a narrow place between them, 2 s long, from above."""
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    u = np.cos(t)
    v = np.sin(t) * (0.20 + 0.36 * np.abs(u) ** 0.9 * np.sqrt(np.clip(1.15 - u ** 2, 0, 1)) * 1.6)
    v = v * (1 + 0.10 * np.sin(3 * t + 0.6)) + 0.05 * u
    return np.stack([x + s * u, y + s * v], axis=1)


def halves(p, x):
    """The left and the right part of the outline p, cut along the upright line at x."""
    up, low = (float(np.interp(x, q[np.argsort(q[:, 0]), 0], q[np.argsort(q[:, 0]), 1])) for q in (p[: len(p) // 2], p[len(p) // 2:]))
    a, b = p[p[:, 0] < x], p[p[:, 0] > x]
    a, b = a[np.argsort(np.arctan2(a[:, 1] - p[:, 1].mean(), a[:, 0] - x) % (2 * math.pi))], b[np.argsort(np.arctan2(b[:, 1] - p[:, 1].mean(), b[:, 0] - x))]
    return np.vstack([[(x, up)], a, [(x, low)]]), np.vstack([[(x, low)], b, [(x, up)]])
