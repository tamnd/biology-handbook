"""Shared helpers for the figures of E4, Chapter 2, How a body becomes a fossil. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. One colour keeps one meaning in the chapter: the rust accent marks the part
that lasts (a leaf film, a jaw, a cast). Clay is grey, water blue, flesh a light brown. A dashed outline is restored."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
LINE = 0.165
GREY = tint("ink", 0.42)
CLAY = tint("muted", 0.72)
CLAY2 = tint("muted", 0.60)
CLAY3 = tint("muted", 0.84)
SEA = tint("water", 0.84)
DARKSEA = tint("water", 0.55)
SKIN = tint("membrane", 0.70)
PALE = tint("membrane", 0.88)
LAST = tint("accent", 0.45)
LAST2 = tint("accent", 0.72)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6, color="ink"):
    c.path(list(pts), color=color, width=width)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=10, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def box(c, x0, y0, x1, y1, fill, color=None, width=0.6):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def bone(c, p, q, wide, color=LAST, width=0.6, end=1.35):
    """A bone from p to q that is a little thicker at both ends."""
    p, q = np.array(p, float), np.array(q, float)
    k = np.linspace(0, 1, 13)
    c.polygon(sh.tube(p + (q - p) * k[:, None], wide * (1 + (end - 1) * np.abs(2 * k - 1) ** 3)), fill=color, color="ink", width=width)


def layers(c, x0, x1, tops, fills, y0, wave=0.012, seed=1, width=0.4):
    """Layers of mud from y0 up. tops gives the top of each layer; a small wave runs along each border."""
    xs = np.linspace(x0, x1, 60)
    low = np.full(60, y0)
    for k, (t, f) in enumerate(zip(tops, fills)):
        a = 6.3 * (xs - x0) / (x1 - x0)
        high = t + wave * np.sin(1.3 * a + 1.7 * k + seed) + 0.5 * wave * np.sin(3.1 * a + 2.9 * k)
        c.polygon(np.vstack([np.stack([xs, low], 1), np.stack([xs, high], 1)[::-1]]), fill=f, color=None)
        c.path(np.stack([xs, high], 1), color=GREY, width=width)
        low = high


# ------------------------------------------------------------------------------------------------ the leaf
def leaf_shape(teeth=17, wide=0.25, n=170):
    """The outline of a leaf with its midrib on the x axis from 0 (the stalk) to 1 (the tip)."""
    u = np.linspace(0, 1, n)
    f = wide * np.sin(np.pi * u ** 0.82) ** 0.86
    saw = (u * teeth) % 1.0
    f = f + 0.018 * saw * np.sin(np.pi * u) ** 0.6
    up = np.stack([u, f], 1)
    down = np.stack([u, -f], 1)[::-1]
    return np.vstack([up, down])


def leaf(c, x, y, s, turn=0.0, flip=False, fill=LAST, vein="ink", edge="ink", width=0.9, bites=(), stalk=0.22, pairs=8, ground=None, dash="solid", bite_edge=None):
    """A leaf with its stalk end at (x, y). bites are (u, side, radius) on the edge, or (u, v, radius) with v inside."""
    q = lambda pts: put(pts, x, y, s, turn, flip)  # noqa: E731
    c.spline(q([(-stalk, -0.03), (-0.5 * stalk, -0.012), (0.0, 0.0)]), color=edge, width=1.7 * width, cap="round")
    c.polygon(q(leaf_shape()), fill=fill, color=edge, width=width, dash=dash)
    c.path(q([(0, 0), (0.96, 0)]), color=vein, width=1.3 * width)
    for k in range(pairs):
        u = 0.08 + 0.80 * k / (pairs - 1)
        f = 0.25 * math.sin(math.pi * min(1, u + 0.13) ** 0.82) ** 0.86
        for m in (-1, 1):
            c.spline(q([(u, 0), (u + 0.06, m * 0.42 * f), (u + 0.13, m * 0.93 * f)]), color=vein, width=0.6 * width)
    for u, v, r in bites:
        c.polygon(q(curve([(u + r * math.cos(a) * (1 + 0.15 * math.cos(3 * a)), v + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]], closed=True)), fill=ground or CLAY,
                  color=bite_edge or edge, width=0.7 * width)


def flat_leaf(c, x, y, s, fill=LAST, width=0.8, thick=0.03, droop=0.0):
    """A leaf seen from its edge: a thin body that bends a little."""
    u = np.linspace(0, 1, 24)
    mid = np.stack([x + s * u, y + 0.05 * s * np.sin(2.4 * np.pi * u) * droop], 1)
    c.polygon(sh.tube(mid, thick * (0.35 + np.sin(np.pi * u) ** 0.5)), fill=fill, color="ink", width=width)


# ------------------------------------------------------------------------------------------------ the seal
SEAL = [(0.0, 0.015), (0.03, 0.05), (0.09, 0.085), (0.155, 0.08), (0.24, 0.10), (0.40, 0.15), (0.58, 0.14), (0.76, 0.085), (0.88, 0.04), (0.90, 0.0), (0.86, -0.035), (0.70, -0.085),
        (0.50, -0.125), (0.30, -0.115), (0.18, -0.065), (0.10, -0.045), (0.03, -0.025)]


def jaw(c, x, y, s, turn=0.0, flip=False, width=0.7, fill=LAST):
    c.polygon(put(curve([(0.0, 0.01), (0.05, 0.028), (0.3, 0.012), (0.62, 0.03), (0.78, 0.16), (0.9, 0.17), (0.88, 0.02), (0.8, -0.05), (0.55, -0.055), (0.2, -0.045), (0.03, -0.025)], closed=True), x, y, s, turn, flip),
              fill=fill, color="ink", width=width)
    for u in (0.12, 0.2, 0.28, 0.36, 0.44, 0.52):
        c.polygon(put([(u - 0.025, 0.012), (u, 0.075), (u + 0.025, 0.012)], x, y, s, turn, flip), fill="white", color="ink", width=0.5 * width)


def skull(c, x, y, s, turn=0.0, flip=False, width=0.7, fill="white", dash="solid"):
    q = lambda pts: put(pts, x, y, s, turn, flip)  # noqa: E731
    c.polygon(q(curve([(0.0, 0.05), (0.08, 0.14), (0.3, 0.19), (0.45, 0.27), (0.7, 0.33), (0.93, 0.27), (1.0, 0.13), (0.92, 0.03), (0.7, 0.04), (0.5, 0.0), (0.2, -0.01)], closed=True)), fill=fill, color="ink", width=width, dash=dash)
    c.polygon(q(oval(0.45, 0.14, 0.09, 0.075, n=24)), fill=GREY, color="ink", width=0.6 * width)


def seal(c, x, y, s, width=0.9, fill=SKIN, jawless=False, eye=True, flippers=True, dash="solid"):
    q = lambda pts: put(pts, x, y, s)  # noqa: E731
    if flippers:
        c.polygon(q(curve([(0.85, 0.02), (0.95, 0.055), (1.05, 0.075), (1.03, 0.02), (0.98, 0.0), (1.04, -0.035), (1.01, -0.07), (0.92, -0.045), (0.85, -0.02)], n=6, closed=True)), fill=fill, color="ink", width=width)
    c.polygon(q(curve(SEAL, closed=True)), fill=fill, color="ink", width=width, dash=dash)
    if flippers:
        c.polygon(q(curve([(0.27, -0.06), (0.29, -0.15), (0.35, -0.23), (0.41, -0.235), (0.42, -0.17), (0.37, -0.07)], n=6, closed=True)), fill=fill, color="ink", width=width)
        for u, v in ((0.365, -0.225), (0.39, -0.23), (0.41, -0.215)):
            c.path(q([(u, v), (u - 0.025, v + 0.07)]), color="ink", width=0.5 * width)
    if eye:
        c.circle(q([(0.075, 0.042)])[0], 0.011 * s, fill="ink", color=None, n=20)
        if not jawless:
            c.path(q([(0.0, 0.004), (0.05, 0.0), (0.085, 0.01)]), color="ink", width=0.7 * width)
        for v in (0.012, -0.004, 0.024):
            c.path(q([(0.02, 0.012), (-0.035, v - 0.02)]), color="ink", width=0.3 * width)
    if jawless:
        c.polygon(q([(-0.01, -0.04), (0.0, 0.0), (0.035, -0.008), (0.075, 0.0), (0.108, -0.008), (0.133, -0.048), (0.12, -0.075), (0.05, -0.06)]), fill=SEA, color=None)
        c.spline(q([(0.0, 0.004), (0.035, -0.006), (0.075, 0.002), (0.108, -0.006), (0.135, -0.05)]), color="ink", width=width)


# ------------------------------------------------------------------------------------------------ the larva of the lamprey
def larva_half(u):
    return np.interp(u, [0, 0.02, 0.06, 0.12, 0.2, 0.4, 0.6, 0.8, 0.93, 1.0], [0.012, 0.03, 0.041, 0.047, 0.05, 0.052, 0.05, 0.042, 0.026, 0.008])


def larva(c, x, y, s, head=True, gills=True, fins=True, belly=True, width=0.8, muscle=True):
    """The larva of a lamprey from the side, its head on the left. The body is thicker than in life."""
    q = lambda pts: np.asarray(pts, float) * s + np.array([x, y])  # noqa: E731
    u0 = 0.0 if head else 0.2
    u = np.linspace(u0, 1, 80)
    h = larva_half(u)
    top = np.stack([u, h], 1)
    bot = np.stack([u, -h if belly else -0.35 * h], 1)
    if fins:
        c.polygon(q(curve([(0.62, larva_half(0.62)), (0.7, 0.075), (0.8, 0.065), (0.86, 0.075), (0.95, 0.06), (1.03, 0.0), (0.95, -0.05), (0.86, -0.055), (0.8, -0.035)])), fill=PALE, color="ink", width=0.7 * width)
        for v in np.linspace(0.66, 0.96, 13):
            c.path(q([(v, larva_half(v)), (v + 0.012, larva_half(v) + 0.018)]), color="ink", width=0.3 * width)
    if not head:                                                   # a torn front end
        k = 7
        rag = [(0.2 + (0.012 if i % 2 else -0.012), v) for i, v in enumerate(np.linspace(-0.05 if belly else -0.017, 0.05, k))]
        body = np.vstack([top, bot[::-1], rag[1:-1]])
    else:
        body = np.vstack([top, bot[::-1]])
    if not belly:                                                  # a ragged lower side
        r = bot[::-1].copy()
        r[:, 1] -= 0.006 * (np.sin(1.9 * np.arange(len(r))) + 0.8 * np.sin(4.4 * np.arange(len(r)) + 1.0))
        body = np.vstack([top, r, rag[1:-1]]) if not head else np.vstack([top, r])
    c.polygon(q(body), fill=SKIN, color="ink", width=width)
    if muscle:
        for v in np.linspace(0.235, 0.95, 26):
            b = float(larva_half(v))
            lo = -0.8 * b if belly else -0.28 * b
            c.path(q([(v - 0.012, 0.86 * b), (v + 0.008, 0.3 * b), (v - 0.012, lo)]), color="ink", width=0.45 * width)
    c.path(q([(0.13 if head else 0.2, 0.024), (0.5, 0.022), (0.97, 0.004)]), color="accent", width=2.6 * width)
    if head:
        c.spline(q([(0.0, 0.004), (0.022, -0.012), (0.05, -0.022), (0.052, -0.04)]), color="ink", width=0.8 * width)
        c.circle(q([(0.07, 0.022)])[0], 0.0075 * s, fill="ink", color=None, n=20)
        if gills:
            for k in range(7):
                g = 0.095 + 0.0165 * k
                c.polygon(q(oval(g, -0.006 - 0.001 * k, 0.0045, 0.0125, n=16)), fill="ink", color=None)
                c.path(q([(g + 0.0082, 0.018), (g + 0.0082, -0.036)]), color="ink", width=0.4 * width)
        else:                                                      # the gill region has fallen in
            c.spline(q([(0.085, -0.012), (0.115, -0.02), (0.15, -0.012), (0.185, -0.022)]), color="ink", width=0.6 * width)
            c.spline(q([(0.09, -0.028), (0.13, -0.034), (0.19, -0.032)]), color="ink", width=0.6 * width)


# ------------------------------------------------------------------------------------------------ the prints of Chirotherium
TOES = {1: ([(-0.13, 0.40), (-0.175, 0.52), (-0.20, 0.66)], [0.115, 0.10, 0.055]),
        2: ([(-0.055, 0.44), (-0.065, 0.66), (-0.075, 0.90)], [0.125, 0.12, 0.06]),
        3: ([(0.045, 0.45), (0.06, 0.70), (0.075, 0.98)], [0.13, 0.125, 0.06]),
        4: ([(0.14, 0.42), (0.18, 0.62), (0.225, 0.86)], [0.115, 0.105, 0.05]),
        5: ([(0.13, 0.12), (0.235, 0.20), (0.335, 0.265), (0.405, 0.22)], [0.17, 0.165, 0.11, 0.05])}


def pes(c, x, y, s, turn=0.0, flip=False, fill=GREY, color="ink", width=0.8, outer=None, claws=True):
    """The print of a right hind foot, length 1 from the heel to the tip of toe 3. The outer side is on the right."""
    q = lambda pts: put(pts, x, y, s, turn, flip)  # noqa: E731
    c.polygon(q(curve([(-0.17, 0.42), (-0.19, 0.30), (-0.13, 0.17), (0.0, 0.10), (0.13, 0.14), (0.2, 0.28), (0.18, 0.42), (0.04, 0.47), (-0.08, 0.46)], closed=True)), fill=fill, color=color, width=width)
    for k, (mid, wide) in TOES.items():
        p = curve(mid, n=10)
        t = np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(wide)), wide)
        f = outer if (k == 5 and outer) else fill
        c.polygon(q(sh.tube(p, t)), fill=f, color=color, width=width)
        if claws and k < 5:
            d = p[-1] - p[-3]
            d = d / np.hypot(*d)
            n = np.array([-d[1], d[0]])
            e = p[-1] + d * 0.45 * t[-1]
            c.polygon(q([e + 0.016 * n, e + 0.05 * d, e - 0.016 * n]), fill=color, color=color, width=0.3 * width)


def manus(c, x, y, s, turn=0.0, flip=False, fill=GREY, color="ink", width=0.6):
    q = lambda pts: put(pts, x, y, s, turn, flip)  # noqa: E731
    c.polygon(q(oval(0.0, 0.3, 0.24, 0.2)), fill=fill, color=color, width=width)
    for a, b in (((-0.15, 0.4), (-0.3, 0.68)), ((-0.06, 0.45), (-0.1, 0.9)), ((0.05, 0.45), (0.08, 1.0)), ((0.15, 0.4), (0.26, 0.82)), ((0.2, 0.25), (0.42, 0.34))):
        c.polygon(q(sh.tube(np.linspace(a, b, 6), np.linspace(0.18, 0.07, 6))), fill=fill, color=color, width=width)


# ------------------------------------------------------------------------------------------------ small things
def snail(c, x, y, s, fill="white", color="ink", width=0.8, lines=True, dash="solid"):
    """A tower-shaped snail shell, its tip up; the foot of the shell is near (x, y)."""
    q = lambda pts: put(pts, x, y, s)  # noqa: E731
    out = [(0.03, 1.0)]
    n = 6
    for k in range(n):
        a, b = 1.0 - 0.86 * (k / n) ** 1.05, 1.0 - 0.86 * ((k + 1) / n) ** 1.05
        r = 0.05 + 0.28 * ((k + 1) / n) ** 1.1
        out += [(r * 0.98, 0.5 * (a + b)), (r * 0.9, b)]
    out += [(0.27, 0.05), (0.1, -0.02), (-0.08, 0.04), (-0.2, 0.1)]
    for k in reversed(range(n)):
        a, b = 1.0 - 0.86 * (k / n) ** 1.05, 1.0 - 0.86 * ((k + 1) / n) ** 1.05
        r = 0.05 + 0.28 * ((k + 1) / n) ** 1.1
        out += [(-r * 0.9, b + 0.02), (-r * 0.98, 0.5 * (a + b) + 0.02)]
    out += [(-0.03, 1.0)]
    c.polygon(q(curve(out, n=5, closed=True)), fill=fill, color=color, width=width, dash=dash)
    if lines:
        for k in range(1, n):
            b = 1.0 - 0.86 * (k / n) ** 1.05
            r = 0.05 + 0.28 * (k / n) ** 1.1
            c.spline(q([(-r * 0.92, b + 0.02), (0, b - 0.03), (r * 0.92, b)]), color=color, width=0.7 * width)
        c.polygon(q(curve([(0.02, 0.2), (0.17, 0.2), (0.22, 0.1), (0.12, 0.02), (0.02, 0.08)], closed=True)), fill=GREY, color=color, width=0.7 * width)


def turtle(c, x, y, s, turn=0.0, flip=False, fill=SKIN, width=0.7):
    """A turtle from the side in the water."""
    q = lambda pts: put(pts, x, y, s, turn, flip)  # noqa: E731
    c.polygon(q(curve([(0.72, 0.03), (0.86, 0.09), (0.97, 0.08), (1.02, 0.03), (0.93, -0.01), (0.8, -0.03)], closed=True)), fill=fill, color="ink", width=width)
    c.polygon(q(curve([(0.62, -0.02), (0.72, -0.12), (0.72, -0.27), (0.6, -0.2), (0.5, -0.05)], closed=True)), fill=fill, color="ink", width=width)
    c.polygon(q(curve([(0.22, -0.02), (0.1, -0.1), (0.0, -0.2), (0.1, -0.19), (0.32, -0.08)], closed=True)), fill=fill, color="ink", width=width)
    c.polygon(q(curve([(0.1, 0.0), (0.2, 0.14), (0.45, 0.22), (0.68, 0.15), (0.8, 0.02), (0.7, -0.06), (0.45, -0.08), (0.2, -0.06)], closed=True)), fill=fill, color="ink", width=width)
    c.spline(q([(0.12, -0.005), (0.45, 0.03), (0.78, 0.01)]), color="ink", width=0.6 * width)
    c.circle(q([(0.93, 0.05)])[0], 0.016 * s, fill="ink", color=None, n=16)
