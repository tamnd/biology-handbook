"""Helpers shared by the figures of L5, Chapter 5, "How to name a thing". One unit of a drawing is one inch on the page.

Each insect is drawn from above in its own box, one unit long, with its head at the top, and `put` moves, turns and scales it. A head
is drawn from the front, one unit wide.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
MID = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)
CLEAR = tint("muted", 0.93)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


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


def band(outline, y0, y1, n=14):
    """The part of a mirrored outline between the heights y1 (top) and y0, a little curved, so that it lies on the body."""
    p = np.asarray(outline, float)
    r = p[p[:, 0] >= 0]
    r = r[np.argsort(r[:, 1])]
    half = lambda y: float(np.interp(y, r[:, 1], r[:, 0]))
    ys = np.linspace(y1, y0, n)
    right = np.array([(half(y) * 0.985, y) for y in ys])
    dip = 0.018
    low = np.array([(half(y0) * 0.985 * t, y0 - dip * (1 - t * t)) for t in np.linspace(1, -1, n)])
    top = np.array([(half(y1) * 0.985 * t, y1 - dip * (1 - t * t)) for t in np.linspace(-1, 1, n)])
    return np.vstack([right, low, right[::-1] * [-1, 1], top])


def fur(c, q, outline, size=0.05, step=2, k=1.0, color="ink"):
    """Short hairs that stand out from an outline."""
    p = np.asarray(outline, float)
    mid = p.mean(axis=0)
    for i in range(0, len(p), step):
        d = p[i] - mid
        d = d / (np.hypot(*d) + 1e-9)
        turn = 0.25 * (-1) ** (i // step)
        d = np.array([d[0] - turn * d[1], d[1] + turn * d[0]])
        c.path(q([p[i] - 0.3 * size * d, p[i] + size * d]), color=color, width=0.6 * k)


# ------------------------------------------------------------------------------------------------ parts
def blade(c, q, base, tip, wide, m, k=1.0, fill=CLEAR, veins=2):
    """A clear wing from its base to its tip, on the side m."""
    a, b = np.array(base, float), np.array(tip, float)
    t = np.linspace(0, 1, 36)
    mid = a + (b - a) * t[:, None]
    p = sh.tube(mid, 0.035 + wide * np.sin(np.pi * np.clip(t, 0, 1) ** 1.35 * 0.93) ** 0.85)
    c.polygon(q(p * [m, 1]), fill=fill, color="ink", width=0.8 * k)
    n = np.array([-(b - a)[1], (b - a)[0]]) / np.hypot(*(b - a))
    for e in (0.22, -0.16)[:veins]:
        line(c, *q(np.array([a, a + (b - a) * 0.5 + n * e * wide, a + (b - a) * 0.88 + n * e * wide * 0.7]) * [m, 1]), width=0.45 * k)


def legs(c, q, k=1.0, y=0.0, wide=1.0):
    for m in (1, -1):
        for a, b, d in (((0.08, 0.26), (0.25, 0.37), (0.29, 0.50)), ((0.10, 0.16), (0.30, 0.10), (0.38, -0.02)), ((0.08, 0.08), (0.25, -0.12), (0.29, -0.34))):
            line(c, *q(np.array([a, b, d]) * [m * wide, 1] + [0, y]), width=1.2 * k)


def bent(c, q, k=1.0, s=1.0, y=0.45):
    """Two long bent feelers."""
    for m in (1, -1):
        c.path(q(np.array([(0.035, 0.0), (0.07 * s, 0.13 * s), (0.17 * s, 0.20 * s), (0.27 * s, 0.19 * s)]) * [m, 1] + [0, y]), color="ink", width=1.5 * k)


def stubs(c, q, k=1.0, y=0.475):
    for m in (1, -1):
        c.path(q(np.array([(0.022, 0.0), (0.05, 0.055)]) * [m, 1] + [0, y]), color="ink", width=1.9 * k)


# ------------------------------------------------------------------------------------------------ insects from above
FLYBODY = mirror([(0, 0.10), (0.10, 0.08), (0.145, -0.04), (0.145, -0.20), (0.10, -0.38), (0.04, -0.47), (0, -0.49)])


def hoverfly(c, q, k=1.0, wings=True, leg=True):
    """The marmalade hoverfly: one pair of wings, two large eyes that meet, stubs for feelers, double dark bands."""
    if leg:
        legs(c, q, k)
    c.polygon(q(FLYBODY), fill=SHADE, color="ink", width=0.9 * k)
    for y0, y1 in ((-0.03, 0.03), (-0.135, -0.105), (-0.215, -0.165), (-0.30, -0.275), (-0.37, -0.33)):
        c.polygon(q(band(FLYBODY, y0, y1)), fill="ink", color=None)
    if wings:
        for m in (1, -1):
            blade(c, q, (0.10, 0.20), (0.88, 0.02), 0.25, m, k)
            c.polygon(q(oval(m * 0.155, 0.085, 0.022, 0.03, n=16)), fill="white", color="ink", width=0.5 * k)
    c.polygon(q(oval(0, 0.21, 0.135, 0.13)), fill=GREY, color="ink", width=0.9 * k)
    c.polygon(q(mirror([(0, 0.115), (0.07, 0.11), (0.05, 0.075), (0, 0.065)], n=4)), fill=SHADE, color="ink", width=0.6 * k)
    stubs(c, q, k)
    for m in (1, -1):
        c.polygon(q(closed((0.0, 0.47), (0.07, 0.49), (0.155, 0.45), (0.17, 0.39), (0.11, 0.345), (0.0, 0.35), n=6) * [m, 1]), fill=RED, color="ink", width=0.8 * k)


DRONEBODY = mirror([(0, 0.10), (0.14, 0.08), (0.20, -0.05), (0.19, -0.22), (0.12, -0.38), (0.04, -0.45), (0, -0.46)])


def dronefly(c, q, k=1.0):
    """The drone fly: stout and brown, one pair of wings."""
    legs(c, q, k)
    c.polygon(q(DRONEBODY), fill=GREY, color="ink", width=0.9 * k)
    c.polygon(q(band(DRONEBODY, -0.09, 0.0)), fill=MID, color=None)
    c.polygon(q(mirror([(0, 0.07), (0.055, 0.05), (0.03, -0.12), (0, -0.14)], n=4)), fill=GREY, color=None)
    for m in (1, -1):
        blade(c, q, (0.12, 0.20), (0.82, -0.02), 0.26, m, k)
    c.polygon(q(oval(0, 0.21, 0.165, 0.14)), fill=MID, color="ink", width=0.9 * k)
    stubs(c, q, k)
    for m in (1, -1):
        c.polygon(q(closed((0.0, 0.47), (0.07, 0.49), (0.165, 0.45), (0.18, 0.39), (0.11, 0.345), (0.0, 0.35), n=6) * [m, 1]), fill=DARK, color="ink", width=0.8 * k)


WASPBODY = mirror([(0, 0.02), (0.045, 0.0), (0.15, -0.07), (0.17, -0.16), (0.13, -0.32), (0.05, -0.46), (0, -0.52)])


def wasp(c, q, k=1.0, wings=True):
    """The common wasp: two pairs of wings, a thin waist, bands."""
    legs(c, q, k)
    c.polygon(q(WASPBODY), fill=SHADE, color="ink", width=0.9 * k)
    for y0, y1 in ((-0.10, -0.055), (-0.20, -0.155), (-0.29, -0.25), (-0.37, -0.335)):
        c.polygon(q(band(WASPBODY, y0, y1)), fill="ink", color=None)
        if y0 < -0.05:
            c.polygon(q(closed((-0.028, y1 - 0.012), (0.028, y1 - 0.012), (0.0, y0 - 0.055), n=2)), fill="ink", color=None)
    if wings:
        for m in (1, -1):
            blade(c, q, (0.09, 0.13), (0.54, -0.18), 0.15, m, k, veins=1)
            blade(c, q, (0.10, 0.21), (0.86, 0.06), 0.18, m, k)
    c.polygon(q(mirror([(0, 0.345), (0.10, 0.33), (0.14, 0.23), (0.10, 0.10), (0.03, 0.03), (0, 0.02)])), fill=DARK, color="ink", width=0.9 * k)
    bent(c, q, k)
    c.polygon(q(mirror([(0, 0.475), (0.09, 0.465), (0.135, 0.41), (0.09, 0.355), (0, 0.345)])), fill=SHADE, color="ink", width=0.9 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.115, 0.42, 0.028, 0.05, n=20)), fill="ink", color=None)


BEEBODY = mirror([(0, 0.08), (0.10, 0.06), (0.155, -0.05), (0.155, -0.20), (0.11, -0.36), (0.04, -0.46), (0, -0.48)])


def honeybee(c, q, k=1.0, wings=True, hair=1.0):
    """The honey bee: two pairs of wings, thin hair, long bent feelers."""
    legs(c, q, k)
    fur(c, q, BEEBODY, 0.035 * hair, 3, k)
    c.polygon(q(BEEBODY), fill=tint("accent", 0.70), color="ink", width=0.9 * k)
    for y0, y1 in ((-0.08, -0.03), (-0.18, -0.13), (-0.28, -0.23), (-0.42, -0.33)):
        c.polygon(q(band(BEEBODY, y0, y1)), fill=DARK, color=None)
    if wings:
        for m in (1, -1):
            blade(c, q, (0.09, 0.14), (0.54, -0.16), 0.16, m, k, veins=1)
            blade(c, q, (0.10, 0.21), (0.84, 0.05), 0.20, m, k)
    top = oval(0, 0.20, 0.145, 0.135, n=44)
    fur(c, q, top, 0.05 * hair, 1, k)
    c.polygon(q(top), fill=MID, color="ink", width=0.7 * k)
    for x, y in ((-0.06, 0.25), (0.0, 0.29), (0.06, 0.25), (-0.08, 0.17), (0.0, 0.20), (0.08, 0.17), (-0.04, 0.11), (0.04, 0.11)):
        c.path(q([(x, y), (x + 0.015, y + 0.035)]), color="ink", width=0.6 * k)
    bent(c, q, k)
    c.polygon(q(mirror([(0, 0.465), (0.08, 0.455), (0.125, 0.40), (0.08, 0.345), (0, 0.335)])), fill=GREY, color="ink", width=0.9 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.108, 0.41, 0.028, 0.05, n=20)), fill="ink", color=None)


BUMBLE = mirror([(0, 0.13), (0.15, 0.10), (0.225, -0.04), (0.22, -0.22), (0.14, -0.38), (0.05, -0.45), (0, -0.46)])


def bumblebee(c, q, kind="terrestris", k=1.0, wings=True):
    """A bumblebee: round, with a thick coat. The carder bee has a ginger back, the buff-tailed one bands and a pale tail."""
    ginger = kind == "pascuorum"
    legs(c, q, k, wide=1.15)
    for m in (1, -1) if wings else ():
        blade(c, q, (0.13, 0.13), (0.54, -0.18), 0.16, m, k, veins=1)
        blade(c, q, (0.14, 0.20), (0.84, 0.03), 0.20, m, k)
    fur(c, q, BUMBLE, 0.06, 1, k)
    c.polygon(q(BUMBLE), fill=MID if ginger else DARK, color="ink", width=0.6 * k)
    if ginger:
        for y in (-0.06, -0.17, -0.28, -0.37):
            c.path(q([(-0.17, y), (0, y - 0.02), (0.17, y)]), color="ink", width=0.5 * k)
    else:
        c.polygon(q(band(BUMBLE, -0.17, -0.07)), fill=SHADE, color=None)
        c.polygon(q(band(BUMBLE, -0.445, -0.33)), fill="white", color=None)
    top = oval(0, 0.21, 0.185, 0.155, n=48)
    fur(c, q, top, 0.06, 1, k)
    c.polygon(q(top), fill=RED if ginger else DARK, color="ink", width=0.6 * k)
    if not ginger:
        p = mirror([(0, 0.365), (0.10, 0.345), (0.165, 0.28), (0, 0.255)])
        c.polygon(q(p), fill=SHADE, color=None)
    bent(c, q, k)
    c.polygon(q(mirror([(0, 0.475), (0.08, 0.465), (0.12, 0.41), (0.08, 0.36), (0, 0.35)])), fill=DARK, color="ink", width=0.9 * k)


# ------------------------------------------------------------------------------------------------ heads from the front, 1 wide
def face(c, q, kind, k=1.0):
    """The head of a bee, a wasp or a fly from the front."""
    if kind == "fly":
        c.polygon(q(mirror([(0, 0.36), (0.20, 0.35), (0.36, 0.05), (0.18, -0.34), (0, -0.40)])), fill="white", color="ink", width=1.0 * k)
        for m in (1, -1):
            c.polygon(q(closed((0.0, 0.40), (0.20, 0.45), (0.46, 0.26), (0.50, -0.02), (0.36, -0.27), (0.20, -0.20), (0.13, 0.06), (0.03, 0.22), n=6) * [m, 1]),
                      fill=RED, color="ink", width=1.0 * k)
            c.path(q(np.array([(0.03, 0.10), (0.075, 0.00), (0.11, -0.07)]) * [m, 1]), color="ink", width=3.2 * k)
            line(c, *q(np.array([(0.075, 0.00), (0.15, 0.04)]) * [m, 1]), width=0.7 * k)
        c.polygon(q(oval(0, -0.33, 0.06, 0.05, n=20)), fill=GREY, color="ink", width=0.7 * k)
        return
    p = mirror([(0, 0.40), (0.24, 0.36), (0.42, 0.12), (0.34, -0.20), (0.16, -0.40), (0, -0.44)]) if kind == "bee" else \
        mirror([(0, 0.40), (0.26, 0.37), (0.43, 0.14), (0.36, -0.16), (0.20, -0.40), (0, -0.44)])
    if kind == "bee":
        fur(c, q, p, 0.10, 2, k)
    c.polygon(q(p), fill=GREY if kind == "bee" else SHADE, color="ink", width=1.0 * k)
    for m in (1, -1):
        if kind == "bee":
            c.polygon(q(oval(m * 0.36, 0.07, 0.085, 0.22, n=30)), fill="ink", color="ink", width=0.8 * k)
        else:
            c.polygon(q(closed((0.24, 0.26), (0.38, 0.27), (0.45, 0.10), (0.41, -0.12), (0.33, -0.16), (0.34, 0.02), (0.27, 0.10), n=6) * [m, 1]), fill="ink", color="ink", width=0.8 * k)
        c.path(q(np.array([(0.07, 0.10), (0.22, 0.46), (0.42, 0.62), (0.66, 0.56)]) * [m, 1]), color="ink", width=2.0 * k)
        line(c, *q(np.array([(0.13, -0.40), (0.07, -0.50), (0.0, -0.49)]) * [m, 1]), width=1.6 * k)
    if kind == "bee":
        for x, y in ((-0.14, 0.22), (0.0, 0.25), (0.14, 0.22), (-0.17, -0.02), (0.17, -0.02), (-0.10, -0.20), (0.10, -0.20), (0, 0.0)):
            c.path(q([(x, y), (x + 0.03, y + 0.08)]), color="ink", width=0.7 * k)
    else:
        c.polygon(q(mirror([(0, 0.02), (0.10, 0.0), (0.16, -0.18), (0.10, -0.32), (0, -0.34)])), fill="white", color="ink", width=0.8 * k)
        c.path(q([(0, -0.06), (0, -0.24)]), color="ink", width=2.0 * k)


def flower(c, x, y, r, disc, n=21, k=1.0, seed=3):
    """A flower head from above: many narrow petals round a disc with small dots."""
    rng = np.random.default_rng(seed)
    for ring, (length, off) in enumerate(((1.0, 0.5), (0.95, 0.0))):
        for i in range(n):
            a = 2 * np.pi * (i + off) / n
            e = r * (length + rng.uniform(-0.05, 0.03))
            t = np.linspace(0, 1, 24)
            mid = np.stack([(disc * 0.8 + (e - disc * 0.8) * t) * np.cos(a), (disc * 0.8 + (e - disc * 0.8) * t) * np.sin(a)], axis=1) + [x, y]
            wide = r * 0.225 * np.sin(np.pi * np.clip(0.18 + 0.74 * t, 0, 1)) ** 0.55
            c.polygon(sh.tube(mid, wide), fill=FAINT if ring == 0 else "white", color="muted", width=0.7 * k)
    c.polygon(oval(x, y, disc), fill=PALE, color="ink", width=0.9 * k)
    m = int(70 * k)
    for i in range(m):
        a, e = 2.399963 * i, disc * 0.95 * np.sqrt((i + 0.5) / m)
        c.circle((x + e * np.cos(a), y + e * np.sin(a)), 0.016 * r / 1.4, fill=GREY, color=None)


def label(c, x0, x1, y0, y1, fill="white", width=0.9, color="ink", r=0.04):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill)


def curve_leaf(a, b, wide, n=30):
    """A petal from a to b, wide in the middle and pointed at both ends."""
    a, b = np.array(a, float), np.array(b, float)
    t = np.linspace(0, 1, n)
    h = 0.5 * wide * np.sin(np.pi * t**1.15) ** 0.8
    d = (b - a) / np.hypot(*(b - a))
    m = a + (b - a) * t[:, None]
    nrm = np.array([-d[1], d[0]])
    return np.vstack([m + nrm * h[:, None], (m - nrm * h[:, None])[::-1]])
