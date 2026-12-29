"""B1, Chapter 12, fig:b1-12-phage-strip (section 5). One cell of E. coli and phage T4 in four steps: 0.62 inch is a micrometre, the phage twice that."""

import math

import numpy as np

from _b1_12 import CODE, curve, oval, phage, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.05
UM = 0.62
NM = 2 * UM / 1000
X = -0.26                         # the middle line of the cell
LONG, WIDE = 2.4 * UM, 0.92 * UM
R = WIDE / 2
SKIN = tint("ink", 0.80)


def cell(c, at=(X, 0.0)):
    p = sh.capsule(LONG, WIDE, 160)
    c.polygon(sh.place(p, at, 90), fill=SKIN, color="ink", width=2.0)


def loop(c, dx=0.0):
    """The ring of cell DNA, folded."""
    t = np.linspace(0, 2 * math.pi, 400, endpoint=False)
    r = 1 + 0.42 * np.sin(9 * t + 0.6) + 0.10 * np.sin(4 * t)
    pts = np.stack([0.125 * r * np.cos(t), 0.40 * r * np.sin(t)], axis=1) + (X + dx, 0.0)
    c.path(pts, color="dna", width=1.0, closed=True)


@figure("b1-12-phage-strip", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels with the same rod-shaped cell. Panel a: a phage stands with its legs on the skin of the cell, and the ring of cell DNA lies inside. "
            "Panel b: the tail is short, and a thread of phage DNA enters the cell while the empty-going head stays outside. Panel c: inside the cell lie empty "
            "heads, tails and full phages, and the ring of cell DNA is in pieces. Panel d: the wall is open at one side and many phages leave.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-0.62, 0.62, -0.80, 0.80)
    kw = dict(width=0.6, leg_width=0.7)
    # a
    cell(a)
    loop(a)
    phage(a, X + R + 0.036, 0.16, NM, -90, **kw)
    a.caption = "bind"
    # b
    cell(b)
    loop(b, -0.05)
    b.spline(curve([(X + R + 0.01, 0.16), (X + R - 0.07, 0.17), (X + R - 0.11, 0.08), (X + R - 0.05, 0.0), (X + R - 0.10, -0.09), (X + R - 0.05, -0.18)], 60), color="accent", width=1.5)
    phage(b, X + R + 0.024, 0.16, NM, -90, short=True, full=False, **kw)
    h = X + R + 0.024 + (13.5 + 42 + 3) * NM
    b.spline([(h + 0.01, 0.16), (h + 0.05, 0.18), (h + 0.08, 0.15), (h + 0.05, 0.13)], color="accent", width=1.2)
    b.caption = "enter"
    # c
    cell(d)
    for x, y, t in ((-0.13, 0.40, 60), (0.12, 0.14, 100), (-0.15, -0.20, 80), (0.14, -0.30, 20), (0.00, 0.60, 10)):
        s = np.linspace(-0.045, 0.045, 24)
        d.path(sh.place(np.stack([s, 0.012 * np.sin(s * 140)], axis=1), (X + x, y), t), color="dna", width=1.0)
    for x, y, t in ((0.03, 0.25, 8), (-0.13, -0.02, -14), (0.03, -0.60, 6)):
        phage(d, X + x, y, NM, t, legs="up", stripes=False, width=0.6, leg_width=0.4)
    hd = np.array([(0, 60), (43, 30), (43, -30), (0, -60), (-43, -30), (-43, 30)]) * NM
    for x, y, t in ((0.15, -0.06, 20), (-0.15, -0.38, 50), (0.13, -0.48, 0)):
        d.polygon(sh.place(hd, (X + x, y), t), fill="white", color="ink", width=0.6)
    for x, y, t in ((0.02, -0.14, 60), (0.08, -0.22, -20), (-0.18, 0.22, 20)):
        d.polygon(sh.place(np.array([(-12, -46), (12, -46), (12, 46), (-12, 46)]) * NM, (X + x, y), t), fill=tint("accent", 0.80), color="ink", width=0.6)
    d.caption = "build"
    # d
    p = sh.resample(sh.place(sh.capsule(LONG, WIDE, 160), (X, 0), 90), n=240, closed=True)
    e.polygon(p, fill=SKIN, color=None)
    keep = ~((p[:, 0] > X + R * 0.9) & (np.abs(p[:, 1] - 0.02) < 0.24))
    k = int(np.argmin(keep))
    q, kk = np.roll(p, -k, axis=0), np.roll(keep, -k)
    e.path(q[kk], color="ink", width=2.0)
    e.polygon([(X + R - 0.02, -0.22), (X + R + 0.02, -0.22), (X + R + 0.02, 0.26), (X + R - 0.02, 0.26)], fill="white", color=None)
    for x, y, t in ((-0.10, 0.28, -60), (-0.12, -0.12, -100), (-0.02, -0.52, -20)):
        phage(e, X + x, y, NM, t, legs="up", stripes=False, width=0.6, leg_width=0.4)
    for x, y, t in ((-0.06, 0.05, -85), (0.24, 0.36, -50), (0.30, 0.10, -110), (0.14, -0.20, -120), (0.34, -0.42, -60), (0.12, 0.48, -20)):
        phage(e, x, y, NM, t, legs="up", stripes=False, width=0.6, leg_width=0.4)
    e.caption = "burst"
