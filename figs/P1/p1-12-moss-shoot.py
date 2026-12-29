"""P1, Chapter 12, fig:p1-12-moss-shoot (section 1). One moss shoot dry and wet, and a leaf cut across."""

import math

import numpy as np

from _p1_12 import HAP, HAPD, HAPS, capsule, curve, lead, line, moss_leaf, moss_shoot, say, sets, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45


@figure("p1-12-moss-shoot", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three drawings. Panel a: a dry moss shoot with narrow leaves pressed against the stem. Panel b: the same shoot wet, with its leaves spread out, "
            "rhizoids at the foot, and a thin stalk from its tip that carries a capsule with a pointed cap. The leafy shoot and the cap have the colour and the "
            "letter n, the stalk and the capsule the colour and the sign 2n. Panel c: a leaf with a dashed line across it, and below it the "
            "cut edge, one layer of cells with a thicker rib in the middle.")
def shoot(a, b, d):
    for c in (a, b, d):
        c.view(-0.85, 0.85, -0.35, 2.65)
    moss_shoot(a, 0, 0, 1.25, wet=False, leaf=0.40)
    sets(a, 0.30, 0.70)
    a.caption = "dry"
    c = b
    line(c, (0, 1.15), (0.02, 1.6), (0, 2.02), width=2.4)
    line(c, (0, 1.15), (0.02, 1.6), (0, 2.02), width=1.3, color="series4")
    moss_shoot(c, 0, 0, 1.25, leaf=0.40)
    capsule(c, 0, 2.0, 0.36, 90, cap=True)
    say(c, 0.20, 2.42, "cap", pos="right")
    sets(c, -0.22, 2.42)
    say(c, 0.16, 2.08, "capsule", pos="right")
    say(c, 0.10, 1.75, "stalk", pos="right")
    sets(c, -0.22, 1.85, two=True)
    sets(c, -0.52, 1.00)
    lead(c, (0.10, -0.13), (0.24, -0.20))
    say(c, 0.25, -0.24, "rhizoids", pos="right")
    b.caption = "wet"
    c = d
    # a strip of the leaf, one layer of cells, seen from the cut side
    p = curve([(-0.72, 1.05), (-0.35, 1.18), (0.0, 1.06), (0.38, 1.16), (0.72, 1.24)], 121)
    nr = sh.normals(p)
    h = 0.15
    edges = np.linspace(0, 120, 9).astype(int)
    for k, (i, j) in enumerate(zip(edges[:-1], edges[1:], strict=True)):
        fat = 1.7 if k == 3 else 1.0
        up = p[i:j + 1] - nr[i:j + 1] * h * (0.86 + (0.14 + 0.35 * (fat > 1)) * np.sin(np.linspace(0, math.pi, j - i + 1)))[:, None]
        lo = p[i:j + 1] + nr[i:j + 1] * h * (0.86 + (0.14 + 0.35 * (fat > 1)) * np.sin(np.linspace(0, math.pi, j - i + 1)))[:, None]
        c.polygon(np.vstack([up, lo[::-1]]), fill=HAPS, color="ink", width=1.0)
        m = p[(i + j) // 2]
        rs = sh.rng("leaf", k)
        for u, v in ((-0.04, 0.05), (0.04, 0.05), (-0.045, -0.05), (0.045, -0.05), (0.0, 0.0)):
            c.circle((m[0] + u + rs.uniform(-0.008, 0.008), m[1] + v), 0.02, fill=HAPD, color=None)
    say(c, 0, 0.56, "one layer of cells")
    moss_leaf(c, (-0.62, 1.95), 0, 1.24, 0.50, fill=HAPS, width=1.0, rib=False)
    line(c, (-0.62, 1.95), (0.42, 1.95), width=1.6, color="series3")
    c.path([(-0.10, 1.60), (-0.10, 2.32)], color="ink", width=0.9, dash="dashed")
    c.arrow((-0.10, 1.58), (-0.10, 1.38), color="ink", width=0.9)
    sets(c, 0.62, 2.16)
    lead(c, (0.02, 0.88), (-0.07, 0.97))
    say(c, 0.04, 0.80, "rib", pos="right")
    d.caption = "a leaf cut across"
