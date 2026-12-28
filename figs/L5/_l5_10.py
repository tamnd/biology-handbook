"""Helpers shared by the figures of L5, Chapter 10, "Fungi, lichens and mosses". One unit of a drawing is one inch on the page.

A moss stem and a mushroom are drawn in their own box, one unit high with the foot at (0, 0), and `put` moves, turns and scales them.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
MID = tint("ink", 0.62)
SOFT = tint("ink", 0.78)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
CLEAR = tint("muted", 0.94)
SHADE = tint("accent", 0.82)
ROSE = tint("accent", 0.62)
RED = tint("accent", 0.35)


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


def label(c, x0, x1, y0, y1, fill="white", width=0.9, color="ink", r=0.04):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill)


# ------------------------------------------------------------------------------------------------ moss
def leaf(a, b, wide, curl=0.0, n=22):
    """A leaf from a to b, widest near its base and pointed at the tip; curl bends it to the side."""
    a, b = np.array(a, float), np.array(b, float)
    t = np.linspace(0, 1, n)
    d = b - a
    nrm = np.array([-d[1], d[0]])
    m = a + d * t[:, None] + nrm * (curl * np.sin(np.pi * t))[:, None]
    h = 0.5 * wide * np.sin(np.pi * t**0.62) ** 0.9
    u = nrm / np.hypot(*nrm)
    return np.vstack([m + u * h[:, None], (m - u * h[:, None])[::-1]])


def moss(c, q, open=1.0, fill=GREY, k=1.0, pairs=7, capsule=False, long=0.36):
    """One moss stem with leaves. open = 0: folded against the stem; open = 1: spread out."""
    if capsule:
        line(c, *q(np.array([(0, 0.95), (0.03, 1.15), (0.02, 1.36)])), color="accent", width=1.3 * k)
        c.polygon(q(closed((-0.03, 1.34), (-0.055, 1.44), (-0.03, 1.55), (0.02, 1.62), (0.065, 1.55), (0.09, 1.44), (0.06, 1.34), n=5)), fill=ROSE, color="ink", width=0.8 * k)
        c.path(q(np.array([(-0.035, 1.535), (0.07, 1.535)])), color="ink", width=0.7 * k)
    line(c, *q(np.array([(0, 0), (0.01, 0.5), (0, 0.96)])), width=2.0 * k)
    for i in range(pairs):
        y = 0.10 + 0.80 * i / (pairs - 1)
        size = long * (0.80 + 0.5 * np.sin(np.pi * (0.15 + 0.6 * i / (pairs - 1))) - 0.25)
        for m in (1, -1):
            yy = y + (0.035 if m > 0 else 0.0)
            a = np.radians(8 + 5 * (i % 2) + open * (52 - 4 * i))
            wide = 0.035 + 0.075 * open
            tip = np.array([m * size * np.sin(a), yy + size * np.cos(a)])
            p = leaf((0, yy), tip, wide, curl=(0.16 if i % 2 else -0.10) * (1 - open) * m + 0.10 * open * -m)
            c.polygon(q(p), fill=fill, color="ink", width=0.6 * k)
    c.polygon(q(leaf((0, 0.88), (0, 1.10), 0.04 + 0.05 * open)), fill=fill, color="ink", width=0.6 * k)


def cushion(c, x, y, a, b, seed=1, k=1.0, stalks=6, tufts=170):
    """A moss cushion from the side: a dome of short tufts, with a few capsules on stalks."""
    rng = np.random.default_rng(seed)
    for i in range(stalks):
        t = np.radians(38 + 104 * (i + 0.5) / stalks + rng.uniform(-5, 5))
        p = np.array([x + 0.85 * a * np.cos(t), y + 0.9 * b * np.sin(t)])
        e = p + np.array([0.07 * np.cos(t) * a, 0.30 * b + rng.uniform(0.0, 0.14) * b + 0.10])
        line(c, p, (p + e) / 2 + [0.01, 0.0], e, color="accent", width=0.9 * k)
        c.polygon(oval(e[0], e[1] + 0.03, 0.022, 0.042, n=16), fill=ROSE, color="ink", width=0.5 * k)
    t = np.linspace(0, np.pi, 40)
    c.polygon(np.stack([x + a * np.cos(t), y + b * np.sin(t) ** 0.8], axis=1), fill=GREY, color="ink", width=0.7 * k)
    for i in range(tufts):
        r, t = np.sqrt((i + 0.5) / tufts), np.pi * ((i * 0.618034) % 1)
        px, py = x + a * r * np.cos(t), y + b * r * np.sin(t) ** 0.8
        d = np.array([np.cos(t) * 0.6, 0.55 + 0.45 * np.sin(t)])
        s = 0.055 * (0.8 + 0.5 * rng.random())
        for turn in (-0.5, 0, 0.5):
            e = np.array([d[0] * np.cos(turn) - d[1] * np.sin(turn), d[0] * np.sin(turn) + d[1] * np.cos(turn)]) * s
            c.path([(px, py), (px + e[0], py + e[1])], color=DARK if i % 3 else "ink", width=0.6 * k)


# ------------------------------------------------------------------------------------------------ lichen
def rosette(c, x, y, r, seed=1, lobes=15, cups=9, k=1.0, fill=ROSE, rim=RED):
    """A leaf lichen from above: a plate with a lobed edge, wrinkles between the lobes, and cups near the middle."""
    rng = np.random.default_rng(seed)
    n = lobes * 12
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    phase = lobes * t + 0.7 * np.sin(2 * t + seed)
    wave = np.abs(np.cos(phase / 2)) ** 0.6
    size = 1 + 0.07 * np.sin(3 * t + seed) + 0.05 * np.sin(5 * t)
    e = r * size * (0.80 + 0.20 * wave)
    c.polygon(np.stack([x + e * np.cos(t), y + e * np.sin(t)], axis=1), fill=fill, color="ink", width=0.9 * k)
    dips = [i for i in range(n) if wave[i] < wave[i - 1] and wave[i] <= wave[(i + 1) % n]]
    for j, i in enumerate(dips):
        a, z = t[i], e[i]
        deep = 0.62 if j % 2 else 0.48
        line(c, (x + z * np.cos(a), y + z * np.sin(a)), (x + z * 0.8 * np.cos(a + 0.05), y + z * 0.8 * np.sin(a + 0.05)),
             (x + z * deep * np.cos(a - 0.03), y + z * deep * np.sin(a - 0.03)), width=0.6 * k)
    for i in range(cups):
        a, z = 2.399963 * i + seed, 0.47 * r * np.sqrt((i + 0.4) / max(cups, 1))
        b = r * rng.uniform(0.055, 0.085)
        c.circle((x + z * np.cos(a), y + z * np.sin(a)), b, fill=fill, color="ink", width=0.6 * k)
        c.circle((x + z * np.cos(a), y + z * np.sin(a)), b * 0.62, fill=rim, color=None)


# ------------------------------------------------------------------------------------------------ mushrooms
CAP = [(-0.50, 0.70), (-0.47, 0.82), (-0.30, 0.96), (0, 1.02), (0.30, 0.96), (0.47, 0.82), (0.50, 0.70)]


def mushroom(c, q, k=1.0, fill=MID, stem="white", ring=False, wide=0.13, seen=0.09, gills=18, flat=1.0):
    """A mushroom from the side and a little from below: the cap, the gills in a narrow ellipse, the stem."""
    top = sh.spline(CAP, 8) * [1, 1]
    top[:, 1] = 0.70 + (top[:, 1] - 0.70) * flat
    t = np.linspace(0, -np.pi, 30)
    low = np.stack([0.50 * np.cos(t), 0.70 + seen * np.sin(t)], axis=1)
    c.polygon(q(np.vstack([top, low[1:-1]])), fill=fill, color="ink", width=1.0 * k)
    t = np.linspace(0, 2 * np.pi, 50)
    c.polygon(q(np.stack([0.485 * np.cos(t), 0.70 + seen * 0.95 * np.sin(t)], axis=1)), fill=FAINT, color="ink", width=0.7 * k)
    for i in range(gills):
        a = 2 * np.pi * (i + 0.5) / gills
        c.path(q(np.array([(wide * 0.5 * np.cos(a), 0.70 + 0.2 * seen * np.sin(a)), (0.47 * np.cos(a), 0.70 + 0.9 * seen * np.sin(a))])), color="ink", width=0.5 * k)
    c.polygon(q(np.array([(-wide / 2, 0.69), (-wide * 0.48, 0.40), (-wide * 0.62, 0.0), (wide * 0.62, 0.0), (wide * 0.48, 0.40), (wide / 2, 0.69)])), fill=stem, color="ink", width=0.9 * k)
    if ring:
        c.polygon(q(closed((-0.07, 0.54), (0, 0.555), (0.07, 0.54), (0.135, 0.44), (0.07, 0.455), (0, 0.44), (-0.07, 0.455), (-0.135, 0.44), n=5)), fill="white", color="ink", width=0.9 * k)


def lens(c, x, y, r, angle=-40.0, k=1.0):
    a = np.radians(angle)
    d = np.array([np.cos(a), np.sin(a)])
    c.path([np.array([x, y]) + d * r, np.array([x, y]) + d * r * 2.3], color="ink", width=5.0 * k)
    c.circle((x, y), r, fill="white", color="ink", width=2.4 * k)
