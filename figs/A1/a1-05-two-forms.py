"""A1, Chapter 5, fig:a1-05-two-forms (01-a-hunter-without-a-head.md). A hydra and a moon jellyfish cut in half, in the layer
colours of the volume."""

import numpy as np

from _a1_05 import CODE, curve, leader, w  # noqa: F401
from _layers import INNER, JELLY, OUTER, inner, swatch
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

H, WA, WB = 3.05, 1.95, 3.15


def both(p, x):
    """A right half from bottom to top, with its mirror image, as one closed outline round the axis x."""
    p = np.asarray(p, float)
    return np.vstack([p, (p * (-1, 1))[::-1]]) + (x, 0)


def polyp_cut(c, x):
    for side in (-1, 1):                                                    # two hollow tentacles
        p = curve((0.18, 1.98), (0.42, 2.2), (0.6, 2.45), (0.62, 2.78)) * (side, 1) + (x, 0)
        c.polygon(sh.tube(p, 0.17), fill=OUTER, color="ink", width=0.7)
        c.polygon(sh.tube(p[:-3], 0.075), fill=INNER, color="ink", width=0.4)
    c.polygon(both(curve((0.3, 0.38), (0.24, 0.5), (0.32, 0.9), (0.36, 1.5), (0.33, 1.9), (0.2, 2.1), (0.1, 2.2)), x), fill=OUTER, color="ink", width=0.8)
    c.polygon(both(curve((0.16, 0.5), (0.17, 0.56), (0.24, 0.9), (0.28, 1.5), (0.25, 1.88), (0.15, 2.05), (0.085, 2.17)), x), fill=JELLY, color="ink", width=0.4)
    a = both(curve((0.13, 0.53), (0.145, 0.6), (0.215, 0.92), (0.255, 1.5), (0.225, 1.86), (0.13, 2.03), (0.08, 2.18)), x)
    b = both(curve((0.04, 0.66), (0.055, 0.7), (0.12, 0.98), (0.155, 1.5), (0.13, 1.82), (0.05, 1.98), (0.04, 2.24)), x)
    inner(c, a, b)
    c.polygon([(x - 0.04, 2.17), (x + 0.04, 2.17), (x + 0.04, 2.27), (x - 0.04, 2.27)], fill="white", color="white", width=0.8)
    c.segment((x - 0.7, 0.38), (x + 0.7, 0.38), color="ink", width=1.0)


def medusa_cut(c, x):
    y0 = 1.3
    for side in (-1, 1):
        for k, d in enumerate((1.3, 1.2)):
            p = curve((d, y0 + 0.02), (d + 0.03, y0 - 0.2), (d - 0.03, y0 - 0.4), (d + 0.02, y0 - 0.56)) * (side, 1) + (x, 0)
            c.polygon(sh.tube(p, 0.055), fill=OUTER, color="ink", width=0.5)
    under = [(0.13, 0.62), (0.13, 1.0), (0.2, 1.3), (0.5, 1.45), (0.95, 1.42), (1.22, 1.27)]
    top = [(1.36, 1.3), (1.33, 1.55), (1.1, 1.98), (0.68, 2.26), (0.25, 2.37), (0.0, 2.38)]
    c.polygon(both(np.vstack([curve(*under), curve(*top)]), x), fill=OUTER, color="ink", width=0.8)
    under = [(0.09, 0.62), (0.085, 1.0), (0.15, 1.36), (0.5, 1.51), (0.95, 1.48), (1.21, 1.34)]
    top = [(1.29, 1.36), (1.26, 1.54), (1.05, 1.92), (0.65, 2.19), (0.25, 2.3), (0.0, 2.31)]
    c.polygon(both(np.vstack([curve(*under), curve(*top)]), x), fill=JELLY, color="ink", width=0.4)
    a = both(np.vstack([curve((0.085, 0.62), (0.08, 1.0), (0.14, 1.4), (0.5, 1.53), (0.95, 1.5), (1.17, 1.4)),
                        curve((1.17, 1.46), (0.95, 1.58), (0.5, 1.66), (0.3, 1.8), (0.12, 1.85), (0.0, 1.86))]), x)
    b = both(np.vstack([curve((0.035, 0.56), (0.035, 1.0), (0.09, 1.46), (0.5, 1.575), (0.95, 1.53), (1.1, 1.45)),
                        curve((1.1, 1.455), (0.95, 1.55), (0.5, 1.615), (0.27, 1.735), (0.1, 1.785), (0.0, 1.79))]), x)
    inner(c, a, b, cells=0.09)
    c.polygon([(x - 0.034, 0.63), (x + 0.034, 0.63), (x + 0.034, 0.53), (x - 0.034, 0.53)], fill="white", color="white", width=0.8)


@figure("a1-05-two-forms", size=(w(1), 3.5), panels=2, ratios=(WA, WB),
        alt="Panel a: a hydra cut in half, a tall tube with outer layer, thin jelly and inner layer round a gut that opens at the"
            " mouth on top between tentacles. Panel b: a moon jellyfish cut in half, a flat bell with thick jelly, the mouth on a"
            " stalk below, tentacles at the edge. Legend: outer layer, jelly, inner layer.")
def two_forms(a, b):
    a.view(0, WA, 0, H)
    x = 0.82
    polyp_cut(a, x)
    a.text((x, 2.88), "\\strut mouth")
    leader(a, (x, 2.77), (x, 2.3))
    a.text((1.5, 1.4), "\\strut gut", pos="right", gap=0)
    leader(a, (1.47, 1.4), (x + 0.05, 1.4))
    a.text((x, 0.2), "\\strut foot")
    a.caption = "a hydra, a polyp"
    b.view(0, WB, 0, H)
    x = 1.58
    medusa_cut(b, x)
    b.text((0.55, 2.72), "\\strut gut")
    leader(b, (0.62, 2.6), (x - 0.1, 1.72))
    b.text((2.55, 2.72), "\\strut jelly")
    leader(b, (2.5, 2.6), (x + 0.5, 2.0))
    b.text((x + 0.35, 0.68), "\\strut mouth", pos="right", gap=0)
    leader(b, (x + 0.32, 0.67), (x + 0.06, 0.58))
    b.text((0.02, 0.62), "\\strut tentacle", pos="right", gap=0)
    for k, (kind, name) in enumerate((("outer", "outer layer"), ("jelly", "jelly"), ("inner", "inner layer"))):
        u = (0.02, 1.08, 2.02)[k]
        swatch(b, u, 0.2, kind)
        b.text((u + 0.31, 0.2), "\\strut " + name, pos="right", gap=0)
    b.caption = "a moon jellyfish, a medusa"
