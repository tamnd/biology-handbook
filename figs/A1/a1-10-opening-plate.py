"""A1, Chapter 10, fig:a1-10-opening-plate (index.md). A stone turned over in a garden with woodlice under it, one woodlouse in large, and the shed skin of
its two halves."""

from _a1_10 import SHADE, lead, say, w, woodlouse
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5


def leaf(c, x, y, s, angle):
    q = [(-0.5, 0.0), (-0.25, 0.17), (0.1, 0.18), (0.5, 0.0), (0.1, -0.15), (-0.25, -0.16)]
    c.spline(sh.place(q, (x, y), angle, s), closed=True, fill=tint("ink", 0.72), color="muted", width=0.6)
    c.path(sh.place([(-0.6, 0.0), (0.45, 0.0)], (x, y), angle, s), color="muted", width=0.6)


@figure("a1-10-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing in two parts. At the top a flat stone in a garden is turned up on its edge. Four grey woodlice sit on the damp soil under it, and one small white shell lies "
            "beside them. Below, a large view of one woodlouse from above: a head with two bent feelers, seven broad plates with a pair of legs each, and five short tail plates. "
            "Beside it lie two white empty halves of a skin, the back half and the front half.")
def plate(c):
    c.view(0, W, 0, H)
    y0 = 2.18
    soil = [(0.02, y0), (0.02, 2.86), (0.7, 2.90), (1.5, 2.80), (2.4, 2.78), (3.4, 2.80), (4.3, 2.90), (W - 0.02, 2.88), (W - 0.02, y0)]
    c.polygon(sh.spline(soil[1:-1], 6).tolist() + [soil[-1], soil[0]], fill=tint("ink", 0.80), color="ink", width=0.7)
    for x, y, s, a in ((0.45, 2.95, 0.50, 12), (4.85, 2.93, 0.46, -16), (0.95, 2.86, 0.40, -20)):
        leaf(c, x, y, s, a)
    c.spline([(1.25, 2.62), (2.0, 2.71), (3.0, 2.70), (3.75, 2.60), (3.6, 2.34), (2.6, 2.27), (1.6, 2.33)], closed=True, fill=tint("ink", 0.62), color="muted", width=0.6)
    c.spline([(3.62, 2.60), (3.74, 2.95), (4.02, 3.32), (4.24, 3.42), (4.38, 3.30), (4.26, 2.98), (4.06, 2.70), (3.86, 2.56)], closed=True, fill=tint("ink", 0.50), color="ink", width=1.0)
    for x, y, a in ((1.70, 2.48, 20), (2.20, 2.57, 190), (2.55, 2.40, -15), (3.22, 2.50, 165)):
        woodlouse(c, x, y, 0.34, front="ink", back="ink", edge="muted", width=0.35, limb="ink", angle=a)
    woodlouse(c, 2.93, 2.39, 0.30, front=None, back="white", edge="ink", width=0.5, legs=False, angle=30)
    say(c, 4.44, 3.32, "stone", pos="right")
    say(c, 2.42, 3.30, "damp soil under it")
    lead(c, (2.42, 3.20), (2.42, 2.66))
    # the animal in large
    woodlouse(c, 1.42, 1.05, 2.15, front=SHADE, back=SHADE, edge="ink", width=0.8, dots=True)
    c.segment((0.25, 0.26), (2.40, 0.26), color="ink", width=1.0)
    for x in (0.25, 2.40):
        c.segment((x, 0.21), (x, 0.31), color="ink", width=1.0)
    say(c, 1.32, 0.10, "up to 17 mm")
    # the shed skin
    woodlouse(c, 4.13, 1.05, 1.42, front=None, back="white", edge="ink", width=0.7, limb="muted")
    woodlouse(c, 4.27, 1.05, 1.42, front="white", back=None, edge="ink", width=0.7, limb="muted")
    say(c, 3.72, 0.36, "back half")
    say(c, 4.62, 0.36, "front half")
    say(c, 4.20, 1.76, "shed skin, empty")
