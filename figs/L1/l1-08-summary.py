"""L1, Chapter 8, fig:l1-08-summary (summary.md). The chapter in four pictures. Our own drawing."""

import numpy as np

from _l1_08 import CODE, FUR, GREEN, ROCK, SEA, STRONG, WEAK, barnacle, bird, cup, germ, needle, say, sign, spruce, squirrel, star, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55
PW, PH = 2.60, 1.42


@figure("l1-08-summary", size=(W, H), panels=4, cols=2, aspect="equal",
        alt="Four panels: a large white barnacle grows over a small grey one; a star and a needle both take silica from one cup; a virus harms the red squirrel and not the grey one; three"
            " birds sit in three layers of one spruce.")
def summary(a, b, c, d):
    for p, name in ((a, "contact"), (b, "one shared resource"), (c, "a shared enemy"), (d, "sharing")):
        p.view(0, PW, 0, PH)
        p.caption = name
    a.polygon([(0.15, 0.10), (2.45, 0.10), (2.45, 0.34), (0.15, 0.34)], fill=ROCK, color="ink", width=0.9)
    barnacle(a, 1.62, 0.34, 0.62, WEAK, width=1.0)
    barnacle(a, 0.98, 0.34, 1.12, STRONG, width=1.0, high=1.5)

    cup(b, 1.30, 0.20, 0.62, 1.00, level=0.82)
    for x in np.linspace(1.08, 1.52, 5):
        b.circle((x, 0.27), 0.030, fill="accent", color=None, n=14)
    star(b, 0.42, 0.86, 0.36, width=0.4)
    needle(b, 2.20, 0.76, 1.05, 80)
    b.path([(1.06, 0.36), (0.78, 0.62)], color="ink", width=1.3, arrow="->")
    b.path([(1.54, 0.36), (2.02, 0.62)], color="ink", width=1.3, arrow="->")
    say(b, 1.30, 0.08, "little silica")

    squirrel(c, 0.50, 0.30, 0.78, tint("ink", 0.65))
    squirrel(c, 2.05, 0.30, 0.78, FUR, mirror=True)
    germ(c, 1.30, 1.16, 0.10)
    c.path([(1.44, 1.10), (1.76, 0.92)], color="ink", width=1.2, dash="dashed", arrow="->")
    sign(c, 1.70, 1.18, "-")
    c.path([(1.16, 1.10), (0.92, 0.96)], color="ink", width=1.2, dash="dashed", arrow="->")
    say(c, 0.50, 0.14, "grey")
    say(c, 2.05, 0.14, "red")
    say(c, 1.30, 0.86, "virus")

    spruce(d, 1.30, 0.08, 0.52, 1.22, [tint(GREEN, 0.35), tint(GREEN, 0.60), tint(GREEN, 0.80)], width=0.8)
    for x, y, m in ((1.60, 0.98, True), (0.84, 0.56, False), (1.98, 0.16, True)):
        bird(d, x, y, 0.34, mirror=m, fill="white" if y > 0.9 else tint("ink", 0.65) if y > 0.5 else FUR)
