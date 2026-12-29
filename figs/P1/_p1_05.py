"""Helpers shared by the figures of P1, Chapter 5, "Roots search and hold". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SOIL = tint("muted", 0.62)
XYLEM = tint("series1", 0.50)
PHLOEM = tint("series2", 0.50)
GREEN = tint("plastid", 0.32)
STEM = tint("plastid", 0.45)
SOFT = tint("plastid", 0.84)
NET = tint("plastid", 0.45)
WET = tint("water", 0.78)
ROOT = "white"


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


# ------------------------------------------------------------------------------------------------ nets of cells
def cut(poly, m, n):
    """The part of a convex polygon on the side of the line through m that n does not point to."""
    out = []
    v = (poly - m) @ n
    for i in range(len(poly)):
        a, b, va, vb = poly[i - 1], poly[i], v[i - 1], v[i]
        if (va <= 0) != (vb <= 0):
            out.append(a + (b - a) * va / (va - vb))
        if vb <= 0:
            out.append(b)
    return np.array(out).reshape(-1, 2)


def soft(poly, k=0.25, times=2):
    """A polygon with its corners cut: k = 0.5 gives the roundest cell."""
    p = np.asarray(poly, float)
    for _ in range(times):
        a, b = p, np.roll(p, -1, axis=0)
        p = np.stack([a + k * (b - a), b - k * (b - a)], axis=1).reshape(-1, 2)
        k = 0.25
    return p


def rings(x, y, r0, r1, rows, first, key):
    """Points for the cells of a round tissue: `rows` rings between the radii r0 and r1, the innermost with `first` cells."""
    rs = sh.rng("p1-05", key)
    out = []
    for k in range(rows):
        r = r0 + (r1 - r0) * (k + 0.5) / rows
        n = int(round(first * r / (r0 + (r1 - r0) * 0.5 / rows)))
        a0 = 360 / n * (k % 2) / 2
        for i in range(n):
            out.append(ray((x, y), a0 + 360 / n * (i + rs.uniform(-0.12, 0.12)), r + rs.uniform(-0.08, 0.08) * (r1 - r0) / rows))
    return np.array(out)


def cells(pts, wall=0.0, reach=1.1, k=0.3):
    """The outline of the cell round each point, with half of the wall taken off on each side."""
    out = []
    for i, p in enumerate(pts):
        d = np.hypot(*(pts - p).T)
        near = np.argsort(d)[1:19]
        r = reach * np.median(d[near[:3]]) * 0.55
        q = sh.blob(r, r, 0, n=16) + p
        for j in near:
            n = (pts[j] - p) / d[j]
            q = cut(q, p + n * (d[j] - wall) / 2, n)
            if len(q) < 3:
                break
        if len(q) >= 3:
            out.append(soft(q, k))
    return out


def band(x, y, r0, r1, a0, a1, n=7):
    """A piece of a ring between two radii and two directions (degrees)."""
    t = np.linspace(a0, a1, n)
    return np.vstack([[ray((x, y), a, r1) for a in t], [ray((x, y), a, r0) for a in t[::-1]]])


def bean_strand(c, x, y, s, width=0.7):
    """The strand of a bean root with the radius s: a star of xylem with four arms and four patches of phloem."""
    arm = sh.spline([(0.10, -0.24), (0.45, -0.18), (0.84, -0.09), (0.90, 0.0), (0.84, 0.09), (0.45, 0.18), (0.10, 0.24)], 6) * s
    c.polygon(sh.union([sh.place(arm, (x, y), 90 * k) for k in range(4)] + [oval(x, y, 0.27 * s)], 0.004), fill=XYLEM, color="ink", width=width)
    c.circle((x, y), 0.14 * s, fill="white", color="ink", width=width)
    for k in range(4):
        for r, q in ((0.33, 0.105), (0.55, 0.085), (0.74, 0.06)):
            c.circle(tuple(ray((x, y), 90 * k, r * s)), q * s, fill="white", color="ink", width=width)
        c.polygon(sh.place(oval(0, 0, 0.13 * s, 0.22 * s), ray((x, y), 45 + 90 * k, 0.62 * s), 45 + 90 * k), fill=PHLOEM, color="ink", width=width)


def rice_strand(c, x, y, s, width=0.6):
    """The strand of a rice root with the radius s: a ring of wide pipes round a pith."""
    c.polygon(oval(x, y, s), fill="white", color="ink", width=width)
    for k in range(5):
        c.circle(tuple(ray((x, y), 90 + 72 * k, 0.55 * s)), 0.22 * s, fill=XYLEM, color="ink", width=width)
        c.polygon(sh.place(oval(0, 0, 0.09 * s, 0.13 * s), ray((x, y), 54 + 72 * k, 0.78 * s), 54 + 72 * k), fill=PHLOEM, color="ink", width=width * 0.8)


# ------------------------------------------------------------------------------------------------ plants
EGG = [(0.0, 0.0), (0.06, 0.17), (0.20, 0.31), (0.38, 0.33), (0.60, 0.23), (0.82, 0.08), (1.0, 0.0)]
HEART = [(0.05, 0.0), (-0.05, 0.13), (0.00, 0.29), (0.16, 0.40), (0.38, 0.38), (0.62, 0.25), (0.84, 0.08), (1.0, 0.0)]


def blade(c, base, deg, long, half=EGG, wide=1.0, fill=GREEN, veins="white"):
    """A leaf blade with its base at `base` and its tip in the direction deg."""
    p = sh.spline(half, 6)
    p = np.vstack([p, (p * [1, -1])[::-1][1:-1]]) * [1, wide]
    c.polygon(sh.place(p, base, deg, long), fill=fill, color="plastid", width=0.6)
    if veins:
        c.path(sh.place(np.array([(0.04, 0.0), (0.93, 0.0)]), base, deg, long), color=veins, width=0.7)


def three(c, node, deg, stalk, long, droop=25):
    """A bean leaf of three leaflets on its stalk."""
    side = 1 if math.cos(math.radians(deg)) >= 0 else -1
    a = ray(node, deg, stalk)
    d = deg - side * droop
    b = ray(a, d, 0.30 * long)
    line(c, node, a, b, color=STEM, width=1.2)
    for m in (72, -72):
        blade(c, a, d + m, 0.86 * long, wide=0.95)
    blade(c, b, d, long)


def pair(c, node, long, stalk=0.08, deg=20, droop=45):
    """The first two leaves of a bean: single, heart-shaped, opposite each other."""
    for m in (1, -1):
        a = ray(node, deg if m == 1 else 180 - deg, stalk)
        line(c, node, a, color=STEM, width=1.1)
        blade(c, a, deg - droop if m == 1 else 180 - deg + droop, long, HEART)


def rice(c, x, y, high, shoots=4, seed=1, spread=0.30):
    """A clump of rice with its foot at (x, y): narrow blades that bend over, each from a sheath round its shoot."""
    rs = np.random.RandomState(seed)
    for k in range(shoots):
        u = (k - (shoots - 1) / 2) / max(shoots - 1, 1) * 2
        top = np.array([x + u * spread * high * 0.55, y + high * (0.50 - 0.06 * abs(u))])
        foot = np.array([x + u * 0.05 * high, y])
        for m, h in ((-1, 0.42), (1, 0.60), (-1, 0.80), (1, 1.0)):
            a = foot + (top - foot) * h
            s = high * (0.42 + 0.10 * rs.rand())
            d = 0.6 * u + m * (0.42 + 0.15 * rs.rand())
            p = [a, a + s * np.array([0.30 * d, 0.45]), a + s * np.array([0.78 * d, 0.66]), a + s * np.array([1.25 * d, 0.50])]
            q = sh.spline(p, 10)
            n = sh.normals(q)
            t = np.linspace(0, 1, len(q))[:, None]
            half = 0.017 * high * np.sin(np.clip(t * 0.92 + 0.08, 0, 1) * math.pi) ** 0.6
            c.polygon(np.vstack([q + n * half, (q - n * half)[::-1]]), fill=GREEN if m > 0 else STEM, color="plastid", width=0.5)
        line(c, foot, top, color=STEM, width=2.6 * min(high, 1.3) / 1.0)


def thread(c, pts, width=1.8, edge=0.8, fill="white"):
    """A root as a white thread with an ink edge."""
    line(c, *pts, color="ink", width=width + edge)
    line(c, *pts, color=fill, width=width)


def tuft(c, x, y, deep, wide, n=18, width=1.4, seed=4, branches=False):
    """A tuft of roots of about equal thickness from the foot (x, y)."""
    rs = np.random.RandomState(seed)
    us = np.linspace(-1, 1, n)
    paths = []
    for u in us[np.argsort(-np.abs(us))]:
        d = deep * (1 - 0.42 * abs(u) ** 1.5) * (0.86 + 0.14 * rs.rand())
        q = u * wide / 2
        j = lambda: 0.035 * wide * (rs.rand() - 0.5)
        paths.append([(x + 0.04 * wide * u, y), (x + 0.45 * q + j(), y - 0.30 * d), (x + 0.80 * q + j(), y - 0.65 * d), (x + q + j(), y - d)])
    if branches:
        for p in paths:
            q = sh.spline(p, 10)
            for i in range(9, len(q) - 3, 4):
                m = 1 if (i // 4) % 2 else -1
                line(c, q[i], q[i] + (m * 0.05, -0.035), q[i] + (m * 0.085, -0.10), color="ink", width=0.5)
    for p in paths:
        thread(c, p, width)
    return paths


def taproot(c, x, y, deep, wide, n=11, width=3.4, seed=3):
    """A main root that goes straight down, thicker at its top, with side roots."""
    rs = np.random.RandomState(seed)
    main = sh.spline([(x, y), (x + 0.02 * wide, y - 0.35 * deep), (x - 0.03 * wide, y - 0.7 * deep), (x + 0.02 * wide, y - deep)], 14)
    for k in range(n):
        u = 0.08 + 0.74 * k / max(n - 1, 1)
        q = main[int(u * (len(main) - 1))]
        m = 1 if k % 2 else -1
        a = wide / 2 * (1 - 0.55 * u) * (0.75 + 0.25 * rs.rand())
        thread(c, [q, (q[0] + m * 0.5 * a, q[1] - 0.07 * deep), (q[0] + m * a, q[1] - (0.18 + 0.08 * rs.rand()) * deep)], width * 0.30, 0.7)
    t = np.linspace(1, 0.12, len(main))[:, None] * width / 72 / 1.3
    nn = sh.normals(main)
    c.polygon(np.vstack([main + nn * t, (main - nn * t)[::-1]]), fill="white", color="ink", width=0.7)


def grains(c, spots, key, fill=PALE):
    """Grains of soil: (x, y, r) for each."""
    rs = sh.rng("p1-05", key)
    for x, y, r in spots:
        c.polygon(sh.blob(r, r * 0.88, rough=0.10, rs=rs, n=30) + [x, y], fill=fill, color="ink", width=0.7)
