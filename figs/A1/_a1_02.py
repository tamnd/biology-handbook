"""Helpers shared by the figures of A1, Chapter 2, "How to read a body". One unit of a drawing is one inch on the page. The small
animals are flat grey outlines; they show the shape and not the true size."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
SHADE = tint("accent", 0.82)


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


def put(x, y, s, flip=False, angle=0.0):
    """A function that places points of a drawing of the length 1 with its middle at (x, y) and the length s."""
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


# ------------------------------------------------------------------------------------------------ small animals
def sponge(c, x, y, s, color=GREY):
    q = put(x, y, s)
    c.spline(q([(-0.50, -0.20), (-0.46, 0.02), (-0.33, 0.10), (-0.27, 0.27), (-0.15, 0.28), (-0.09, 0.10), (0.02, 0.08), (0.08, 0.22), (0.21, 0.22),
                (0.27, 0.05), (0.42, 0.02), (0.50, -0.20)]), closed=True, fill=color, color=color, width=0.3)
    for u, v in ((-0.21, 0.27), (0.145, 0.215)):
        c.polygon(oval(*q([(u, v)])[0], 0.045 * s, 0.018 * s), fill="white", color=None)


def jellyfish(c, x, y, s, color=GREY):
    q = put(x, y, s)
    for u in (-0.40, -0.30, -0.20, 0.20, 0.30, 0.40):
        line(c, *q([(u, -0.02), (u * 1.02, -0.12), (u * 0.97, -0.22)]), color=color, width=0.7)
    for u in (-0.10, 0.0, 0.10):
        line(c, *q([(u * 0.7, 0.0), (u * 1.5, -0.18), (u * 1.1, -0.36)]), color=color, width=1.8)
    c.spline(q([(-0.5, -0.03), (-0.44, 0.16), (-0.24, 0.31), (0, 0.35), (0.24, 0.31), (0.44, 0.16), (0.5, -0.03), (0.25, -0.02), (0, 0.0), (-0.25, -0.02)]),
             closed=True, fill=color, color=color, width=0.3)


def flatworm(c, x, y, s, color=GREY, eyes=True):
    q = put(x, y, s)
    c.spline(q([(-0.50, 0), (-0.38, 0.075), (-0.05, 0.11), (0.28, 0.085), (0.33, 0.14), (0.40, 0.09), (0.50, 0), (0.40, -0.09), (0.33, -0.14), (0.28, -0.085),
                (-0.05, -0.11), (-0.38, -0.075)]), closed=True, fill=color, color=color, width=0.3)
    if eyes:
        for v in (0.035, -0.035):
            c.circle(q([(0.39, v)])[0], max(0.008, 0.016 * s), fill="white", color=None)


def roundworm(c, x, y, s, color=GREY):
    t = np.linspace(0, 1, 40)
    p = np.stack([t - 0.5, 0.10 * np.sin(2 * math.pi * t * 1.25)], axis=1)
    wide = 0.075 * np.sqrt(np.clip(np.minimum(t * 7, (1 - t) * 3.4), 0.02, 1))
    c.polygon(put(x, y, s)(sh.tube(p, wide)), fill=color, color=color, width=0.3)


def earthworm(c, x, y, s, color=GREY):
    t = np.linspace(0, 1, 60)
    p = np.stack([t - 0.5, 0.055 * np.sin(2 * math.pi * t)], axis=1)
    wide = 0.105 * np.clip(np.minimum(t * 9, (1 - t) * 7) ** 0.5, 0.25, 1)
    wide[(t > 0.66) & (t < 0.78)] *= 1.18
    q = put(x, y, s)
    c.polygon(q(sh.tube(p, wide)), fill=color, color=color, width=0.3)
    nr = sh.normals(p)
    for k in range(3, 58, 3):
        if not 39 < k < 47:
            c.path(q([p[k] + nr[k] * wide[k] / 2, p[k] - nr[k] * wide[k] / 2]), color="white", width=0.5)


def snail(c, x, y, s, color=GREY):
    q = put(x, y, s)
    c.spline(q([(-0.5, -0.24), (-0.32, -0.12), (0.18, -0.12), (0.34, 0.02), (0.45, 0.02), (0.49, -0.10), (0.40, -0.24)]), closed=True, fill=color, color=color, width=0.3)
    for u, v in ((0.44, 0.20), (0.53, 0.15)):
        line(c, *q([(0.41, 0.0), (u, v)]), color=color, width=1.0)
        c.circle(q([(u, v)])[0], 0.02 * s, fill=color, color=None)
    c.circle(q([(-0.06, 0.08)])[0], 0.27 * s, fill=color, color="white", width=0.8)
    t = np.linspace(0, 4.4 * math.pi, 60)
    r = 0.235 * (1 - t / (4.9 * math.pi))
    c.spline(q(np.stack([-0.06 + r * np.cos(t - 1.2), 0.08 + r * np.sin(t - 1.2)], axis=1)), color="white", width=0.9)


def beetle(c, x, y, s, color=GREY):
    """From above, with the head to the right."""
    q = put(x, y, s)
    for m in (1, -1):
        for a in ([(0.20, 0.12), (0.30, 0.24), (0.42, 0.27)], [(0.02, 0.14), (0.0, 0.27), (-0.08, 0.33)], [(-0.12, 0.14), (-0.20, 0.26), (-0.34, 0.31)]):
            line(c, *q([(u, m * v) for u, v in a]), color=color, width=1.2)
        line(c, *q([(0.44, m * 0.04), (0.53, m * 0.10), (0.62, m * 0.09)]), color=color, width=0.8)
    c.polygon(sh.place(sh.blob(0.33, 0.165, 0, n=40, power=2.5), q([(-0.17, 0)])[0], 0, s), fill=color, color=color, width=0.3)
    c.polygon(sh.place(sh.blob(0.105, 0.15, 0, n=30, power=3), q([(0.27, 0)])[0], 0, s), fill=color, color="white", width=0.6)
    c.polygon(sh.place(sh.blob(0.075, 0.09, 0, n=30), q([(0.415, 0)])[0], 0, s), fill=color, color="white", width=0.5)
    c.path(q([(0.15, 0), (-0.49, 0)]), color="white", width=0.7)


def spider(c, x, y, s, color=GREY):
    q = put(x, y, s)
    for m in (1, -1):
        for a in ([(0.14, 0.07), (0.32, 0.27), (0.50, 0.30)], [(0.10, 0.09), (0.18, 0.33), (0.26, 0.45)], [(0.04, 0.09), (-0.02, 0.33), (-0.12, 0.45)],
                  [(0.0, 0.07), (-0.16, 0.27), (-0.40, 0.36)]):
            line(c, *q([(u, m * v) for u, v in a]), color=color, width=1.0)
    c.polygon(sh.place(sh.blob(0.23, 0.18, 0, n=36), q([(-0.22, 0)])[0], 0, s), fill=color, color=color, width=0.3)
    c.polygon(sh.place(sh.blob(0.13, 0.10, 0, n=30), q([(0.10, 0)])[0], 0, s), fill=color, color="white", width=0.4)


def star(s, arm=0.5, waist=0.17, turn=90.0):
    pts = []
    for k in range(5):
        for d, r in ((-7, arm * 0.95), (0, arm), (7, arm * 0.95), (36, waist)):
            a = math.radians(turn + 72 * k + d)
            pts.append((r * s * math.cos(a), r * s * math.sin(a)))
    return np.array(pts)


def starfish(c, x, y, s, color=GREY):
    c.spline(star(s) + np.array([x, y - 0.03 * s]), closed=True, fill=color, color=color, width=0.3)


def fish(c, x, y, s, color=GREY):
    q = put(x, y, s)
    c.spline(q([(-0.30, 0.03), (-0.10, 0.11), (0.15, 0.14), (0.38, 0.09), (0.50, 0.0), (0.38, -0.09), (0.15, -0.14), (-0.10, -0.11), (-0.30, -0.04)]),
             closed=True, fill=color, color=color, width=0.3)
    c.polygon(q([(-0.27, 0.03), (-0.50, 0.17), (-0.44, 0.0), (-0.50, -0.17), (-0.27, -0.04)]), fill=color, color=color, width=0.3)
    c.polygon(q([(-0.12, 0.10), (-0.20, 0.21), (0.04, 0.125)]), fill=color, color=color, width=0.3)
    c.polygon(q([(-0.10, -0.10), (-0.18, -0.20), (0.06, -0.125)]), fill=color, color=color, width=0.3)
    c.circle(q([(0.38, 0.025)])[0], max(0.008, 0.02 * s), fill="white", color=None)


def spoonworm(c, x, y, s, color=GREY):
    """A plump body with a long flat lip at the front (right)."""
    q = put(x, y, s)
    c.spline(q([(-0.50, 0.0), (-0.42, 0.13), (-0.18, 0.17), (0.04, 0.10), (0.10, 0.045), (0.32, 0.05), (0.50, 0.075), (0.49, -0.06), (0.30, -0.035), (0.10, -0.045), (0.04, -0.10),
                (-0.18, -0.17), (-0.42, -0.13)]), closed=True, fill=color, color=color, width=0.3)


# ------------------------------------------------------------------------------------------------ the scale worm
def scaleworm_above(c, x, y, s, angle=0.0, fill=PALE, edge="ink", width=0.7, accent=None):
    """The twelve-scaled worm from above with its head to the right: twelve pairs of scales that overlap."""
    q = put(x, y, s, angle=angle)
    for m in (1, -1):
        for a, b in ((0.05, 0.17), (0.02, 0.10)):
            line(c, *q([(0.45, m * a * 0.6), (0.52, m * (a + b) / 2), (0.585, m * b)]), color=edge, width=1.1)
        for k in range(24):
            u = -0.46 + 0.92 * k / 23
            v = 0.125 * min(1, ((u + 0.56) / 0.12) ** 0.5, ((0.56 - u) / 0.12) ** 0.5)
            line(c, *q([(u, m * v), (u - 0.012, m * (v + 0.035))]), color=edge, width=0.6)
    line(c, *q([(0.47, 0), (0.60, 0.0)]), color=edge, width=1.1)
    c.polygon(sh.place(sh.blob(0.045, 0.055, 0, n=30), q([(0.465, 0)])[0], angle, s), fill=accent or fill, color=edge, width=width)
    for k in range(12):
        u = -0.44 + 0.835 * k / 11
        g = min(1.0, 0.62 + 0.13 * min(k, 11 - k))
        for m in (1, -1):
            c.polygon(sh.place(sh.blob(0.062, 0.079 * g, 0, n=36, power=2.3), q([(u, m * 0.064 * g)])[0], angle, s), fill=fill, color=edge, width=width)


def scaleworm_below(c, x, y, s, angle=0.0, fill="white", edge="ink", width=0.7, feet=PALE, segments=26):
    """The same worm from below: rings, and on each ring a pair of feet with bristles."""
    q = put(x, y, s, angle=angle)
    for m in (1, -1):
        for a, b in ((0.05, 0.17), (0.02, 0.10)):
            line(c, *q([(0.45, m * a * 0.6), (0.52, m * (a + b) / 2), (0.585, m * b)]), color=edge, width=1.1)
    line(c, *q([(0.47, 0), (0.60, 0.0)]), color=edge, width=1.1)
    n = segments
    us = np.linspace(-0.475, 0.44, n)
    half = np.array([0.085 * min(1, ((u + 0.53) / 0.10) ** 0.5, ((0.55 - u) / 0.12) ** 0.5) for u in us])
    for u, h in zip(us, half, strict=True):
        for m in (1, -1):
            for d in (-0.014, 0.0, 0.014):
                c.path(q([(u, m * (h + 0.03)), (u + d - 0.006, m * (h + 0.082))]), color=edge, width=0.4)
            c.polygon(q([(u - 0.013, m * h * 0.9), (u - 0.009, m * (h + 0.045)), (u + 0.009, m * (h + 0.045)), (u + 0.013, m * h * 0.9)]), fill=feet, color=edge, width=0.5)
    body = np.vstack([np.stack([us, half], axis=1), np.stack([us, -half], axis=1)[::-1]])
    body = np.vstack([[(-0.50, 0)], body[:n], [(0.485, 0.045), (0.50, 0), (0.485, -0.045)], body[n:]])
    c.polygon(q(body), fill=fill, color=edge, width=width)
    mid = (us[1:] + us[:-1]) / 2
    hm = (half[1:] + half[:-1]) / 2
    for u, h in zip(mid, hm, strict=True):
        c.path(q([(u, h), (u, -h)]), color=edge, width=0.45)
    c.polygon(sh.place(sh.blob(0.014, 0.028, 0, n=24), q([(0.462, 0)])[0], angle, s), fill="ink", color=None)
