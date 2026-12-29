"""Helpers of the figures of M2, Chapter 13, "Nitrogen in and out". One unit of a drawing is one inch on the page.

Nitrogen has one mark in the whole chapter: a disc in the colour of nitrogen of the map (series4). It is full, or striped
where the text parts the nitrogen of aspartate from the nitrogen of ammonium. A carbon skeleton is a grey bar with one
dot for each carbon atom. The map and the shapes of the carriers come from `_m2_map.py`."""

import math

import numpy as np
from _m2_map import inch  # noqa: F401
from bhb.figlib import BACK, tint
from bhb.figlib.bio import shape as sh

GREY, PALE, LINE = "#B3B9C2", "#F4F5F7", 1.0
N = "series4"
MATRIX = "#E9ECF1"
WATER = "water"


# ------------------------------------------------------------------------------------------------ words, boxes, arrows
def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the first|the second". The key in the Vietnamese map has two
    backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def bend(c, p, q, up=0.2, **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    kw.setdefault("arrow", "->")
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, **kw)


def turn(c, x, y, r, a0, a1, **kw):
    """A bent arrow on a circle, from the angle a0 to a1 in degrees."""
    t = np.radians(np.linspace(a0, a1, 30))
    kw.setdefault("arrow", "->")
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), **kw)


