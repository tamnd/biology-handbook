"""A1, Chapter 13, fig:a1-13-rod-to-backbone (section 7). The rod and what stands round it in three animals of today."""

from _a1_13 import BONE, PALE, cord, lead, rod, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 3
W, H = w(1), 2.55
A = 0.80


@figure("a1-13-rod-to-backbone", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Three pieces of a back seen from the side, next to each other. Panel a, lancelet: a hollow cord above a smooth rod with cross lines, and "
            "nothing else. Panel b, lamprey: the same, with a row of small pieces of cartilage on both sides of the cord, on top of the rod. Panel c, "
            "mammal: blocks of bone with a spine above stand in a row below the cord, and between two blocks lies a disc with a soft core. The core has "
            "the cross lines of the rod.")
def backs(a, b, d):
    for c in (a, b, d):
        c.view(-0.84, 0.84, -0.86, 1.02)
    for c in (a, b):
        rod(c, [(-A, -0.16), (0, -0.16), (A, -0.16)], 0.40, step=0.13, flat=True)
        cord(c, [(-A, 0.20), (0, 0.20), (A, 0.20)], 0.17, flat=True)
    say(a, -0.20, 0.72, "nerve cord")
    lead(a, (-0.20, 0.61), (-0.20, 0.235))
    say(a, 0.10, -0.68, "rod")
    lead(a, (0.10, -0.58), (0.10, -0.24))
    a.caption = "lancelet"
    for u in (-0.62, -0.31, 0.0, 0.31, 0.62):
        q = sh.spline([(-0.085, 0.045), (0.085, 0.045), (0.065, 0.20), (0.035, 0.40), (-0.025, 0.42), (-0.045, 0.20)], 6, closed=True) + [u, 0]
        b.polygon(q, fill=BONE, color="ink", width=0.9)
    say(b, 0.0, 0.72, "cartilage")
    lead(b, (0.0, 0.61), (0.0, 0.33))
    b.caption = "lamprey"
    c = d
    cord(c, [(-A, 0.27), (0, 0.27), (A, 0.27)], 0.17, flat=True)
    for u in (-0.58, 0.0, 0.58):
        for z in ([(-0.20, 0.13), (-0.17, 0.0), (-0.17, -0.32), (-0.20, -0.45), (0.20, -0.45), (0.17, -0.32), (0.17, 0.0), (0.20, 0.13)],):
            c.polygon([(u + p, q) for p, q in z], fill=BONE, color="ink", width=1.0)
        c.polygon(sh.spline([(-0.15, 0.40), (0.14, 0.40), (0.17, 0.55), (0.21, 0.74), (0.09, 0.76), (0.02, 0.58), (-0.13, 0.50)], 6, closed=True) + [u - 0.03, 0], fill=BONE, color="ink", width=1.0)
    for u in (-0.29, 0.29):
        c.rounded_rect(u - 0.085, -0.43, u + 0.085, 0.11, 0.05, fill=PALE, color="ink", width=0.9)
        rod(c, [(u - 0.062, -0.16), (u, -0.16), (u + 0.062, -0.16)], 0.27, step=0.032, flat=True)
    say(c, 0.02, 0.92, "spine of a block")
    lead(c, (0.04, 0.81), (0.07, 0.66))
    say(c, 0.0, -0.74, "soft core of a disc")
    lead(c, (0.29, -0.64), (0.29, -0.23))
    d.caption = "mammal"
