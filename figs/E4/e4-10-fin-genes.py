"""E4, Chapter 10, fig:e4-10-fin-genes (06-fingers-and-their-genes.md). The front fin of a zebrafish with and without its hox13 genes, as a scheme."""

import math

import numpy as np

from _e4_10 import CODE, GREY, MANY, PALE, SKIN, bone, curve, fill_of, frame, lead, oval, rod, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.5
PAGE = frame(0, 0, 1)
MID = 1.05
ANG = (24, 9, -7, -24)


def body(p):
    side = curve([(0.2, 2.02), (0.36, 1.6), (0.4, 1.05), (0.36, 0.5), (0.2, 0.08)])
    p.view(0, 2.58, 0, 2.1)
    p.polygon(np.vstack([side, [(0.0, 0.08), (0.0, 2.02)]]), fill=SKIN, color=None)
    p.path(list(side), color="ink", width=0.9)


def spot(r, ang):
    a = math.radians(ang)
    return np.array([0.12 + r * math.cos(a), MID + r * math.sin(a)])


def row(p):
    """The row of four small bones at the root of the fin; it is the same in both."""
    for a, wide in zip(ANG, (0.085, 0.1, 0.115, 0.13), strict=True):
        bone(p, PAGE, rod(spot(0.36, a), spot(0.7, a * 1.05), wide * 0.8, wide), MANY, 0.6)


@figure("e4-10-fin-genes", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two drawings of the front fin of a zebrafish side by side, with the body at the left. Panel a, with hox13: a short row of four small bones, a few tiny ones behind them, and a wide"
            " fan of long rays. Panel b, without hox13: the same row, more small bones behind them, and only very short stumps of rays.")
def genes(a, b):
    body(a)
    ends = [spot(1.66, k) for k in np.linspace(35, -35, 25)]
    a.polygon(np.array([spot(0.8, 34), *ends, spot(0.8, -34)]), fill=PALE, color=None)
    for k in np.linspace(-33, 33, 13):
        p = spot(0.88, k * 0.9)
        for d in (-1.3, 1.3):
            a.path([p, spot(1.25, k * 0.97), spot(1.63, k + d)], color=GREY, width=0.7)
    for k in np.linspace(-28, 28, 6):
        a.polygon(oval(*spot(0.78, k), 0.026, n=16), fill=fill_of(MANY), color="ink", width=0.4)
    row(a)
    say(a, 2.52, 1.95, "long fin rays", pos="left")
    lead(a, (2.0, 1.84), (1.55, 1.5))
    say(a, 0.48, 0.12, "small bones", pos="right")
    lead(a, (0.72, 0.23), (0.62, 0.8))
    a.caption = "with hox13"
    body(b)
    b.polygon(curve([spot(0.72, 38), spot(1.0, 36), spot(1.17, 16), spot(1.2, 0), spot(1.17, -16), spot(1.0, -36), spot(0.72, -38)], n=6), fill=PALE, color=None)
    for k in np.linspace(-34, 34, 12):
        b.path([spot(1.07 - 0.00009 * k * k, k), spot(1.19 - 0.00013 * k * k, k)], color=GREY, width=0.9)
    for r, n, e in ((0.8, 7, 30), (0.91, 7, 29), (1.01, 5, 22)):
        for k in np.linspace(-e, e, n):
            b.polygon(oval(*spot(r, k), 0.045, 0.034, n=20, turn=k), fill=fill_of(MANY), color="ink", width=0.5)
    row(b)
    say(b, 2.52, 1.95, "stumps of rays", pos="left")
    lead(b, (1.6, 1.85), (1.13, 1.42))
    say(b, 0.48, 0.12, "more small bones", pos="right")
    lead(b, (0.98, 0.23), (0.98, 0.7))
    b.caption = "without hox13"
