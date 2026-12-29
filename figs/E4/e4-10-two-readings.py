"""E4, Chapter 10, fig:e4-10-two-readings (05-tracks-in-a-quarry.md). One row of pits, read as the steps of a tetrapod and as the marks of the fins of a fish."""

import math

import numpy as np

from _e4_10 import CODE, MUD, curve, oval, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 1.95
MID = 1.02
XS = (0.3, 0.92, 1.54, 2.16)
BIG, FAR = 0.27, 0.47           # the distance of the large and of the small pits from the midline


def slab(p):
    p.view(0, 2.58, 0.24, 1.8)
    p.polygon([(0, 0.26), (2.58, 0.26), (2.58, 1.78), (0, 1.78)], fill=tint("muted", 0.86), color=None)
    for x in XS:
        for sgn in (-1, 1):
            for y, dx, a, b in ((BIG, 0.0, 0.115, 0.085), (FAR, 0.13, 0.062, 0.05)):
                q = oval(x + dx, MID + sgn * y, a, b, turn=8 * sgn)
                p.polygon(q, fill=tint("ink", 0.62), color="ink", width=0.9)


def ghost(p, pts, closed=False, width=1.1):
    p.path(list(pts), color="ink", width=width, dash="dashed", closed=closed)


def foot(p, x, y, r, ang, n):
    """The digits of a foot at (x, y), as short dashed strokes in a fan."""
    for k in np.linspace(-55, 55, n):
        a = math.radians(ang + k)
        d = np.array([math.cos(a), math.sin(a)])
        ghost(p, [np.array([x, y]) + 0.55 * r * d, np.array([x, y]) + 1.55 * r * d], width=1.0)


@figure("e4-10-two-readings", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two panels show the same row of oval pits from above, large ones near the midline and small ones further out, in left and right pairs. Panel a: an animal with four limbs and"
            " digits drawn in dashed outline over them, its feet on the pits. Panel b: a fish with paired fins in dashed outline over the same pits, its body bent in a curve, its fins on the"
            " pits.")
def two(a, b):
    for p in (a, b):
        slab(p)
    # the animal with limbs: hind feet on the large pits of the second pair, front feet on the small pits of the third
    k = np.linspace(0, 1, 60)
    mid = np.stack([0.1 + 2.3 * k, MID + 0.0 * k], axis=1)
    half = np.interp(k, [0, 0.15, 0.32, 0.42, 0.55, 0.66, 0.72, 0.8, 0.9, 0.97, 1], [0.004, 0.035, 0.09, 0.13, 0.15, 0.13, 0.1, 0.14, 0.13, 0.07, 0.01])
    ghost(a, sh.tube(mid, 2 * half), closed=True)
    for sgn in (-1, 1):
        foot(a, 0.92, MID + sgn * BIG, 0.13, 62 * sgn, 6)
        foot(a, 1.67, MID + sgn * FAR, 0.085, 50 * sgn, 6)
        ghost(a, curve([(0.86, MID + sgn * 0.1), (0.87, MID + sgn * 0.17), (0.88, MID + sgn * 0.21)], n=4))
        ghost(a, curve([(1.02, MID + sgn * 0.13), (1.04, MID + sgn * 0.2), (0.98, MID + sgn * 0.25)], n=4))
        ghost(a, curve([(1.62, MID + sgn * 0.13), (1.6, MID + sgn * 0.3), (1.64, MID + sgn * 0.42)], n=4))
        ghost(a, curve([(1.74, MID + sgn * 0.11), (1.74, MID + sgn * 0.3), (1.72, MID + sgn * 0.42)], n=4))
        a.circle((2.13, MID + sgn * 0.075), 0.022, fill="ink", color=None, n=16)
    a.caption = "an animal with digits"
    # the fish: the body in a curve
    mid = curve([(0.2, MID + 0.17), (0.48, MID + 0.06), (0.85, MID - 0.1), (1.25, MID - 0.06), (1.65, MID + 0.04), (2.35, MID + 0.02)], n=12)
    k = np.linspace(0, 1, len(mid))
    half = np.interp(k, [0, 0.12, 0.3, 0.5, 0.7, 0.85, 0.95, 1], [0.03, 0.045, 0.09, 0.13, 0.14, 0.11, 0.05, 0.005])
    ghost(b, sh.tube(mid, 2 * half), closed=True)
    ghost(b, curve([(0.22, MID + 0.21), (0.1, MID + 0.4), (0.12, MID + 0.23), (0.05, MID + 0.05), (0.19, MID + 0.13)], n=5))
    for sgn in (-1, 1):
        ghost(b, curve([(1.68, MID + sgn * 0.15 + 0.03), (1.72, MID + sgn * 0.3), (1.76, MID + sgn * 0.5), (1.64, MID + sgn * 0.57), (1.5, MID + sgn * 0.42), (1.53, MID + sgn * 0.13 + 0.02)], n=6))
        for q in ((1.73, 0.5), (1.65, 0.52), (1.57, 0.45)):
            ghost(b, [(1.61, MID + sgn * 0.27), (q[0], MID + sgn * q[1])], width=0.7)
        ghost(b, curve([(1.02, MID + sgn * 0.12 - 0.08), (1.06, MID + sgn * 0.26 - 0.03), (0.95, MID + sgn * 0.36), (0.84, MID + sgn * 0.3), (0.86, MID + sgn * 0.1 - 0.09)], n=6))
        b.circle((2.14, MID + 0.02 + sgn * 0.06), 0.022, fill="ink", color=None, n=16)
    b.caption = "a fish with paired fins"


