"""E4, Chapter 9, fig:e4-09-cryptospores. Spores that stay together and spores that come apart. Schematic, not to scale.

After the descriptions in Rubinstein and others (2010) and Strother and Foster (2021): single spores and groups of
four, bare or in an envelope. The three-rayed mark is where a spore touched its three neighbours."""
import math

from _e4_09 import spore, tetrad, w

from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 1.65


@figure("e4-09-cryptospores", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four drawings of spores. In the first, four round spores touch each other inside a thin common coat. In the second, "
            "the same group of four has no coat. In the third, the four have moved apart and each carries a mark with three rays. "
            "In the fourth, one spore is drawn large, and its mark of three rays separates three flat faces, each with a dotted "
            "circle where a neighbour lay.")
def spores(a, b, c, d):
    for k in (a, b, c, d):
        k.view(-0.64, 0.64, -0.62, 0.62)
    pts = [((0.50 + 0.03 * math.sin(5 * t)) * math.cos(t), 0.04 + (0.50 + 0.025 * math.cos(4 * t)) * math.sin(t))
           for t in [2 * math.pi * i / 40 for i in range(40)]]
    a.spline(pts, color="plastid", width=1.1, closed=True, fill=tint("plastid", 0.85))
    tetrad(a, 0, 0.0, 0.205)
    tetrad(b, 0, 0.0, 0.225)
    for x, y in ((0, 0.40), (-0.36, -0.26), (0.36, -0.26), (0, 0.0)):
        spore(c, x, y - 0.02, 0.17)
    r = 0.52
    d.circle((0, 0), r, color="membrane", width=1.3, fill=tint("membrane", 0.62))
    for t in (90, 210, 330):
        q = math.radians(t)
        d.segment((0, 0), (0.70 * r * math.cos(q), 0.70 * r * math.sin(q)), color="membrane", width=2.0)
        m = q + math.pi / 3
        d.circle((0.50 * r * math.cos(m), 0.50 * r * math.sin(m)), 0.17 * r * 1.35, color="membrane", width=0.7, dash="dotted")
    a.caption = "in a coat"
    b.caption = "no coat"
    c.caption = "come apart"
    d.caption = "the mark"
