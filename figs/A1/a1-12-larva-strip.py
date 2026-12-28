"""A1, Chapter 12, fig:a1-12-larva-strip (section 3). From the larva with two sides to the young star, after Marc and others 2026."""

import numpy as np

from _a1_12 import CLEAR, CODE, GUT, STAR, at, gut_of, larva, oval, say, starfish, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.75
POUCH = tint("accent", 0.72)


def view(c):
    c.view(-0.63, 0.63, -1.05, 1.22)


def tubes(c, y, s, lobes):
    """The two pouches as tubes beside the stomach, with the lobes on the left one."""
    for m in (-1, 1):
        p = sh.spline(np.array([(0.12, 0.42), (0.21, 0.2), (0.24, -0.08), (0.17, -0.38)]) * np.array([m, 1]), n=8)
        if m < 0:
            nr = sh.normals(p)
            for h in np.linspace(0.23, -0.33, 5)[5 - lobes:]:
                k = int(np.abs(p[:, 1] - h).argmin())
                q = p[k] + nr[k] * (0.055 if (nr[k][0] < 0) else -0.055)
                c.polygon(at(sh.blob(0.078, 0.072, 0, n=30), *(q * s + np.array([0, y])), s), fill="accent", color="ink", width=0.5)
        c.polygon(at(sh.tube(p, np.full(len(p), 0.085)), 0, y, s), fill=POUCH, color="ink", width=0.5)


@figure("a1-12-larva-strip", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four pictures: a small larva with a pouch on each side of its gut and a dashed mirror line; a larger larva with three small lobes on its left tube; a larva with long"
            " arms and five lobes on the left; a young star with five blunt arms on top of the shrunken larva, which holds the ground with three short arms.")
def strip(a, b, c, d):
    for k in (a, b, c, d):
        view(k)
    # two days
    s = 0.62
    a.spline(at([(0, 1.0), (0.3, 0.82), (0.36, 0.4), (0.3, 0.0), (0.38, -0.4), (0.3, -0.82), (0, -0.95), (-0.3, -0.82), (-0.38, -0.4), (-0.3, 0.0), (-0.36, 0.4), (-0.3, 0.82)], 0, 0, s),
             closed=True, fill=CLEAR, color="ink", width=0.7)
    gut_of(a, 0, 0, s)
    for m in (-1, 1):
        a.polygon(at(sh.blob(0.065, 0.12, 0, n=30), 0.17 * m * s, 0.2 * s, s, angle=0), fill=POUCH, color="ink", width=0.5)
    a.segment((0, -0.82), (0, 0.8), color="muted", width=1.0, dash="dashed")
    say(a, 0, 1.0, "one mirror")
    a.caption = "2 days"
    # three weeks
    s = 0.86
    larva(b, 0, 0, s, arm=0.12, band=False, wide=1.32)
    tubes(b, 0, s, 3)
    say(b, -0.46, 1.02, "left")
    b.caption = "3 weeks"
    # forty days
    s = 0.84
    larva(c, 0, 0, s, arm=0.24, band=False, wide=1.16)
    tubes(c, 0, s, 5)
    say(c, -0.46, 1.02, "left")
    c.caption = "40 days"
    # three months
    d.polygon([(-0.63, -1.0), (0.63, -1.0), (0.63, -0.85), (-0.63, -0.85)], fill=tint("muted", 0.7), color=None)
    d.segment((-0.63, -0.85), (0.63, -0.85), color="ink", width=0.8)
    for p in ([(0, -0.35), (-0.16, -0.55), (-0.3, -0.83)], [(0, -0.35), (0.16, -0.55), (0.3, -0.83)], [(0, -0.35), (0, -0.6), (0, -0.83)]):
        q = sh.spline(np.array(p), n=8)
        d.polygon(sh.tube(q, np.linspace(0.17, 0.09, len(q))), fill=CLEAR, color="ink", width=0.7)
    d.spline([(-0.2, 0.25), (-0.24, -0.05), (-0.17, -0.42), (0, -0.5), (0.17, -0.42), (0.24, -0.05), (0.2, 0.25)], closed=True, fill=CLEAR, color="ink", width=0.7)
    starfish(d, 0, 0.35, 0.5, fill="accent", grooves=False, mouth=False, waist=0.6, half=0.17, width=0.8)
    d.caption = "3 months"
