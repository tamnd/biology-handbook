"""F2, Chapter 4, fig:scale-ladder. Shape matters at every scale. The bend of a water molecule, the kink in a fat
tail, the fold of a protein and the twist of DNA are all shapes in space. Not to scale."""

import math

from _f2_04 import w  # noqa: F401
from bhb.figlib import bio, figure

HALF = math.radians(104.5) / 2


@figure("f2-04-scale-ladder", size=(w(1), 2.5),
        alt="Four icons in a row, not to scale. One, a bent water molecule. Two, a fat chain with a kink where a"
            " double bond bends it. Three, a folded protein drawn as a looping ribbon. Four, a short stretch of the"
            " DNA double helix. A label under all four reads shape in space.")
def scale_ladder(c):
    # 1: bent water
    x = 0.0
    o = (x, 0.2)
    for s in (-1, 1):
        h = (o[0] + s * 0.6 * math.sin(HALF), o[1] - 0.6 * math.cos(HALF))
        c.segment(o, h, color="ink", width=1.2)
        c.circle(h, 0.13, fill="light", color="ink", width=0.8)
    c.circle(o, 0.22, fill="energy", color="ink", width=1.0)
    c.text((x, -1.1), "water", pos="below")

    # 2: a fat tail with a kink
    x = 3.0
    pts = [(x - 0.1, 0.9), (x, 0.5), (x - 0.1, 0.1), (x + 0.4, -0.2), (x + 0.1, -0.7), (x + 0.2, -1.1)]
    c.spline(pts, color="membrane", width=2.2)
    c.circle((x - 0.1, 1.0), 0.18, fill="signal", color="ink", width=0.8)
    c.text((x + 0.65, -0.2), "kink", pos="right")
    c.text((x, -1.5), "a fat tail", pos="below")

    # 3: a folded protein ribbon
    x = 6.0
    ribbon = [(x - 0.7, -0.6), (x - 0.4, 0.4), (x + 0.3, 0.7), (x + 0.6, -0.1), (x + 0.1, -0.6),
              (x - 0.2, 0.1), (x + 0.3, 0.3)]
    c.spline(ribbon, color="protein", width=2.4)
    c.text((x, -1.4), "a protein", pos="below")

    # 4: DNA double helix (schematic)
    x = 9.0
    for s in (-1, 1):
        strand = [(x + s * 0.4 * math.sin(t), 0.9 - 0.3 * t) for t in [i * 0.5 for i in range(7)]]
        c.spline(strand, color="dna", width=2.0)
    for i in range(1, 6):
        y = 0.9 - 0.3 * (i * 0.5)
        c.segment((x - 0.4 * math.sin(i * 0.5), y), (x + 0.4 * math.sin(i * 0.5), y), color="muted", width=0.8)
    c.text((x, -1.4), "DNA", pos="below")

    bio.not_to_scale(c, (4.5, -2.1))
    c.text((4.5, 1.55), "shape in space", pos="center")
