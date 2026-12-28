"""F12, Chapter 8, fig:f12-08-crack (01-a-plant-in-a-crack.md). A pavement cut open under a dandelion."""

import numpy as np

from _f12_08 import CRUMB, EARTH, ROOT, SAND, SLAB, SOIL, STONE, WATER, curve, dandelion, lead, rect, say, stroke, tint, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
R = 4.02                                    # the right end of the layers
TOP, S1, S2, S3 = 2.12, 1.80, 1.50, 0.92    # the surface, and the lower edges of the slabs, the sand and the stones
X, G = 2.02, 0.17                           # the joint and its width


@figure("f12-08-crack", size=(W, H), aspect="equal",
        alt="A section through a pavement. A dandelion with a flat ring of leaves and one yellow flower stands in the joint between two grey slabs. Below the slabs lie sand, "
            "broken stone and brown earth. One thick root goes straight down through all of them, and thin side roots spread out in the sand. Blue arrows show rain that runs over the slabs into the joint.")
def crack(c):
    c.view(0, W, 0, H)
    rect(c, 0, 0.02, R, S3, tint(EARTH, 0.45))
    rect(c, 0, S3, R, S2, tint(EARTH, 0.72))
    rs = sh.rng("stones", 8)
    for row, y in enumerate((1.04, 1.21, 1.38)):
        for k in range(17):
            x = 0.13 + 0.243 * k + (0.12 if row == 1 else 0) + rs.uniform(-0.02, 0.02)
            if x > R - 0.11 or abs(x - X) < 0.15:
                continue
            c.polygon(sh.blob(0.105, 0.075, rough=0.18, rs=rs, n=8) + [x, y], fill=STONE, color="ink", width=0.5)
    rect(c, 0, S2, R, S1, SAND)
    for k in range(120):
        x, y = rs.uniform(0.04, R - 0.04), rs.uniform(S2 + 0.03, S1 - 0.03)
        c.circle((x, y), 0.008, fill=CRUMB, color=None)
    rect(c, X - G / 2, S1, X + G / 2, TOP - 0.02, SOIL)
    rect(c, 0, S1, X - G / 2, TOP, SLAB, "ink", 0.9)
    rect(c, X + G / 2, S1, R, TOP, SLAB, "ink", 0.9)
    # the roots
    main = curve([(X, TOP), (X, 1.75), (X - 0.02, 1.2), (X + 0.02, 0.7), (X, 0.16)], 60)
    side = []
    for i, m, long, drop in ((17, 1, 0.80, 0.10), (18, -1, 0.95, 0.12), (21, 1, 1.25, 0.05), (22, -1, 0.60, 0.05), (45, 1, 0.42, 0.20), (50, -1, 0.36, 0.16)):
        a = main[i]
        side.append(curve([a, a + [m * long * 0.4, -drop * 0.25], a + [m * long, -drop]], 25))
    for p in side:
        stroke(c, p, "ink", 2.6)
    n = np.linspace(0.070, 0.012, 60)
    c.polygon(np.vstack([np.stack([main[:, 0] + n, main[:, 1]], 1)[::4], np.stack([main[:, 0] - n, main[:, 1]], 1)[::-4]]), fill=ROOT, color="ink", width=0.9)
    for p in side:
        stroke(c, p, ROOT, 1.5)
    dandelion(c, X, TOP + 0.02, 0.66, 0.88)
    # rain on the slabs
    for m in (1, -1):
        for d in (0.92, 1.45):
            c.arrow((X + m * (d + 0.36), TOP + 0.10), (X + m * d, TOP + 0.10), color=WATER, width=1.7)
    for x, y in ((0.35, 2.75), (0.62, 2.98), (0.90, 2.70), (3.15, 2.72), (3.42, 2.98), (3.70, 2.75)):
        c.path([(x, y), (x - 0.05, y - 0.17)], color=WATER, width=1.7)
    say(c, 0.62, 3.24, "rain")
    # the names of the layers
    for y, words in (((TOP + S1) / 2, "a slab"), ((S1 + S2) / 2, "sand"), ((S2 + S3) / 2, "broken stone"), (0.62, "earth"), (0.24, "the root")):
        say(c, R + 0.10, y, words, pos="right")
    lead(c, (R + 0.12, 0.24), (X + 0.05, 0.24))
