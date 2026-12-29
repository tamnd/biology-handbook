"""P1, Chapter 4, fig:p1-04-summary (summary.md). Three panels: the tip, the pieces, the order."""

import math

import numpy as np

from _p1_04 import SOFT, STEM, WOOD, YOUNG, blade, bud, dome, lead, leafy, oval, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
VW, VH = 1.74, 2.30


@figure("p1-04-summary", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels. The tip: a root with a dividing zone and a stretching zone behind the cap, and a shoot dome with two young leaves. The pieces: a stem with three nodes, "
            "a leaf and a bud at each, and a cut end with a new shoot below it. The order: a plan of leaves with a turn of two fifths, where leaf 6 lies on the line "
            "of leaf 1.")
def summary(a, b, d):
    a.view(0, VW, 0, VH)
    dome(a, 0.42, 1.72, 0.44, fill=SOFT)
    say(a, 0.98, 1.98, "divide", pos="right")
    lead(a, (0.98, 1.98), (0.43, 1.78))
    x = 0.42
    q = sh.spline([(x - 0.15, 1.12), (x - 0.15, 0.40), (x - 0.11, 0.22), (x, 0.13), (x + 0.11, 0.22), (x + 0.15, 0.40), (x + 0.15, 1.12)], 8)
    a.polygon(q, fill="white", color="ink", width=0.9)
    a.polygon([(x - 0.15, 0.50), (x + 0.15, 0.50), (x + 0.15, 0.92), (x - 0.15, 0.92)], fill=STEM, color="ink", width=0.7)
    a.polygon(sh.spline([(x - 0.115, 0.30), (x, 0.24), (x + 0.115, 0.30), (x + 0.145, 0.46), (x, 0.49), (x - 0.145, 0.46)], 6, closed=True), fill=YOUNG, color="ink", width=0.7)
    say(a, 0.74, 0.72, "stretch", pos="right")
    lead(a, (0.74, 0.72), (0.52, 0.72))
    say(a, 0.74, 0.30, "divide", pos="right")
    lead(a, (0.74, 0.30), (0.50, 0.38))
    a.caption = "the tip"
    b.view(0, VW, 0, VH)
    x = 0.86
    rod(b, [(x, 0.08), (x, 1.0), (x, 1.86)], 0.11, fill=STEM)
    b.polygon(oval(x, 1.91, 0.055, 0.022), fill=WOOD, color="ink", width=0.8)
    for y, m in ((0.40, 1), (0.98, -1), (1.56, 1)):
        blade(b, (x + m * 0.05, y), 90 - m * 76, 0.52, 0.30, veins=2, stalk=0.14)
        if y < 1.5:
            bud(b, x + m * 0.05, y + 0.05, 0.11, 90 - m * 32)
    leafy(b, x + 0.05, 1.62, 0.52, 56, pairs=1)
    say(b, 0.34, 0.56, "bud")
    lead(b, (0.48, 0.54), (x + 0.07, 0.49))
    b.caption = "the pieces"
    d.view(0, VW, 0, VH)
    for k, r in enumerate((0.84, 0.79, 0.75, 0.71, 0.67, 0.50)):
        t = math.radians(90 + 144 * k)
        blade(d, (0.87, 1.10), 90 + 144 * k, r, 0.30, veins=0, fill=tint("plastid", 0.36 if k in (0, 5) else 0.66), peak=0.60, rib=False)
        d.text((0.87 + (r - 0.13) * math.cos(t), 1.10 + (r - 0.13) * math.sin(t)), str(k + 1), pos="center")
    d.circle((0.87, 1.10), 0.07, fill="white", color="ink", width=0.8)
    d.caption = "the order"
    _ = np
