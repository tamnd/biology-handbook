"""L5, Chapter 10, fig:l5-10-mushroom-parts (05-how-to-look-at-a-mushroom.md). The parts that a key asks for, on no single species."""

import numpy as np

from _l5_10 import CODE, CLEAR, FAINT, GREY, MID, PALE, ROSE, SOFT, closed, leaf, line, oval, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.35
G = 0.92            # the level of the ground
X = 2.10


def big(c):
    # the ground, with the cup half in it
    c.polygon([(0.02, 0.05), (3.62, 0.05), (3.62, G), (0.02, G)], fill=PALE, color=None)
    cup = [(X - 0.33, G + 0.16), (X - 0.37, G - 0.12), (X - 0.25, G - 0.40), (X, G - 0.50), (X + 0.25, G - 0.40), (X + 0.37, G - 0.12), (X + 0.33, G + 0.16)]
    c.polygon(np.vstack([sh.spline(cup, 8), [(X + 0.24, G + 0.06), (X + 0.10, G + 0.12), (X - 0.02, G + 0.04), (X - 0.16, G + 0.13), (X - 0.25, G + 0.05)]]), fill="white", color="ink", width=1.3)
    c.polygon(np.vstack([sh.spline([(X - 0.13, 2.30), (X - 0.125, 1.6), (X - 0.17, G), (X - 0.24, G - 0.22), (X, G - 0.38), (X + 0.24, G - 0.22), (X + 0.17, G), (X + 0.125, 1.6), (X + 0.13, 2.30)], 8)]),
              fill=CLEAR, color="ink", width=1.3)
    # the front rim of the cup over the stem
    front = np.vstack([sh.spline([(X - 0.37, G - 0.10), (X - 0.20, G + 0.02), (X, G - 0.05), (X + 0.18, G + 0.03), (X + 0.37, G - 0.10)], 8),
                       sh.spline([(X + 0.37, G - 0.12), (X + 0.25, G - 0.40), (X, G - 0.50), (X - 0.25, G - 0.40), (X - 0.37, G - 0.12)], 8)])
    c.polygon(front, fill="white", color="ink", width=1.3)
    c.path([(0.02, G), (X - 0.36, G)], color="ink", width=1.4)
    c.path([(X + 0.36, G), (3.62, G)], color="ink", width=1.4)
    # leaves on the ground
    for a, b, wide in (((0.45, G + 0.02), (0.95, G + 0.12), 0.17), ((1.05, G + 0.03), (1.45, G + 0.02), 0.13), ((2.75, G + 0.03), (3.25, G + 0.10), 0.17)):
        c.polygon(leaf(a, b, wide, 0.03), fill=SOFT, color="ink", width=0.8)
        c.path([a, b], color="ink", width=0.5)
    # the cap with its gills
    top = sh.spline([(X - 1.02, 2.30), (X - 0.95, 2.58), (X - 0.60, 2.92), (X, 3.07), (X + 0.60, 2.92), (X + 0.95, 2.58), (X + 1.02, 2.30)], 10)
    t = np.linspace(0, -np.pi, 40)
    c.polygon(np.vstack([top, np.stack([X + 1.02 * np.cos(t), 2.30 + 0.24 * np.sin(t)], axis=1)[1:-1]]), fill=MID, color="ink", width=1.4)
    t = np.linspace(0, 2 * np.pi, 80)
    c.polygon(np.stack([X + 0.99 * np.cos(t), 2.30 + 0.225 * np.sin(t)], axis=1), fill=FAINT, color="ink", width=1.0)
    for i in range(64):
        a = 2 * np.pi * (i + 0.5) / 64
        s = 0.12 if i % 2 else 0.45
        c.path([(X + s * np.cos(a), 2.30 + s * 0.225 * np.sin(a)), (X + 0.97 * np.cos(a), 2.30 + 0.218 * np.sin(a))], color="ink", width=0.6)
    # the stem again where it meets the gills
    c.polygon([(X - 0.13, 2.27), (X + 0.13, 2.27), (X + 0.126, 1.90), (X - 0.126, 1.90)], fill=CLEAR, color=None)
    for m in (1, -1):
        c.path([(X + 0.13 * m, 2.28), (X + 0.126 * m, 1.90)], color="ink", width=1.3)
    line(c, (X - 0.13, 2.28), (X, 2.255), (X + 0.13, 2.28), width=0.9)
    c.polygon(closed((X - 0.13, 1.88), (X, 1.905), (X + 0.13, 1.88), (X + 0.27, 1.62), (X + 0.16, 1.66), (X + 0.05, 1.60), (X - 0.06, 1.66), (X - 0.17, 1.61), (X - 0.27, 1.63), n=6), fill="white", color="ink", width=1.3)
    for a in (-0.12, 0.0, 0.12):
        c.path([(X + a * 0.7, 1.86), (X + a * 1.35, 1.69)], color="ink", width=0.6)


def pores(c, x, y, r):
    """The underside of another cap, with pores."""
    c.polygon(oval(x, y, r, r * 0.92, n=60), fill=MID, color="ink", width=1.3)
    c.polygon(oval(x, y, r * 0.92, r * 0.85, n=60), fill=FAINT, color="ink", width=0.8)
    for j in range(-9, 10):
        for i in range(-9, 10):
            a, b = (i + 0.5 * (j % 2)) * 0.085, j * 0.074
            if 0.19 < np.hypot(a, b) and np.hypot(a, b / 0.92) < r * 0.86:
                c.circle((x + a, y + b), 0.024, fill=GREY, color=None)
    c.polygon(oval(x, y, 0.15, 0.14, n=30), fill=CLEAR, color="ink", width=1.1)


@figure("l5-10-mushroom-parts", size=(W, H), aspect="equal",
        alt="A mushroom from the side and a little from below, standing in soil with leaves. Labels point to the cap, the gills under it, the ring round the stem, "
            "the stem, and the cup at its foot, half hidden in the soil. At the right a small drawing shows a second cap from below with pores in place of gills.")
def parts(c):
    c.view(0, W, 0, H)
    big(c)
    for y, end, words in ((2.80, (X - 0.80, 2.76), "cap"), (2.02, (X - 0.62, 2.20), "gills"), (1.66, (X - 0.24, 1.70), "ring"), (1.30, (X - 0.15, 1.30), "stem"),
                          (0.52, (X - 0.31, 0.64), "cup")):
        c.path([(0.62, y), end], color="ink", width=0.8)
        say(c, 0.58, y, words, pos="left")
    say(c, 3.10, 0.45, "ground")
    pores(c, 4.42, 2.28, 0.62)
    say(c, 4.42, 1.45, "pores in place")
    say(c, 4.42, 1.26, "of gills")
