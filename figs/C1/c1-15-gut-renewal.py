"""C1, Chapter 15, fig:gut-renewal. A cut through one finger-shaped fold of the gut lining. New cells are born in a
pit at the base, travel up the side, and are shed from the tip by ordered death, all in a few days. Birth is a long
smooth arrow; death is a short blunt arrow ending in a filled dot. Our own schematic, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape

from _c1_15 import CYTO, DNA, KEY, MEMBRANE, blebbing, lead, parcels, w


@figure("c1-15-gut-renewal", size=(w(0.8), 3.4),
        alt="A cut through one finger-shaped fold of the gut lining. The lining is one layer of cells. New cells"
            " are born in the pits at the base, shown dividing. Arrows carry them up the two sides of the fold. At"
            " the tip, old cells round up, undergo apoptosis, and drop off into the gut. A caption notes the trip"
            " takes a few days.")
def gut_renewal(c):
    W, H = w(0.8), 3.4
    inches(c, W, H)
    x, half, low, high = 2.1, 0.5, 0.92, 2.5
    # the surface of the lining: the left pit, the fold, the right pit
    side = [(x - 1.08, 0.86), (x - 1.05, 0.45), (x - 0.95, 0.2), (x - 0.83, 0.2), (x - 0.74, 0.45), (x - 0.71, low - 0.1),
            (x - 0.62, low + 0.12), (x - half, low + 0.35), (x - half, 1.7), (x - half + 0.02, high - 0.4),
            (x - half + 0.14, high - 0.12), (x - 0.18, high)]
    face = shape.resample(shape.spline(np.array(side + [(2 * x - a, b) for a, b in side[::-1]]), 14), n=61)
    back = shape.offset(face, -0.19, closed=False)
    if back[30][1] > face[30][1]:
        back = shape.offset(face, 0.19, closed=False)
    c.polygon(np.vstack([back, [(x + 1.27, 0.0), (x - 1.27, 0.0)]]), color=None, fill=tint("muted", 0.9))
    for i in range(60):
        q = [face[i], face[i + 1], back[i + 1], back[i]]
        pit = face[i][1] < 0.72
        c.polygon([tuple(p) for p in q], color=MEMBRANE, width=0.6, fill=tint(CYTO, 0.6 if pit else 0.82))
        m = np.mean(q, axis=0)
        if pit and i % 3 == 1:            # a cell that divides: two sets of DNA
            t = (face[i + 1] - face[i]) * 0.24
            for s in (-1, 1):
                c.point(tuple(m + s * t), color=DNA, r=1.15)
        else:
            c.point(tuple(m), color=DNA, r=1.35)
    blebbing(c, (x + 0.02, high + 0.24), 0.15, "tip")
    parcels(c, (x + 0.44, high + 0.46), 0.17, "shed")
    for s in (-1, 1):
        c.path([(x + s * 0.63, 1.22), (x + s * 0.63, 2.05)], arrow="->", color=KEY, width=1.5)
    lines(c, (x - 0.75, 1.68), r"travel up,\\a few days", pos="left", align="right", color=KEY)
    lines(c, (0.0, 2.88), r"inside of the gut", pos="right", align="left", color="mutedtext")
    lines(c, (x + 0.7, high + 0.45), r"old cells die\\and drop off", pos="right", align="left")
    lines(c, (0.72, 0.36), r"born here,\\by division", pos="left", align="right")
    lead(c, (0.74, 0.36), (x - 1.17, 0.36))
    lines(c, (x + 0.82, 1.45), r"one layer\\of cells", pos="right", align="left")
    lead(c, (x + 0.84, 1.45), (x + half - 0.06, 1.45))
