"""F6, Chapter 6, fig:f6-06-opening-plate (index.md). A coil of a protein and its mirror image.

The coil is the helix (r cos t, r sin t, p t) seen from the front, where y is negative. There the ribbon climbs from the
lower left to the upper right, as in every right-handed helix. The right side is the left side with x turned round, point
by point.
"""

import numpy as np

from _f6_06 import head, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.30
R, PITCH, TURNS, RIB = 0.47, 0.50, 4.25, 0.115


def coil(t):
    """The middle line of the ribbon: x to the right, y up, and the depth, which is negative in front."""
    return np.stack([R * np.cos(t), PITCH * t / (2 * np.pi), R * np.sin(t)], axis=1)


def protein(c, x0, y0, side):
    def q(pts):
        pts = np.asarray(pts, float)
        return np.stack([x0 + side * pts[:, 0], y0 + pts[:, 1]], axis=1)

    tall = PITCH * TURNS
    # the pale cloud that the measurements give, with its contour lines
    cloud = sh.union([sh.blob(0.74, 1.27, 0.05, sh.rng("cloud", 4), power=2.8) + (0.0, tall / 2), sh.blob(0.42, 0.30, 0.07, sh.rng("arm", 2)) + (-0.78, 0.36)], 0.05, 3.0, n=160)
    c.polygon(q(cloud), fill=tint("water", 0.86), color="water", width=0.6)
    for d in (0.055, 0.11):
        c.path(q(sh.offset(cloud, -d)), color=tint("water", 0.45), width=0.5, closed=True, dash="dashed")
    # the ribbon: the far half first, then the near half
    t = np.linspace(0, 2 * np.pi * TURNS, int(40 * TURNS) + 1)
    p = coil(t)
    wide = RIB * np.interp(np.arange(len(t)), [0, 30, len(t) - 31, len(t) - 1], [0.12, 1, 1, 0.12])
    for near in (False, True):
        keep = p[:, 2] < 1e-9 if near else p[:, 2] >= -1e-9
        i = 0
        while i < len(t):
            if not keep[i]:
                i += 1
                continue
            j = i
            while j + 1 < len(t) and keep[j + 1]:
                j += 1
            if j > i:
                a, e = p[i:j + 1, :2], np.stack([np.zeros(j + 1 - i), wide[i:j + 1]], axis=1)
                band = np.vstack([a + e, (a - e)[::-1]])
                c.polygon(q(band), fill=tint("protein", 0.35 if near else 0.80), color="protein", width=0.9)
                if near:
                    c.path(q(a[3:-3] + (0, 0.45 * RIB)), color=tint("protein", 0.70), width=1.3)
            i = j + 1
        if not near:
            continue
    # the side arm: a short chain of balls that leaves the coil at the lower left
    arm = np.array([(-0.47, 0.30), (-0.66, 0.42), (-0.86, 0.33), (-1.03, 0.45)])
    c.path(q(arm), color="protein", width=3.2)
    for i, a in enumerate(q(arm)[1:]):
        c.circle(a, (0.085, 0.085, 0.105)[i], fill=tint("rna", 0.35) if i == 2 else tint("protein", 0.55), color="ink", width=0.8)


@figure("f6-06-opening-plate", size=(W, H), aspect="equal",
        alt="Two drawings of the same protein on the two sides of a dashed line. On the left a chain winds upward as a right-handed coil in a pale cloud, with a side arm at the lower left. On the right stands its mirror image: the "
            "coil is left-handed, and the arm is at the lower right. The left one is marked the molecule, and the right one is marked the mirror image.")
def opening_plate(c):
    c.view(0, W, 0, H)
    m = W / 2
    c.segment((m, 0.12), (m, H - 0.05), color="ink", width=0.9, dash="dashed")
    protein(c, m - 1.22, 0.75, 1)
    protein(c, m + 1.22, 0.75, -1)
    head(c, m - 1.22, 0.20, "the molecule")
    head(c, m + 1.22, 0.20, "the mirror image", color="accent")
