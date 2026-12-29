"""E4, Chapter 2, fig:e4-02-messel-lake (04-beds-that-kept-soft-parts.md). A section through the crater lake of Messel, not to
scale. The two waters and the sinking pair of turtles follow joyce2012; the crater follows lenz2015."""

import numpy as np

from _e4_02 import CLAY, CLAY2, DARKSEA, GREY, LAST2, SEA, curve, put, say, turtle, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.25
GREEN = tint("plastid", 0.6)


def tree(c, x, y, s):
    c.polygon([(x - 0.03 * s, y), (x + 0.03 * s, y), (x + 0.02 * s, y + 0.5 * s), (x - 0.02 * s, y + 0.5 * s)], fill=tint("membrane", 0.3), color="ink", width=0.5)
    a = np.linspace(0, 2 * np.pi, 13)[:-1]
    c.polygon(curve(np.stack([x + 0.27 * s * np.cos(a) * (1 + 0.1 * np.cos(5 * a)), y + 0.68 * s + 0.24 * s * np.sin(a) * (1 + 0.1 * np.cos(4 * a))], 1), closed=True), fill=GREEN, color="ink", width=0.6)


def horse(c, x, y, s, fill=LAST2, width=0.6):
    """A small early horse on its side, drawn as an outline with four bent legs."""
    q = lambda p: put(p, x, y, s)  # noqa: E731
    front = [(0.27, 0.10), (0.20, -0.04), (0.30, -0.13), (0.24, -0.25), (0.20, -0.27)]
    back = [(0.72, 0.13), (0.62, -0.01), (0.76, -0.11), (0.70, -0.24), (0.66, -0.27)]
    for dx, one in ((0.09, front), (0.10, back), (0.0, front), (0.0, back)):
        line = curve([(u + dx, v) for u, v in one], n=6)
        c.polygon(q(sh.tube(line, np.interp(np.linspace(0, 1, len(line)), [0, 0.3, 0.6, 1], [0.15, 0.075, 0.045, 0.045]))), fill=fill, color="ink", width=width)
    c.spline(q([(0.82, 0.20), (0.90, 0.17), (0.95, 0.03)]), color="ink", width=2.2 * width)
    c.polygon(q(curve([(-0.16, 0.24), (-0.15, 0.30), (-0.04, 0.36), (0.05, 0.40), (0.12, 0.36), (0.22, 0.27), (0.36, 0.24), (0.56, 0.27), (0.74, 0.27), (0.84, 0.19), (0.82, 0.08), (0.70, 0.04), (0.50, 0.01), (0.32, 0.03),
                       (0.21, 0.08), (0.13, 0.20), (0.05, 0.255), (-0.06, 0.225)], closed=True)), fill=fill, color="ink", width=width)
    c.polygon(q([(0.02, 0.385), (0.05, 0.47), (0.09, 0.375)]), fill=fill, color="ink", width=width)
    c.circle(q([(0.0, 0.32)])[0], 0.016 * s, fill="ink", color=None, n=14)


@figure("e4-02-messel-lake", size=(W, H), aspect="equal",
        alt="A cut through a small deep lake in a crater with steep sides and forest on the rim. The upper water is light and a turtle swims in it. The lower water is dark; two turtles held together sink into it. At the bottom"
            " lie thin layers of mud with a small horse on its side in them.")
def lake(c):
    c.view(0, W, 0, H)
    rim, top, mix, bed = 2.42, 2.3, 1.62, 0.74
    side = lambda y: 0.62 + 0.42 * ((rim - y) / (rim - 0.12)) ** 0.8  # noqa: E731
    ys = np.linspace(0.12, rim, 30)
    L = np.array([[side(y), y] for y in ys])
    cut = lambda y0, y1: np.vstack([[[side(y), y] for y in np.linspace(y0, y1, 14)], [[W - side(y), y] for y in np.linspace(y1, y0, 14)]])  # noqa: E731
    c.polygon([(0, 0.0), (W, 0.0), (W, rim), (0, rim)], fill=tint("membrane", 0.62), color=None)
    c.polygon(cut(mix, top), fill=SEA, color=None)
    c.polygon(cut(bed, mix), fill=DARKSEA, color=None)
    for k, y in enumerate(np.linspace(bed, 0.12, 9)[:-1]):
        c.polygon(cut(np.linspace(bed, 0.12, 9)[k + 1], y), fill=(CLAY, CLAY2)[k % 2], color=GREY, width=0.3)
    c.polygon([(side(top) - 0.02, top), (W - side(top) + 0.02, top), (W - side(rim), rim + 0.05), (side(rim), rim + 0.05)], fill="white", color=None)
    c.path(L, color="ink", width=1.0)
    c.path(np.stack([W - L[:, 0], L[:, 1]], 1), color="ink", width=1.0)
    c.path([(0, rim), (side(rim), rim)], color="ink", width=1.0)
    c.path([(W - side(rim), rim), (W, rim)], color="ink", width=1.0)
    c.path([(side(top), top), (W - side(top), top)], color="water", width=1.2)
    c.path([(side(mix), mix), (W - side(mix), mix)], color="ink", width=0.8, dash="dashed")
    for x, s in ((0.17, 0.82), (0.45, 0.68), (4.84, 0.7), (5.12, 0.84)):
        tree(c, x, rim, s)
    turtle(c, 1.35, 1.95, 0.55)
    turtle(c, 3.3, 1.24, 0.6, -28)
    turtle(c, 3.41, 1.40, 0.46, -28)
    c.path(curve([(3.12, 1.80), (2.98, 1.60), (3.12, 1.36)]), color="ink", width=0.9, arrow="->")
    horse(c, 1.5, 0.37, 0.86)
    say(c, 2.65, 2.62, "forest on the rim of a crater")
    say(c, 1.98, 1.98, "water with oxygen: life", pos="right")
    say(c, 1.12, 1.28, ["no oxygen, poison:", "nothing eats the dead"], pos="right")
    c.polygon([(2.5, 0.33), (3.96, 0.33), (3.96, 0.53), (2.5, 0.53)], fill=CLAY, color=None)
    say(c, 2.55, 0.42, "fine mud, layer on layer", pos="right")
