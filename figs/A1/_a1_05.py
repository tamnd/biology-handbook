"""Helpers shared by the figures of A1, Chapter 5, "Jellyfish, corals and anemones".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper. A jellyfish and a polyp from
outside have the clear blue of the water family. A cut has the layer colours of the volume, and then no accent."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

CLEAR = tint("water", 0.78)
CLEARER = tint("water", 0.9)
FLESH = tint("membrane", 0.55)
STONE = tint("muted", 0.62)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(pts, (x, y), angle, s, mirror)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def leader(c, p, q):
    c.segment(p, q, color="muted", width=0.6)


def ellipse(a, b, n=36, x=0.0, y=0.0):
    """The outline of an ellipse with the half axes a and b."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def curve(*pts, n=8):
    return sh.spline(np.array(pts, float), n=n)


def bell(c, x, y, s, threads=15, arms=True, long=0.42, edge=0.8, fill=None):
    """A true jellyfish from the side and a little from below: a dome of the half width s, with its rim at the height y."""
    t = np.linspace(0, np.pi, 40)
    dome = np.stack([np.cos(t), 0.8 * np.sin(t) ** 0.85], axis=1)
    rim = np.linspace(np.pi, 2 * np.pi, 40)
    front = np.stack([np.cos(rim), 0.16 * np.sin(rim)], axis=1)
    if arms:
        for d, e in ((-0.2, -0.32), (0.2, 0.32), (-0.07, -0.1), (0.07, 0.1)):
            p = curve((d, 0.05), (d * 1.1, -0.35), (e * 1.2, -0.72), (e * 1.3, -0.98))
            q = sh.tube(sh.resample(p, n=70), 0.1 + 0.035 * np.sin(np.linspace(0, 34, 70)))
            c.polygon(at(q, x, y, s), fill=CLEARER, color="ink", width=0.45)
    c.polygon(at(np.vstack([dome, front]), x, y, s), fill=fill or CLEAR, color="ink", width=edge)
    c.path(at(np.stack([np.cos(rim), -0.16 * np.sin(rim)], axis=1), x, y, s), color="muted", width=0.45)
    for k in np.linspace(1.5, 37.5, threads):
        a = np.pi + np.pi * k / 39
        p = np.array([np.cos(a), 0.16 * np.sin(a)])
        q = curve(p, p + (0.03, -0.35 * long), p + (-0.03, -0.7 * long), p + (0.02, -long), n=5)
        c.path(at(q, x, y, s), color="ink", width=0.45)


def rings(c, x, y, s, width=0.7, color="ink"):
    """The four horseshoes that one sees through the bell of a moon jellyfish from the side."""
    for d, k in ((-0.36, 1), (-0.12, 1.15), (0.12, 1.15), (0.36, 1)):
        c.path(at(curve((d - 0.09, 0.28), (d - 0.08, 0.36 * k), (d, 0.42 * k), (d + 0.08, 0.36 * k), (d + 0.09, 0.28)), x, y, s),
               color=color, width=width)


def polyp(c, x, y, s, arms=7, tall=1.0, reach=0.55, fill=None, edge=0.8, stem=0.14, cup=0.3, angle=0.0, thick=0.0):
    """A polyp from outside with its foot at (x, y); it is about 1.5 s high with its arms."""
    def put(p):
        return at(np.asarray(p, float), x, y, s, angle=angle)
    span = np.linspace(-1, 1, arms)
    for u in span:
        q = curve((u * cup * 0.85, tall - 0.02), (u * (cup + 0.18), tall + 0.24 - 0.1 * abs(u)),
                  (u * (cup + 0.28) + 0.03, tall + reach * (1 - 0.45 * abs(u))))
        if thick:
            c.polygon(put(sh.tube(q, np.linspace(thick, thick * 0.5, len(q)))), fill=fill or CLEAR, color="ink", width=0.5)
        else:
            c.path(put(q), color="ink", width=0.8)
    side = curve((stem * 1.35, 0), (stem, 0.12), (stem, tall * 0.4), (cup, tall * 0.8), (cup, tall))
    c.polygon(put(np.vstack([side, [(0.1, tall + 0.09), (-0.1, tall + 0.09)], (side * (-1, 1))[::-1]])), fill=fill or CLEAR, color="ink",
              width=edge)


def hydra(c, x, y, s, bud=True, fill=None):
    """A hydra with its foot at (x, y), about 1.5 s high, with a bud on its side."""
    if bud:
        polyp(c, x + 0.05 * s, y + 0.36 * s, 0.42 * s, arms=3, tall=0.75, reach=0.4, stem=0.12, cup=0.13, angle=-58, fill=fill, edge=0.6)
    polyp(c, x, y, s, arms=6, tall=0.95, reach=0.6, stem=0.09, cup=0.13, fill=fill)


def coral(c, x, y, s, fill=STONE, dots=True, edge=0.8):
    """A branched coral with its foot at (x, y), about 1.1 s high, with polyps on its tips."""
    arms = [((0, 0), (0.0, 0.4), (-0.03, 0.72), (0.02, 1.02), 0.24), ((0, 0.25), (-0.25, 0.48), (-0.42, 0.62), (-0.5, 0.88), 0.18),
            ((0, 0.3), (0.24, 0.45), (0.4, 0.62), (0.48, 0.9), 0.18), ((-0.03, 0.6), (-0.14, 0.75), (-0.2, 0.86), (-0.2, 0.98), 0.14),
            ((0.02, 0.55), (0.14, 0.72), (0.23, 0.84), (0.24, 1.0), 0.14)]
    outs = []
    for a in arms:
        p = curve(*a[:4])
        outs.append(sh.tube(p, np.linspace(a[4] * 1.25, a[4], len(p)), n=60))
    for o in outs:                                                       # edges first, then the fills, so that the branches join
        c.polygon(at(o, x, y, s), fill="ink", color="ink", width=edge * 2)
    for o in outs:
        c.polygon(at(o, x, y, s), fill=fill, color=None)
    if dots:
        for u, v in ((0.02, 1.02), (-0.5, 0.88), (0.48, 0.9), (-0.2, 0.98), (0.24, 1.0), (0.03, 0.75), (-0.33, 0.57), (0.32, 0.56),
                     (0.0, 0.45), (-0.02, 0.22), (0.1, 0.32)):
            px, py = x + u * s, y + v * s
            c.circle((px, py), 0.052 * s, color="ink", width=0.5, fill="white", n=20)
            c.circle((px, py), 0.016 * s, color=None, fill="ink", n=10)


def capsule(c, x, y, s, lid=True, coil=True, points=True, fill=None):
    """A loaded stinging capsule with its middle at (x, y) and the half height s."""
    c.polygon(at(ellipse(0.62, 1.0), x, y, s), fill=fill or tint("accent", 0.72), color="ink", width=1.0)
    if coil:
        t = np.linspace(0, 1, 160)
        p = np.stack([0.42 * np.cos(2 * np.pi * 5 * t) * (1 - 0.25 * abs(2 * t - 1)), -0.72 + 0.95 * t + 0.05 * np.sin(2 * np.pi * 5 * t)], axis=1)
        c.path(at(p, x, y, s), color="ink", width=0.7)
    if points:
        for d in (-0.1, 0.0, 0.1):
            c.polygon(at([(d - 0.055, 0.32), (d + 0.055, 0.32), (d * 0.4, 0.84)], x, y, s), fill="ink", color=None)
    if lid:
        c.polygon(at(curve((-0.24, 0.93), (-0.1, 1.08), (0.1, 1.08), (0.24, 0.93), n=5), x, y, s), fill="white", color="ink", width=0.8)


def bolt(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
