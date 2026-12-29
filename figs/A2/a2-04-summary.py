"""A2, Chapter 4, fig:a2-04-summary. The chapter in four pictures."""

import math

import numpy as np

from _a2_04 import BONE, GREY, PALE, SHADE, long_bone, osteocyte, oval, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.2


def clip(p, y, m):
    out = []
    for a, b in zip(p, np.roll(p, -1, axis=0), strict=True):
        ia, ib = m * (a[1] - y) >= 0, m * (b[1] - y) >= 0
        if ia:
            out.append(a)
        if ia != ib:
            out.append(a + (b - a) * (y - a[1]) / (b[1] - a[1]))
    return np.array(out)


def cup(c, x, y, r, lo, hi, thick):
    """A socket around a ball at (x, y), from the angle lo to the angle hi in degrees."""
    t = np.radians(np.linspace(lo, hi, 40))
    a = np.stack([x + (r + 0.02) * np.cos(t), y + (r + 0.02) * np.sin(t)], axis=1)
    b = np.stack([x + (r + thick) * np.cos(t), y + (r + thick) * np.sin(t)], axis=1)
    c.polygon(np.vstack([a, b[::-1]]), fill=SHADE, color="ink", width=0.8)


def ball(c, x, y, r, towards):
    """A ball at the end of a shaft that leaves it at the angle `towards`."""
    a = math.radians(towards)
    p = np.array([[x, y], [x + 2.4 * r * math.cos(a), y + 2.4 * r * math.sin(a)]])
    c.polygon(sh.tube(sh.resample(p, n=10), 0.75 * r), fill=BONE, color="ink", width=0.8)
    c.circle((x, y), r, fill=BONE, color="ink", width=0.9)


@figure("a2-04-summary", size=(W, H), aspect="equal", panels=4, cols=4,
        alt="Four panels. Made of: a cross-section of an osteon with a canal, rings and cells. Renewed: a pit in a bone surface with a large digging cell on the "
            "left and a row of building cells on new bone on the right. Loaded and growing: a long bone with an arrow that bends it and coloured growth plates near "
            "both ends. Meeting: a ball in a small shallow socket beside a ball in a deep socket.")
def summary(a, b, d, e):
    for c, words in ((a, "made of"), (b, "renewed"), (d, "loaded, growing"), (e, "meeting")):
        c.view(-0.62, 0.62, 0, 1.6)
        c.caption = words
    o = np.array([0, 0.82])
    for r in np.linspace(0.58, 0.18, 6):
        a.circle(o, r, fill=BONE, color="ink", width=0.6)
    a.circle(o, 0.12, fill="white", color="ink", width=0.8)
    a.circle(o, 0.075, fill="accent", color=None)
    for r, n, s in ((0.30, 4, 0.3), (0.46, 7, 0.0)):
        for k in range(n):
            t = s + 2 * math.pi * k / n
            osteocyte(a, *(o + r * np.array([math.cos(t), math.sin(t)])), 0.042, t + math.pi / 2, arms=4)

    top = 0.92
    b.polygon([(-0.62, 0.22), (0.62, 0.22), (0.62, top), (-0.62, top)], fill=BONE, color="ink", width=0.7)
    pit = sh.spline([(-0.52, top), (-0.46, 0.66), (-0.25, 0.53), (0.10, 0.53), (0.34, 0.64), (0.52, top)], 10)
    b.polygon(np.vstack([pit, [(0.52, top + 0.02), (-0.52, top + 0.02)]]), fill="white", color=None)
    right = pit[pit[:, 0] > 0.0]
    b.polygon(np.vstack([right, [(0.36, 0.80), (0.20, 0.68), (0.0, 0.62)]]), fill=SHADE, color=None)
    b.path(pit, color="ink", width=0.8)
    b.polygon(oval(-0.23, 0.80, 0.24, 0.22), fill=PALE, color="ink", width=0.8)
    for x, y in ((-0.33, 0.80), (-0.22, 0.90), (-0.12, 0.79), (-0.23, 0.71)):
        b.circle((x, y), 0.042, fill=GREY, color=None)
    for x, y in ((0.10, 0.745), (0.215, 0.80), (0.32, 0.90)):
        b.polygon(sh.place(sh.capsule(0.13, 0.10), (x, y), 38 if x > 0.12 else 20), fill="white", color="ink", width=0.7)
        b.circle((x, y), 0.025, fill=GREY, color=None)

    p = long_bone(0, 0.10, 1.54, 0.10, 0.24)
    d.polygon(p, fill=BONE, color=None)
    for y in (1.33, 0.31):
        d.polygon(clip(clip(p, y + 0.03, -1), y - 0.03, 1), fill="accent", color=None)
    d.polygon(p, color="ink", width=1.0)
    d.arrow((-0.58, 0.82), (-0.14, 0.82), color="accent", width=2.0)

    r = 0.20
    ball(e, -0.34, 0.80, r, -75)
    cup(e, -0.34, 0.80, r, 60, 108, 0.10)
    ball(e, 0.27, 0.80, r, -75)
    cup(e, 0.27, 0.80, r, 5, 180, 0.12)
