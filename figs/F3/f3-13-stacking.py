"""F3, Chapter 13, fig:f3-13-stacking. The flat rings of DNA stack up the helix, and pair across it."""

import math

import numpy as np
from _f3_13 import base, bond_h
from _f3_kit import CODE, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-13-stacking", size=(4.75, 3.3),
        alt="A side view of a short stretch of DNA. Flat bars lie across the middle of the helix, one above the"
            " next, drawn edge-on so each looks like a thin plate, labelled the flat rings stack face to face. Two"
            " sugar-phosphate backbones run up the two sides as ribbons, joined to the ends of the bars. A small"
            " inset shows one pair from above, a fused ring system and a single ring in one plane, joined at the"
            " centre by short dashed lines, labelled a pair held by hydrogen bonds. A caption reads the flat"
            " aromatic rings stack up the helix and pair across it.")
def stacking(c):
    inch(c)
    n = 8
    for i in range(n):
        y = 1.2 - 0.32 * i
        long_left = i in (0, 2, 3, 6)
        cut = 1.28 if long_left else 0.98
        for x0, x1, big in ((0.5, cut - 0.05, long_left), (cut + 0.05, 1.76, not long_left)):
            c.rounded_rect(x0, y - 0.055, x1, y + 0.055, 0.04, fill=tint("dna" if big else "accent", 0.55), color="ink", width=0.8)
        c.segment((cut - 0.05, y), (cut + 0.05, y), color="accent", width=1.1, dash="dotted")
    for x, s in ((0.4, 1), (1.86, -1)):
        ys = np.linspace(1.42, -1.26, 50)
        c.curve([(x + 0.035 * math.sin(6.0 * y) * s, y) for y in ys], color="muted", width=5.0)
    lines(c, (2.12, 1.02), "the flat rings stack|face to face", pos="right", align="left", gap=0)
    c.segment((2.08, 1.02), (1.78, 0.9), color="muted", width=0.8)
    c.segment((2.08, 1.02), (1.78, 0.6), color="muted", width=0.8)
    c.text((2.12, 0.36), "sugar-phosphate backbone", pos="right", gap=0, color="muted")
    c.segment((2.08, 0.36), (1.93, 0.3), color="muted", width=0.8)
    b = 0.17
    o = (2.95, -0.55)
    u = base(c, o, "A", b, tail="", bare=True)
    v = base(c, (o[0] + 4.07 * b, o[1]), "T", b, tail="", bare=True)
    for i, j in (("N6", "O4"), ("N1", "N3")):
        bond_h(c, u[i], v[j], 0.05)
    c.text((3.35, -1.12), "a pair held by hydrogen bonds", pos="center", color="accent")
    c.text((2.35, -1.52), "the flat aromatic rings stack up the helix and pair across it", pos="center", color="muted")
