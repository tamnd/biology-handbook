"""Helpers shared by the figures of P1, Chapter 14, "Plants fight and pair up". One unit of a drawing is one inch on the page.

The same thing looks the same in each figure: a fungus is a thin plum thread, a lump on a root is a round pink body, and a wasp is small and dark. Animals and
lumps are drawn too large beside the plants, and the captions say so."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

LEAF = tint("plastid", 0.45)
PALE_LEAF = tint("plastid", 0.70)
STEM = tint("plastid", 0.30)
ROOT = tint("membrane", 0.62)
SOIL = tint("membrane", 0.84)
DARK_SOIL = tint("membrane", 0.55)
RED = tint("accent", 0.12)
PINK = tint("accent", 0.55)
THREAD = tint("protein", 0.15)
DODDER = tint("rna", 0.45)
XYLEM = tint("series1", 0.50)
PHLOEM = tint("series2", 0.50)
MEMBRANE = tint("membrane", 0.45)
CHANNEL = tint("protein", 0.55)
SAND = tint("muted", 0.80)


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


def oval(x, y, a, b=0.0, n=48, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn)


def ray(p, deg, r):
    return np.array([p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg))])


# ------------------------------------------------------------------------------------------------ leaves and stems
OVATE = [(0.0, 0.0), (0.04, 0.16), (0.18, 0.29), (0.38, 0.30), (0.62, 0.18), (0.82, 0.06), (1.0, 0.0)]
LANCE = [(0.0, 0.0), (0.12, 0.13), (0.32, 0.21), (0.55, 0.18), (0.80, 0.07), (1.0, 0.0)]


def bitten(poly, at, r):
    """The outline with a round bite of the radius r at `at`, a place on the edge."""
    p = sh.resample(np.asarray(poly, float), n=400, closed=True)
    at = np.asarray(at, float)
    gone = np.hypot(*(p - at).T) < r
    if not gone.any():
        return p
    k = int(np.argmin(gone)) if gone[0] else 0
    p, gone = np.roll(p, -k, axis=0), np.roll(gone, -k)
    i, j = int(np.argmax(gone)), len(p) - 1 - int(np.argmax(gone[::-1]))
    a, b = p[i - 1] - at, p[(j + 1) % len(p)] - at
    t0, t1 = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
    best = None
    for turn in (0, 2 * math.pi, -2 * math.pi):
        t = np.linspace(t0, t1 + turn, 24)
        q = at + r * np.stack([np.cos(t), np.sin(t)], 1)
        if sh.inside(p, q[8:16]).all():
            best = q
    return p if best is None else np.vstack([p[:i], best, p[j + 1:]])


def blade(c, half, at, deg, long, fill=LEAF, edge="plastid", width=0.8, wide=1.0, bites=(), veins=True):
    """A leaf blade with its base at `at` and its tip in the direction deg. bites = [(x, y, r)] in lengths of the blade."""
    p = sh.spline(half, 8)
    p = np.vstack([p, (p * [1, -1])[::-1][1:-1]]) * [1, wide]
    q = lambda v: sh.place(np.asarray(v, float), at, deg, long)
    for x, y, r in bites:
        p = bitten(p, (x, y), r)
    c.polygon(q(p), fill=fill, color=edge, width=width)
    if veins:
        c.path(q([(0.0, 0.0), (0.88, 0.0)]), color=edge, width=0.6)
        for u in (0.14, 0.34, 0.54) if long > 0.22 else ():
            for m in (1, -1):
                e = np.array([u + 0.15, m * 0.15 * wide * (1.1 - 0.5 * u)])
                if not any(math.hypot(e[0] - x, e[1] - y) < r + 0.03 for x, y, r in bites):
                    c.path(q([(u, 0), e]), color=edge, width=0.4)
    return q


def three(c, at, deg, long, stalk, fill=LEAF, bites=()):
    """A bean leaf of three leaflets on its stalk."""
    p = ray(at, deg, stalk)
    e = ray(p, deg, 0.30 * long)
    line(c, at, p, e, color=STEM, width=1.2)
    for m in (1, -1):
        blade(c, OVATE, p, deg + m * 78, 0.92 * long, fill=fill)
    return blade(c, OVATE, e, deg, long, fill=fill, bites=bites)


def taper(c, pts, wide, fill=ROOT, tip=0.25, color=None, width=0.6):
    p = sh.spline(pts, 12)
    c.polygon(sh.tube(p, wide * np.linspace(1, tip, len(p))), fill=fill, color=color, width=width)
    return p


# ------------------------------------------------------------------------------------------------ the chilli
def pod(c, at, deg, s, fill=RED, green=True, width=0.8):
    """A chilli fruit, s long, whose stalk ends at `at` and whose tip points in the direction deg."""
    q = lambda v: sh.place(np.asarray(v, float), at, deg, s)
    body = sh.spline([(0.16, 0.0), (0.17, 0.10), (0.30, 0.125), (0.55, 0.10), (0.80, 0.02), (1.0, -0.12), (0.80, -0.085), (0.55, -0.065), (0.30, -0.115), (0.17, -0.10)], 8, closed=True)
    c.polygon(q(body), fill=fill, color="ink", width=width)
    if green:
        c.path(q([(0.24, 0.05), (0.52, 0.035)]), color="white", width=1.0)
        c.polygon(q(sh.spline([(0.12, 0.03), (0.24, 0.11), (0.20, 0.04), (0.26, 0.0), (0.20, -0.04), (0.24, -0.105), (0.12, -0.03)], 4, closed=True)), fill=STEM, color="plastid", width=0.5)
        c.path(q([(0.0, 0.03), (0.13, 0.0)]), color=STEM, width=2.0)


def chilli_cut(c, x, y, r, seeds=True, width=1.2):
    """A chilli cut across: a thin wall, three hollow rooms, white tissue in the middle with an arm to the wall between each two rooms, and flat seeds on it."""
    t = np.linspace(0, 2 * math.pi, 180, endpoint=False)
    f = lambda k: np.stack([x + k * (1 + 0.05 * np.cos(3 * t - math.pi / 2)) * np.cos(t), y + k * (1 + 0.05 * np.cos(3 * t - math.pi / 2)) * np.sin(t)], 1)
    c.polygon(f(r), fill=RED, color="ink", width=width)
    c.polygon(f(0.89 * r), fill=SAND, color="ink", width=0.6)
    arms = [90 + 60, 90 - 60, 270]
    a = [oval(x, y, 0.36 * r)]
    for d in arms:
        a.append(sh.tube(np.array([ray((x, y), d, 0.2 * r), ray((x, y), d, 0.60 * r), ray((x, y), d, 0.93 * r)]), np.array([0.26, 0.13, 0.20]) * r))
    c.polygon(sh.union(a, 0.012, 2.5, step=0.03), fill="white", color="ink", width=0.8)
    if seeds:
        for d in (90, 210, 330):
            for o, k in ((-32, 0.60), (-2, 0.63), (28, 0.61)):
                p = ray((x, y), d + o, k * r)
                c.path([ray((x, y), d + o * 0.95, 0.33 * r), p], color="ink", width=0.7)
                c.polygon(sh.place(sh.blob(0.125 * r, 0.085 * r, rough=0), p + 0.03 * r * np.array([math.cos(math.radians(d + o)), math.sin(math.radians(d + o))]), d + o), fill=tint("rna", 0.78), color="ink", width=0.7)
    return arms


# ------------------------------------------------------------------------------------------------ animals
def hen(c, x, y, s, fruit=True):
    """A brown hen that looks to the right, s high, with its feet at (x, y); a chilli lies in its beak."""
    q = lambda v: np.array([x, y]) + s * np.asarray(v, float)
    brown, light = tint("membrane", 0.30), tint("membrane", 0.55)
    for a, b in ((0.42, 0.40), (0.54, 0.56)):
        c.path(q([(a, 0.26), (b, 0.02)]), color=tint("rna", 0.10), width=2.0)
        for d in (-0.07, 0.05, 0.10):
            c.path(q([(b, 0.02), (b + d, -0.01)]), color=tint("rna", 0.10), width=1.3)
    body = [(0.02, 0.86), (-0.05, 0.74), (-0.04, 0.60), (0.06, 0.42), (0.18, 0.28), (0.36, 0.20), (0.54, 0.21), (0.70, 0.31), (0.78, 0.47), (0.76, 0.62), (0.75, 0.74), (0.79, 0.82), (0.79, 0.91), (0.72, 0.965),
            (0.63, 0.95), (0.575, 0.86), (0.53, 0.73), (0.44, 0.62), (0.32, 0.60), (0.21, 0.67), (0.14, 0.80), (0.09, 0.88)]
    c.polygon(q(sh.spline(body, 6, closed=True)), fill=brown, color="ink", width=0.9)
    c.polygon(q(sh.spline([(0.60, 0.52), (0.54, 0.36), (0.40, 0.29), (0.22, 0.34), (0.10, 0.47), (0.26, 0.55), (0.44, 0.57)], 6, closed=True)), fill=light, color="ink", width=0.7)
    for k in range(3):
        c.spline(q([(0.17 + 0.05 * k, 0.45 - 0.035 * k), (0.32 + 0.04 * k, 0.44 - 0.04 * k), (0.47 + 0.02 * k, 0.49 - 0.05 * k)]), color="ink", width=0.5)
    c.polygon(q(sh.spline([(0.60, 0.94), (0.585, 1.03), (0.635, 1.00), (0.66, 1.06), (0.70, 1.005), (0.75, 1.045), (0.765, 0.96), (0.70, 0.975)], 5, closed=True)), fill=RED, color="ink", width=0.6)
    if fruit:
        pod(c, q((0.80, 1.00)), -72, 0.42 * s)
    c.polygon(q([(0.785, 0.905), (0.895, 0.868), (0.785, 0.84)]), fill=tint("rna", 0.35), color="ink", width=0.6)
    c.path(q([(0.79, 0.872), (0.88, 0.868)]), color="ink", width=0.5)
    c.polygon(q(oval(0.775, 0.785, 0.028, 0.050)), fill=RED, color="ink", width=0.6)
    c.circle(q((0.725, 0.895)), 0.020 * s, fill="ink", color=None)


def caterpillar(c, pts, wide, fill=tint("wall", 0.35), n=9):
    """A caterpillar along the curve pts; its head is at the last point."""
    p = sh.resample(sh.spline(pts, 12), n=n)
    c.polygon(sh.union([oval(a, b, 0.5 * wide) for a, b in p] + [sh.tube(sh.spline(pts, 12), 0.86 * wide)], 0.10 * wide, 1.5, step=0.12 * wide), fill=fill, color="ink", width=0.8)
    m = sh.normals(p)
    for k in range(1, n - 1):
        a = (p[k] + p[k + 1]) / 2
        c.path([a + 0.40 * wide * m[k], a - 0.40 * wide * m[k]], color="ink", width=0.45)
    c.polygon(oval(*p[-1], 0.47 * wide), fill=tint("membrane", 0.25), color="ink", width=0.7)
    return p


def wasp(c, at, s, deg=0.0, mirror=False, legs=True):
    """A small dark wasp from the side, s long, that looks to the right (or to the left when mirrored)."""
    q = lambda v: sh.place(np.asarray(v, float), at, deg, s, mirror=mirror)
    if legs:
        for a, b, e in ((0.18, 0.12, 0.20), (0.10, 0.0, 0.02), (0.02, -0.14, -0.22)):
            c.path(q([(a, -0.08), (b, -0.22), (e, -0.32)]), color="ink", width=0.6)
    for v in ([(0.10, 0.08), (0.0, 0.42), (-0.22, 0.56), (-0.30, 0.44), (-0.12, 0.20)], [(0.06, 0.08), (-0.18, 0.28), (-0.44, 0.32), (-0.42, 0.20), (-0.16, 0.10)]):
        c.polygon(q(sh.spline(v, 6, closed=True)), fill=tint("water", 0.85), color="ink", width=0.5)
    c.polygon(q(oval(0.10, 0.0, 0.14, 0.11)), fill="ink", color=None)
    c.path(q([(-0.02, -0.01), (-0.13, 0.0)]), color="ink", width=1.0)
    c.polygon(q(sh.spline([(-0.12, 0.02), (-0.26, 0.09), (-0.44, 0.03), (-0.58, -0.09), (-0.40, -0.09), (-0.22, -0.07)], 6, closed=True)), fill="ink", color=None)
    c.polygon(q(oval(0.31, 0.02, 0.085, 0.095)), fill="ink", color=None)
    for v in ([(0.36, 0.08), (0.48, 0.18), (0.62, 0.14)], [(0.37, 0.06), (0.50, 0.08), (0.62, 0.02)]):
        c.spline(q(v), color="ink", width=0.6)


# ------------------------------------------------------------------------------------------------ under the soil
def soil(c, x0, x1, y0, y1, fill=SOIL, key="soil", dots=60, avoid=()):
    """Soil between x0 and x1 with an uneven upper edge at y1, and grains in it."""
    rs = sh.rng("p1-14", key)
    x = np.linspace(x0, x1, 40)
    y = y1 + 0.022 * np.sin(5.1 * x + 1) + 0.014 * np.sin(11.3 * x)
    y[0] = y[-1] = y1
    c.polygon(np.vstack([np.stack([x, y], 1), [(x1, y0), (x0, y0)]]), fill=fill, color=None)
    c.path(np.stack([x, y], 1), color="membrane", width=1.0)
    for _ in range(dots):
        a, b = rs.uniform(x0 + 0.05, x1 - 0.05), rs.uniform(y0 + 0.05, y1 - 0.09)
        if not any(u0 < a < u1 and v0 < b < v1 for u0, u1, v0, v1 in avoid):
            c.polygon(sh.place(sh.blob(rs.uniform(0.012, 0.028), 0.012, 0.2, rs, n=10), (a, b), rs.uniform(0, 180)), fill=tint("membrane", 0.55), color=None)


def lump(c, x, y, r, width=0.7):
    c.polygon(sh.place(sh.blob(r, 0.92 * r, 0.05, sh.rng("lump", round(x * 100), round(y * 100))), (x, y)), fill=PINK, color="ink", width=width)
    c.arc((x, y), 0.6 * r, 100, 170, color="white", width=0.8)


def lumps_on(c, pts, spots, thick=0.04):
    """Lumps that sit on the side of the root pts. spots = [(share of the length, side, radius)]."""
    p = sh.resample(sh.spline(pts, 12), n=200)
    m = sh.normals(p)
    for t, side, r in spots:
        i = int(t * 199)
        lump(c, *(p[i] + side * (0.5 * thick + 0.75 * r) * m[i]), r)


def thread(c, pts, key="t", width=0.8, wander=0.02, color=THREAD, sides=0, long=0.16):
    """A fungus thread along the curve pts, with `sides` side threads."""
    rs = sh.rng("p1-14-thread", key)
    p = sh.resample(sh.spline(pts, 8), n=max(int(sh.length(pts) / 0.06), 5))
    m = sh.normals(p)
    p = p + m * (wander * rs.normal(size=len(p)))[:, None] * np.r_[0, np.ones(len(p) - 2), 0][:, None]
    p = sh.spline(p, 4)
    c.path(p, color=color, width=width)
    for k in range(sides):
        i = int((0.25 + 0.65 * (k + 0.5) / sides) * len(p))
        t = p[min(i + 3, len(p) - 1)] - p[i]
        d = math.degrees(math.atan2(t[1], t[0])) + (1 if k % 2 else -1) * rs.uniform(30, 60)
        s = long * rs.uniform(0.7, 1.2)
        c.spline([p[i], ray(p[i], d, 0.5 * s), ray(p[i], d + rs.uniform(-30, 30), s)], color=color, width=0.8 * width, cap="round")
    return p


def spore(c, x, y, r=0.045):
    c.circle((x, y), r, fill=tint("protein", 0.60), color=THREAD, width=0.9)


# ------------------------------------------------------------------------------------------------ nerve and substance
def capsaicin(c, x, y, s, deg=0.0, fill=RED):
    """A sign for one capsaicin molecule: a head with a long tail."""
    q = lambda v: sh.place(np.asarray(v, float), (x, y), deg, s)
    c.spline(q([(0.0, 0.0), (0.45, 0.13), (0.75, -0.10), (1.1, 0.04)]), color=fill, width=1.8, cap="round")
    c.polygon(q(0.32 * np.array([ray((0, 0), 60 * k, 1) for k in range(6)])), fill=fill, color="ink", width=0.6)


def skin(c, x0, x1, y, thick, gap=None, fill=MEMBRANE):
    """A cell membrane from x0 to x1 with two rows of heads; gap = (a, b) leaves a place for a channel."""
    parts = [(x0, x1)] if gap is None else [(x0, gap[0]), (gap[1], x1)]
    for a, b in parts:
        c.polygon([(a, y - thick / 2), (b, y - thick / 2), (b, y + thick / 2), (a, y + thick / 2)], fill=tint("membrane", 0.75), color=None)
        for m in (1, -1):
            c.path([(a, y + m * thick / 2), (b, y + m * thick / 2)], color=MEMBRANE, width=2.2)


def channel(c, x, y, s, open_=True, pocket=True, fill=CHANNEL):
    """A channel in a membrane, cut along: two halves with a way between them. pocket = a notch on the right side, where capsaicin fits."""
    g = 0.16 if open_ else 0.015
    for m in (-1, 1):
        half = [(g, 0.62), (0.42, 0.66), (0.58, 0.44), (0.52, 0.10), (0.56, -0.30), (0.44, -0.62), (g, -0.58), (g if open_ else 0.0, 0.0)]
        if m == 1 and pocket:
            half = [(g, 0.62), (0.42, 0.66), (0.58, 0.46), (0.55, 0.26), (0.34, 0.20), (0.34, -0.10), (0.56, -0.16), (0.56, -0.34), (0.44, -0.62), (g, -0.58), (g if open_ else 0.0, 0.0)]
        p = np.array(half) * [m, 1] * s + [x, y]
        c.polygon(p, fill=fill, color="protein", width=1.0)


def ion(c, x, y, r=0.035):
    c.circle((x, y), r, fill=tint("water", 0.25), color="ink", width=0.5)


def enzyme(c, x, y, r, deg=180.0, mouth=38):
    """An enzyme as a round body with a wedge cut out, which opens in the direction deg."""
    t = np.radians(np.linspace(deg + mouth, deg + 360 - mouth, 40))
    c.polygon(np.vstack([[(x, y)], np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1)]), fill=CHANNEL, color="protein", width=1.0)


def hexagon(c, x, y, r, fill="white"):
    c.polygon([ray((x, y), 60 * k + 30, r) for k in range(6)], fill=fill, color="ink", width=0.9)


def oil(c, x, y, r):
    c.circle((x, y), r, fill=RED, color="ink", width=0.7)


def parent(c, x, y, r, deg=0.0):
    """The parent substance of mustard oil: a dot that is joined to its sugar, a small hexagon."""
    q = ray((x, y), deg, 2.4 * r)
    c.path([(x, y), q], color="ink", width=1.1)
    hexagon(c, *q, 1.1 * r)
    oil(c, x, y, r)


def net(c, x, y, r, seed, depth=5, deg=90.0, spread=30.0, width=0.9, inside=None):
    """A fine bush: a thread that forks again and again from (x, y)."""
    rs = sh.rng("p1-14-bush", seed)

    def grow(p, d, s, k):
        q = ray(p, d, s)
        if inside is not None and not sh.inside(inside, np.array([q]))[0]:
            return
        c.path([p, q], color=THREAD, width=max(0.45, width * (0.55 + 0.09 * k)))
        if k:
            for m in (1, -1):
                grow(q, d + m * spread * rs.uniform(0.7, 1.3), s * rs.uniform(0.70, 0.86), k - 1)

    grow(np.array([x, y], float), deg, r, depth)


def cells(c, xs, y0, y1, fill="white", gap=0.05, r=0.05, width=0.8, color="ink"):
    """A row of cells whose walls stand at the places xs, with a gap between neighbours."""
    for a, b in zip(xs, xs[1:]):
        c.rounded_rect(a + gap / 2, y0 + gap / 2, b - gap / 2, y1 - gap / 2, r, fill=fill, color=color, width=width)


def coil(c, x, y0, y1, turns, wide, thick, stem, back):
    """A string of dodder round an upright stem at x. Call it once with back=True before the stem is drawn and once with back=False after it."""
    n = 60 * turns
    t = np.linspace(0, 2 * math.pi * turns, n)
    p = np.stack([x - wide * np.cos(t), y0 + (y1 - y0) * t / t[-1]], 1)
    for k in range(turns):
        a, b = 60 * k, 60 * k + 30
        q = p[max(a - 2, 0):b + 2] if not back else p[b - 1:min(b + 31, n)]
        c.polygon(sh.tube(q, thick), fill=DODDER, color="ink", width=0.7)
        if not back:
            for i in (9, 15, 21):
                e = p[a + i] - (0, 0.52 * thick)
                c.polygon(oval(*e, 0.62 * thick, 0.40 * thick), fill=tint("rna", 0.15), color="ink", width=0.6)