def both(c, p, q, gap=0.035, color="ink", width=1.0):
    """Two arrows side by side, one each way: a step near equilibrium."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.hypot(*(q - p)) * gap
    c.path([p + n, q + n], arrow="->", color=color, width=width)
    c.path([q - n, p - n], arrow="->", color=color, width=width)


# ------------------------------------------------------------------------------------------------ atoms and bars
def nitro(c, p, striped=False, r=0.085, letter=False):
    """A nitrogen atom: a full disc, or a striped one."""
    x, y = p
    c.circle((x, y), r, n=40, fill="white" if striped else N, color=N, width=1.0, layer=6)
    if striped:
        for k in (-0.55, 0.0, 0.55):
            h = math.sqrt(1 - k * k) * 0.93
            u, v = np.array([0.7071, 0.7071]), np.array([-0.7071, 0.7071])
            c.path([np.array([x, y]) + r * (k * v - h * u), np.array([x, y]) + r * (k * v + h * u)], color=N, width=1.3, layer=6)
    elif letter:
        c.label(p, r"\smash{\mathrm{N}}\vphantom{N}", pos="center", color="white")


def bar(c, x, y, n, discs=0, step=0.105, r=0.062, fill="#D5D9DF", color="#6B7480", striped=False, nr=0.085, letter=False):
    """A carbon skeleton of n carbon atoms that begins at x; nitrogen atoms hang on its right end. Gives back the points
    of the left end, of the right end and of the discs."""
    x1 = x + (n - 1) * step
    c.rounded_rect(x - r, y - r, x1 + r, y + r, r * 0.98, fill=fill, color=color, width=0.9, layer=4)
    for k in range(n):
        c.circle((x + k * step, y), 0.017, n=12, fill=color, color=color, width=0.2, layer=5)
    at = []
    for k in range(discs):
        p = (x1 + r + nr * (1 + 2.1 * k), y)
        nitro(c, p, striped, nr, letter)
        at.append(p)
    return (x - r, y), ((at[-1][0] + nr) if at else (x1 + r), y), at


def _bond(c, p, q, two=False):
    p, q = np.asarray(p, float), np.asarray(q, float)
    if two:
        n = np.array([-(q - p)[1], (q - p)[0]]) / np.hypot(*(q - p)) * 0.022
        c.segment(p + n, q + n, width=0.9, layer=3)
        c.segment(p - n, q - n, width=0.9, layer=3)
    else:
        c.segment(p, q, width=1.0, layer=3)


def _oxygen(c, p):
    c.circle(p, 0.075, n=32, fill="white", color="white", width=0.2, layer=5)
    c.label(p, r"\smash{\mathrm{O}}\vphantom{N}", pos="center")


def ammonium(c, x, y, b=0.2, letter=True):
    """The ammonium ion with four hydrogen atoms."""
    for a in (45, 135, 225, 315):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        _bond(c, (x, y), np.array([x, y]) + b * 0.78 * d)
        c.label(np.array([x, y]) + b * 1.22 * d, r"\smash{\mathrm{H}}\vphantom{N}", pos="center")
    nitro(c, (x, y), r=0.095, letter=letter)
    c.label((x + 0.33, y + 0.02), "+", pos="center")


def urea(c, x, y, b=0.25, second=False, letter=True):
    """Urea: one carbon atom, one oxygen, two nitrogen atoms. second=True makes the right one striped."""
    o, left, right = (x, y + b), (x - b * 0.87, y - b * 0.5), (x + b * 0.87, y - b * 0.5)
    _bond(c, (x, y), o, True)
    _bond(c, (x, y), left)
    _bond(c, (x, y), right)
    _oxygen(c, o)
    nitro(c, left, r=0.095, letter=letter)
    nitro(c, right, second, r=0.095, letter=letter)
    c.circle((x, y), 0.02, n=12, fill="ink", color="ink", width=0.2, layer=5)


def uric(c, x, y, b=0.24, letter=True):
    """Uric acid: a ring of six and a ring of five, joined, with four nitrogen atoms and three oxygen atoms."""
    six = {k: np.array([x + b * math.cos(math.radians(a)), y + b * math.sin(math.radians(a))])
           for k, a in zip(("C6", "N1", "C2", "N3", "C4", "C5"), (90, 150, 210, 270, 330, 30), strict=True)}
    m = np.array([x + b * 0.866 + b * 0.688, y])
    k5 = b * 0.8507
    five = {k: m + k5 * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for k, a in (("N7", 72), ("C8", 0), ("N9", -72))}
    a = {**six, **five}
    for p, q, two in (("C6", "N1", 0), ("N1", "C2", 0), ("C2", "N3", 0), ("N3", "C4", 0), ("C4", "C5", 1), ("C5", "C6", 0),
                      ("C5", "N7", 0), ("N7", "C8", 0), ("C8", "N9", 0), ("N9", "C4", 0)):
        _bond(c, a[p], a[q], bool(two))
    mid = np.array([x, y])
    for k, o in (("C6", mid), ("C2", mid), ("C8", m)):
        d = (a[k] - o) / np.hypot(*(a[k] - o))
        _bond(c, a[k], a[k] + d * b * 0.95, True)
        _oxygen(c, a[k] + d * b * 0.98)
    for k in ("N1", "N3", "N7", "N9"):
        nitro(c, a[k], r=0.09, letter=letter)


# ------------------------------------------------------------------------------------------------ animals
def _limb(pts, wide, n=10):
    p = np.array(pts, float)
    w = np.interp(np.linspace(0, len(p) - 1, (len(p) - 1) * n + 1), np.arange(len(p)), np.asarray(wide, float))
    return sh.tube(sh.spline(p, n=n), w)


def _area(c, pts, at, s, mirror, fill, edge, width=0.9, layer=4):
    c.path(sh.place(pts, at, 0, s, mirror), closed=True, fill=fill, color=edge, width=width, layer=layer)


def bird(c, at, s=1.0, mirror=False):
    """A bird that stands, seen from the side; it looks to the right. About 1.2 s long; its feet are at `at`."""
    body = sh.spline([(0.50, 0.92), (0.41, 0.98), (0.30, 0.96), (0.22, 0.87), (0.17, 0.75), (0.05, 0.66), (-0.14, 0.55), (-0.32, 0.40),
                      (-0.36, 0.31), (-0.20, 0.25), (0.0, 0.21), (0.18, 0.25), (0.33, 0.37), (0.42, 0.53), (0.46, 0.68), (0.51, 0.80)][::-1], 8, True)
    tail = np.array([(-0.24, 0.50), (-0.68, 0.24), (-0.64, 0.15), (-0.20, 0.27)])[::-1]
    beak = np.array([(0.47, 0.92), (0.66, 0.84), (0.49, 0.81)])[::-1]
    wing = sh.spline([(0.24, 0.62), (0.08, 0.60), (-0.14, 0.45), (-0.42, 0.24), (-0.16, 0.30), (0.08, 0.34), (0.24, 0.46)], 8, True)
    for x in (0.02, 0.13):
        c.path(sh.place([(x, 0.26), (x + 0.03, 0.0)], at, 0, s, mirror), color="#8A5A2B", width=1.5, layer=3)
        c.path(sh.place([(x - 0.07, 0.0), (x + 0.13, 0.0)], at, 0, s, mirror), color="#8A5A2B", width=1.5, layer=3)
    _area(c, tail, at, s, mirror, "#4C535D", "#2F353D")
    _area(c, beak, at, s, mirror, "#C98A2E", "#8A5A2B")
    _area(c, body, at, s, mirror, "#7C8794", "#2F353D")
    _area(c, wing, at, s, mirror, "#4C535D", "#2F353D", 0.7)
    c.circle(sh.place([(0.39, 0.89)], at, 0, s, mirror)[0], 0.025 * max(s, 0.6), n=16, fill="ink", color="white", width=0.6, layer=6)


def hen(c, at, s=1.0, mirror=False):
    """A hen from the side; it looks to the right. About 1.1 s long; its feet are at `at`."""
    body = sh.spline([(0.43, 0.98), (0.33, 1.02), (0.24, 0.96), (0.20, 0.82), (0.10, 0.68), (-0.08, 0.62), (-0.24, 0.70), (-0.38, 0.92),
                      (-0.52, 0.94), (-0.56, 0.74), (-0.48, 0.48), (-0.30, 0.28), (-0.05, 0.20), (0.18, 0.24), (0.36, 0.40), (0.43, 0.60),
                      (0.42, 0.78), (0.46, 0.90)][::-1], 8, True)
    comb = sh.spline([(0.23, 0.99), (0.21, 1.09), (0.27, 1.06), (0.30, 1.13), (0.34, 1.07), (0.40, 1.12), (0.41, 1.02), (0.33, 0.98)][::-1], 6, True)
    lobe = sh.spline([(0.41, 0.88), (0.46, 0.80), (0.42, 0.74), (0.37, 0.81)][::-1], 6, True)
    beak = np.array([(0.43, 0.97), (0.57, 0.91), (0.44, 0.88)])[::-1]
    wing = sh.spline([(0.16, 0.58), (-0.06, 0.54), (-0.34, 0.60), (-0.24, 0.40), (-0.02, 0.32), (0.14, 0.42)], 8, True)
    for x in (-0.06, 0.09):
        c.path(sh.place([(x, 0.26), (x + 0.02, 0.0)], at, 0, s, mirror), color="#B9812A", width=1.5, layer=3)
        c.path(sh.place([(x - 0.07, 0.0), (x + 0.13, 0.0)], at, 0, s, mirror), color="#B9812A", width=1.5, layer=3)
    _area(c, comb, at, s, mirror, "#B5423A", "#7F2B25", 0.7)
    _area(c, beak, at, s, mirror, "#D79A35", "#8A5A2B", 0.7)
    _area(c, body, at, s, mirror, "#E9D9BF", "#8A6B45")
    _area(c, lobe, at, s, mirror, "#B5423A", "#7F2B25", 0.6, 5)
    _area(c, wing, at, s, mirror, "#CDB48E", "#8A6B45", 0.7)
    c.circle(sh.place([(0.35, 0.94)], at, 0, s, mirror)[0], 0.02 * max(s, 0.7), n=16, fill="ink", color="ink", width=0.3, layer=6)


def dog(c, at, s=1.0, mirror=False, lifts=False):
    """A dog from the side; it looks to the right. About 1.3 s long; its feet are at `at`. lifts: it lifts a hind leg."""
    trunk = sh.spline([(0.42, 0.80), (0.20, 0.72), (-0.08, 0.71), (-0.34, 0.72), (-0.47, 0.64), (-0.48, 0.50), (-0.36, 0.44), (-0.12, 0.44),
                       (0.12, 0.38), (0.34, 0.37), (0.46, 0.48), (0.50, 0.66)][::-1], 8, True)
    neck = _limb([(0.38, 0.62), (0.50, 0.80), (0.58, 0.93)], [0.30, 0.25, 0.22])
    head = _limb([(0.55, 0.96), (0.67, 0.95), (0.80, 0.90), (0.90, 0.87)], [0.22, 0.21, 0.13, 0.10])
    tail = _limb([(-0.44, 0.65), (-0.60, 0.74), (-0.66, 0.90), (-0.62, 1.02)], [0.10, 0.08, 0.06, 0.03])
    fore = _limb([(0.36, 0.50), (0.37, 0.27), (0.36, 0.06), (0.42, 0.025)], [0.17, 0.09, 0.07, 0.05])
    hind = _limb([(-0.34, 0.54), (-0.32, 0.34), (-0.41, 0.20), (-0.37, 0.05), (-0.31, 0.025)], [0.26, 0.14, 0.075, 0.065, 0.05])
    far_fore = _limb([(0.25, 0.46), (0.23, 0.25), (0.23, 0.06), (0.28, 0.025)], [0.13, 0.08, 0.06, 0.05])
    if lifts:
        far = _limb([(-0.36, 0.54), (-0.54, 0.50), (-0.70, 0.56), (-0.80, 0.46), (-0.86, 0.45)], [0.22, 0.13, 0.08, 0.06, 0.05])
    else:
        far = _limb([(-0.24, 0.50), (-0.20, 0.32), (-0.27, 0.19), (-0.23, 0.05), (-0.17, 0.025)], [0.2, 0.12, 0.07, 0.06, 0.05])
    whole = sh.union([trunk, neck, head, tail, fore, hind], 0.006, 0.02, step=0.018)
    ear = sh.spline([(0.55, 1.03), (0.47, 0.98), (0.46, 0.82), (0.53, 0.79), (0.59, 0.92)], 8, True)
    coat, dark, edge = "#C79A68", "#A97E50", "#6E4D2B"
    _area(c, far_fore, at, s, mirror, dark, edge, 0.7, 3)
    _area(c, far, at, s, mirror, dark if not lifts else coat, edge, 0.7, 3)
    _area(c, whole, at, s, mirror, coat, edge)
    _area(c, ear, at, s, mirror, "#8A6239", edge, 0.7, 5)
    nose, eye = sh.place([(0.945, 0.885), (0.69, 0.975)], at, 0, s, mirror)
    c.circle(nose, 0.032 * s, n=16, fill="ink", color="ink", width=0.3, layer=6)
    c.circle(eye, 0.02 * s, n=16, fill="ink", color="ink", width=0.3, layer=6)


def goldfish(c, at, s=1.0, mirror=False):
    """A goldfish from the side; it looks to the right. About 1.1 s long; its middle is at `at`."""
    body = sh.spline([(0.46, 0.0), (0.38, 0.13), (0.20, 0.23), (-0.04, 0.23), (-0.24, 0.12), (-0.36, 0.05), (-0.36, -0.05), (-0.24, -0.12),
                      (-0.02, -0.23), (0.20, -0.22), (0.38, -0.13)], 8, True)
    tail = sh.spline([(-0.33, 0.05), (-0.48, 0.19), (-0.70, 0.27), (-0.62, 0.10), (-0.54, 0.0), (-0.64, -0.11), (-0.70, -0.27), (-0.48, -0.18), (-0.33, -0.05)], 8, True)
    back = sh.spline([(0.16, 0.22), (0.06, 0.38), (-0.10, 0.35), (-0.24, 0.26), (-0.26, 0.11), (-0.04, 0.2)], 8, True)
    belly = sh.spline([(0.08, -0.20), (0.0, -0.36), (-0.09, -0.34), (-0.06, -0.20)][::-1], 8, True)
    vent = sh.spline([(-0.16, -0.15), (-0.27, -0.29), (-0.34, -0.24), (-0.28, -0.09)][::-1], 8, True)
    side = sh.spline([(0.15, -0.03), (0.02, -0.15), (-0.05, -0.10), (0.04, -0.01)], 8, True)
    skin, fin, edge = "#E79A45", "#F0B878", "#A2571B"
    for f in (tail, back, belly, vent):
        _area(c, f, at, s, mirror, fin, edge, 0.7, 3)
    _area(c, body, at, s, mirror, skin, edge)
    _area(c, side, at, s, mirror, fin, edge, 0.6, 5)
    gill = sh.spline([(0.20, 0.14), (0.155, 0.0), (0.19, -0.14)], 8)
    c.path(sh.place(gill, at, 0, s, mirror), color=edge, width=0.9, layer=5)
    c.circle(sh.place([(0.32, 0.05)], at, 0, s, mirror)[0], 0.028 * max(s, 0.6), n=20, fill="ink", color="white", width=0.7, layer=6)


def drop(c, x, y, r=0.1, **kw):
    """A drop of water; y is the middle of its round part."""
    t = np.radians(np.linspace(-215, 35, 28))
    pts = [(x + r * math.cos(a), y + r * math.sin(a)) for a in t] + [(x + 0.28 * r, y + 1.25 * r), (x, y + 2.0 * r), (x - 0.28 * r, y + 1.25 * r)]
    c.path(pts, closed=True, fill=tint(WATER, 0.55), color=WATER, width=1.0, **kw)


def heap(c, x, y, w=0.4, h=0.13):
    """A small white heap of solid uric acid that lies on the line y."""
    t = np.linspace(0, math.pi, 24)
    top = [(x + w / 2 * math.cos(a), y + h * math.sin(a) ** 1.3) for a in t]
    c.path(top, closed=True, fill="white", color="muted", width=1.0, layer=5)
    for u, v in ((-0.25, 0.25), (-0.1, 0.55), (0.04, 0.3), (0.13, 0.62), (0.26, 0.24)):
        c.circle((x + u * w, y + v * h), 0.012, n=10, fill="muted", color="muted", width=0.2, layer=6)


# ------------------------------------------------------------------------------------------------ the carrier of the ring
def carbon(c, p, r=0.085, letter=True):
    """The carbon atom that comes from bicarbonate."""
    c.circle(p, r, n=36, fill="white", color="ink", width=1.0, layer=6)
    if letter:
        c.label(p, r"\smash{\mathrm{C}}\vphantom{N}", pos="center")


def phosphate(c, p, r=0.07):
    c.circle(p, r, n=32, fill=tint("energy", 0.8), color="energy", width=0.9, layer=6)
    c.label(p, r"\smash{\mathrm{P}}\vphantom{N}", pos="center", size="footnotesize")


def ornithine(c, x, y, load=0, step=0.105, r=0.085, letter=True):
    """The grey bar of ornithine that begins at x. load=1 hangs the carbon atom and the first nitrogen on it (citrulline),
    load=2 also the striped nitrogen (arginine). Gives back the points of the carbon and of the two nitrogen atoms."""
    _, end, _ = bar(c, x, y, 5, step=step)
    p = (end[0] + r, y)
    first, second = (p[0], y + 2 * r), (p[0] + 2 * r, y)
    if load:
        carbon(c, p, r, letter)
        nitro(c, first, r=r)
    if load > 1:
        nitro(c, second, True, r)
    return p, first, second
