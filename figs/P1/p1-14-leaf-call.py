"""P1, Chapter 14, fig:p1-14-leaf-call (section 3). From a bite to a wasp, in the four steps of the mechanism, on a leaf of maize."""

import numpy as np

from _p1_14 import LEAF, bitten, caterpillar, say, sh, w, wasp
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.55
X, Y = 1.29, 0.66
AXIS = sh.spline([(-1.26, -0.52), (-0.75, -0.24), (-0.15, -0.10), (0.50, -0.16), (1.22, -0.44)], 20)
WIDE = np.interp(np.linspace(0, 1, len(AXIS)), [0, 0.2, 0.5, 0.8, 1], [0.26, 0.34, 0.34, 0.20, 0.0])


def maize(c):
    m = sh.normals(AXIS)
    p = np.vstack([AXIS + m * WIDE[:, None] / 2, (AXIS - m * WIDE[:, None] / 2)[::-1]])
    for q, r in (((0.20, 0.055), 0.095), ((0.36, 0.030), 0.09)):
        p = bitten(p, q, r)
    c.polygon(p, fill=LEAF, color="plastid", width=1.0)
    c.path(AXIS[:-3], color="white", width=1.8)
    for k in (-0.28, 0.28):
        c.path((AXIS + m * WIDE[:, None] * k)[:-14] if k < 0 else (AXIS + m * WIDE[:, None] * k)[:40], color="plastid", width=0.5)
    caterpillar(c, [(0.95, -0.175), (0.80, -0.085), (0.63, -0.010), (0.47, 0.045)], 0.105, n=9)


def puffs(c, pts):
    for x, y in pts:
        c.circle((x, y), 0.024, fill="accent", color=None)


@figure("p1-14-leaf-call", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Bite: a green caterpillar on the edge of a maize leaf with a bite mark. Signal: the same leaf with an arrow that runs along the middle vein away from the bite. "
            "Scent: dots leave the leaf in dashed arrows. Wasp: a small dark wasp flies along the dots to the caterpillar.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-X, X, -Y, Y)
        maize(c)
    a.caption = "bite"
    b.spline([(0.18, -0.12), (-0.15, -0.10), (-0.60, -0.19)], color="accent", width=2.2, arrow="->")
    say(b, -0.55, 0.22, "signal along the vein")
    b.caption = "signal"
    for x, y, u, v in ((-0.80, 0.02, -0.98, 0.40), (-0.35, 0.16, -0.45, 0.56), (0.10, 0.18, 0.08, 0.58), (0.72, 0.18, 0.86, 0.52)):
        d.arrow((x, y), (u, v), color="ink", width=0.9, dash="dashed")
    puffs(d, ((-0.72, 0.28), (-0.62, 0.42), (-0.24, 0.32), (-0.16, 0.50), (0.24, 0.34), (0.36, 0.50), (0.56, 0.36), (0.98, 0.32), (0.66, 0.56)))
    d.caption = "scent"
    puffs(e, ((-0.36, 0.40), (-0.18, 0.34), (-0.06, 0.42), (0.08, 0.28), (0.20, 0.36), (0.32, 0.22), (-0.24, 0.50)))
    wasp(e, (-0.80, 0.42), 0.42, deg=-10)
    e.arrow((-0.42, 0.27), (0.24, 0.14), color="ink", width=0.9)
    e.caption = "wasp"
