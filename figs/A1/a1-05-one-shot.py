"""A1, Chapter 5, fig:a1-05-one-shot (03-the-stinging-cell.md). A stinging capsule of a hydra in four states, with times after
nuchter2006 and holstein1984."""

import numpy as np

from _a1_05 import CLEARER, CODE, at, capsule, curve, ellipse, leader, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = 1.25, 2.72
X, Y, SKIN = 0.55, 0.98, 1.86


def prey(c, hole=False):
    c.polygon([(0.03, SKIN), (W - 0.03, SKIN), (W - 0.03, H - 0.2), (0.03, H - 0.2)], fill=tint("muted", 0.82), color=None)
    if hole:
        c.segment((0.03, SKIN), (X - 0.07, SKIN), color="ink", width=2.4)
        c.segment((X + 0.07, SKIN), (W - 0.03, SKIN), color="ink", width=2.4)
    else:
        c.segment((0.03, SKIN), (W - 0.03, SKIN), color="ink", width=2.4)


def cell(c, y=Y):
    c.polygon(at(sh.blob(0.47, 0.72, rough=0, n=50, power=2.6), X, 0.86), fill=CLEARER, color="ink", width=0.7)
    c.circle((X + 0.02, 0.35), 0.125, color="ink", width=0.6, fill=tint("rna", 0.7), n=30)


def points(c, y, open_=0.0):
    for d in (-1, 0, 1):
        c.polygon([(X + 0.03 * d - 0.025, y), (X + 0.03 * d + 0.025, y), (X + (0.012 + open_) * d, y + 0.26 - 0.03 * abs(d))], fill="ink", color="ink", width=0.3)


def lid(c):
    c.polygon(at(curve((-0.11, 0.0), (-0.05, 0.06), (0.05, 0.06), (0.11, 0.0), n=5), X + 0.23, Y + 0.5, angle=-65), fill="white", color="ink", width=0.8)


@figure("a1-05-one-shot", size=(w(1), 3.6), panels=PANELS, cols=4,
        alt="Four panels show a stinging cell under the skin of a prey. Loaded, 0 ms: a closed oval capsule with points and a coiled"
            " thread. Struck, 0.0007 ms: the points have broken through the skin. Turned out, within 3 ms: a long thread enters the"
            " prey. Empty, afterwards: a shrunken capsule with the empty thread outside.")
def one_shot(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
    prey(a)
    cell(a)
    capsule(a, X, Y, 0.42)
    a.text((W / 2, H - 0.08), "\\strut 0 ms")
    a.text((W / 2, 2.2), "\\strut prey")
    a.caption = "loaded"
    prey(b, hole=True)
    cell(b)
    capsule(b, X, Y, 0.41, lid=False, points=False)
    b.polygon([(X - 0.045, Y + 0.36), (X + 0.045, Y + 0.36), (X + 0.045, SKIN - 0.1), (X - 0.045, SKIN - 0.1)], fill="white", color="ink", width=0.7)
    points(b, SKIN - 0.1)
    lid(b)
    b.text((W / 2, H - 0.08), "\\strut 0.0007 ms")
    b.caption = "struck"
    prey(d, hole=True)
    cell(d)
    capsule(d, X, Y, 0.38, lid=False, points=False, coil=False)
    line = curve((X, Y + 0.32), (X, 1.6), (X, 1.86), (X + 0.02, 2.02), (X + 0.2, 2.1), (X + 0.34, 2.2), (X + 0.2, 2.34), (X - 0.05, 2.28), (X - 0.27, 2.34))
    d.path(line, color="ink", width=3.4)
    d.path(line, color=tint("accent", 0.35), width=2.0)
    for s in (-1, 1):
        d.polygon([(X + 0.03 * s, 1.9), (X + 0.03 * s, 2.0), (X + 0.17 * s, 1.93)], fill="ink", color=None)
    lid(d)
    d.text((W / 2, H - 0.08), "\\strut up to 3 ms")
    d.caption = "turned out"
    prey(e, hole=True)
    cell(e)
    e.polygon(at(ellipse(0.17, 0.27), X, 0.88), fill="white", color="ink", width=1.0)
    line = curve((X, 1.13), (X, 1.45), (X + 0.1, 1.66), (X + 0.3, 1.7), (X + 0.45, 1.58), (X + 0.52, 1.4), (X + 0.56, 1.2))
    e.path(line, color="ink", width=2.6)
    e.path(line, color="white", width=1.3)
    e.text((W / 2, H - 0.08), "\\strut afterwards")
    e.caption = "empty"
