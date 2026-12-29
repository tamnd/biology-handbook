"""L1, Chapter 17, fig:l1-17-fair-partner. The choice of a partner for a plot in a park, and what two ways of comparing
say about the parks of Costa Rica (Andam and co-workers, 2008)."""

import random

from _l1_17 import CODE, bars, box, oval, tint, tree, w, words  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.6
SAVED = [("plain comparison", 44, tint("ink", 0.70), "ink"), ("matched partners", 11, "plastid", "ink")]


@figure("l1-17-fair-partner", size=(W, H), aspect="equal",
        alt="Left, a map with a park on a steep hill, and flat land. A plot in the park is joined by a solid line to a plot on the hill outside the park, and by a dashed line with a cross to a"
            " plot on the flat land. Right, bars of forest plots saved for each 100: plain comparison 44, matched partners 11.")
def fair_partner(c):
    c.view(0, W, 0, H)
    box(c, 0.03, 3.13, 0.10, 2.50, tint("membrane", 0.86), width=0.8)
    for a, b, k in ((1.02, 0.98, 0.72), (0.80, 0.76, 0.60), (0.56, 0.52, 0.48), (0.30, 0.27, 0.36)):
        c.spline(oval(1.10, 1.28, a, b, 0, 16), closed=True, fill=tint("membrane", k), color="muted", width=0.5)
    box(c, 0.30, 1.10, 0.82, 1.78, tint("plastid", 0.62), edge="plastid", width=1.8)
    words(c, 0.70, 1.62, "park")
    words(c, 1.10, 2.15, "hill")
    words(c, 2.60, 2.32, "flat land")
    for x, y, s in ((2.42, 1.55, 0.32), (2.78, 1.62, 0.30), (2.62, 1.86, 0.30)):
        tree(c, x, y, s, width=0.5)
    park, near, far = (0.74, 1.16), (1.66, 1.16), (2.66, 0.62)
    c.segment((park[0] + 0.10, park[1]), (near[0] - 0.10, near[1]), color="ink", width=1.6)
    c.segment((park[0] + 0.09, park[1] - 0.07), (far[0] - 0.10, far[1] + 0.03), color="ink", width=1.1, dash="dashed")
    x, y = 1.92, 0.835
    for m in (1, -1):
        c.segment((x - 0.08, y - 0.08 * m), (x + 0.08, y + 0.08 * m), color="accent", width=2.0)
    for q in (park, near, far):
        box(c, q[0] - 0.10, q[0] + 0.10, q[1] - 0.10, q[1] + 0.10, "white", width=1.0)
    c.segment((near[0] + 0.12, near[1]), (2.15, near[1]), color="muted", width=0.6)
    words(c, 2.15, near[1], "partner", pos="right")
    words(c, 2.62, 0.36, "no partner")
    words(c, 3.42, 2.20, "plots saved, of 100", pos="right", color="mutedtext")
    bars(c, 3.45, 4.95, 1.72, SAVED, 44, thick=0.26, step=0.70)
