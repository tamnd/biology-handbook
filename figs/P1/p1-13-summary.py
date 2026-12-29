"""P1, Chapter 13, fig:p1-13-summary (summary.md). Three panels: light, gravity, touch."""

import numpy as np

from _p1_13 import SOFT, STEM, Tissue, bent, blade, coil, dots, light, line, oval, rod, say, sheath, w
from bhb.figlib import figure

W, H = w(1), 2.70
VW, VH = 1.72, 2.22


@figure("p1-13-summary", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels. Light: a shoot leans to the light on the left, with dots of auxin on its right side, and its right side is longer. Gravity: a seedling on its side, "
            "with dots on the lower side of shoot and root; the shoot turns up and the root turns down. Touch: a tendril winds round a wire by growth, and a leaf joint folds by "
            "water.")
def summary(a, b, d):
    for c in (a, b, d):
        c.view(0, VW, 0, VH)
    light(a, 0.02, 0.38, 1.70, 1.36, 1.02)
    t = Tissue(bent(1.22, 0.10, 0.25, 1.05, 46, 0.52, n=160), 0.38, tip=0.9)
    t.draw(a, 2, 7, s1=0.88)
    dots(a, [t.at(s, 0.62) for s in (0.80, 0.70, 0.58, 0.46, 0.34, 0.22)], 0.03)
    say(a, 0.42, 0.34, "auxin")
    dots(a, [(0.10, 0.34)], 0.03)
    a.caption = "light"
    p = bent(0.80, 1.10, 0.26, 0.55, 88, 0.12, start=0, n=120)
    t = Tissue(p, 0.15, tip=0)
    b.polygon(t.edge(), fill=STEM, color="ink", width=0.9)
    for m in (58, -58):
        blade(b, p[-1], 90 + m, 0.32, 0.21, veins=2)
    dots(b, [t.at(s, 0.55) for s in (0.10, 0.24, 0.38, 0.52)], 0.026)
    r = bent(0.70, 1.10, 0.26, 0.42, 78, 0.16, start=180, n=120)
    t = Tissue(r, 0.15, tip=1.0)
    b.polygon(t.edge(), fill="white", color="ink", width=0.9)
    dots(b, [t.at(s, -0.55) for s in (0.14, 0.32, 0.50, 0.66)], 0.026)
    b.polygon(oval(0.75, 1.12, 0.15, 0.115), fill=SOFT, color="ink", width=0.9)
    b.arrow((1.30, 0.72), (1.30, 0.28), color="ink", width=1.4)
    b.caption = "gravity"
    x = 0.48
    d.path([(x, 1.24), (x, 2.16)], color="ink", width=2.4)
    coil(d, (x, 2.00), (x, 1.44), 0.10, 3, hand=1, width=1.7)
    line(d, (x - 0.10, 1.44), (x - 0.02, 1.35), (x + 0.20, 1.32), (x + 0.42, 1.42), color="plastid", width=1.8)
    say(d, 1.24, 1.76, "growth")
    y = 0.62
    p = bent(0.10, y, 0.30, 0.34, -48, 0.42, start=10, n=80)
    rod(d, p, 0.15, fill=STEM)
    d.polygon(oval(*p[36], 0.20, 0.135, -14), fill=SOFT, color="ink", width=0.9)
    for u in (-0.08, 0.05):
        d.arrow((p[36][0] + u - 0.02, p[36][1] - 0.11), (p[36][0] + u - 0.07, p[36][1] - 0.36), color="water", width=1.4)
    say(d, 1.30, 0.66, "water")
    d.caption = "touch"
    _ = (np, sheath)
