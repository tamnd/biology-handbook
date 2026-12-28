"""A1, Chapter 10, fig:a1-10-joint (section 2). Two joints cut lengthwise: one with a pair of muscles, and the knee of a spider with one muscle and pressure."""

import numpy as np

from _a1_10 import lead, say, w
from bhb.figlib import figure, tint

PANELS = 2
W = w(1)
HARD, SOFT, FLESH = tint("ink", 0.35), tint("ink", 0.80), tint("ink", 0.62)


def spindle(p, q, wide):
    """A muscle from p to q: thick in the middle with a thin tendon at q."""
    p, q = np.array(p), np.array(q)
    t = q - p
    n = np.array([-t[1], t[0]]) / np.hypot(*t)
    us = (0, 0.10, 0.40, 0.70, 0.84, 1)
    hs = (0.75, 0.9, 1.0, 0.55, 0.10, 0.08)
    return np.array([p + u * t + n * wide / 2 * h for u, h in zip(us, hs, strict=True)] + [p + u * t - n * wide / 2 * h for u, h in zip(us[::-1], hs[::-1], strict=True)])


def tube(c, a, b, ha, hb, wall=0.045):
    """The two walls of a hard tube from a to b. Gives the unit vectors along and across."""
    a, b = np.array(a, float), np.array(b, float)
    t = (b - a) / np.hypot(*(b - a))
    n = np.array([-t[1], t[0]])
    for m in (1, -1):
        c.polygon([a + m * n * ha, b + m * n * hb, b + m * n * (hb - wall), a + m * n * (ha - wall)], fill=HARD, color="ink", width=0.5)
    return t, n


@figure("a1-10-joint", size=(W, 3.6), aspect="equal", panels=PANELS, cols=1,
        alt="Two joints of legs, cut lengthwise. Panel a: a hard tube on the left and a second tube that slopes down on the right turn on a round hinge between them. Inside the left tube "
            "lie two muscles. The upper one pulls on the upper edge of the second tube and straightens the leg; the lower one, coloured, pulls on the lower edge and bends it. The "
            "distance from the hinge to the pull is short, and the distance to the tip of the leg is long. Panel b: the knee of a spider. The hinge is at the upper edge, there is one muscle "
            "below it that bends the knee, and coloured arrows of blood pressure push the soft skin outwards and open the knee.")
def joint(a, b):
    ang = np.deg2rad(-17)
    d, k = np.array([np.cos(ang), np.sin(ang)]), np.array([-np.sin(ang), np.cos(ang)])
    # ---------------------------------------------------------------- a pair of muscles
    a.view(0, W, -0.92, 0.66)
    h = np.array([2.40, 0.0])
    tube(a, (0.10, 0), (2.26, 0), 0.33, 0.33)
    up, lo = h + k * 0.25 + d * 0.04, h - k * 0.25 + d * 0.04
    tip = h + d * 2.45
    for m, e in ((1, up), (-1, lo)):
        a.spline([(2.25, m * 0.31), (2.33, m * 0.36), tuple(e + d * 0.03 + m * k * 0.02)], color="muted", width=2.0)
        a.polygon([e, tip + m * k * 0.10, tip + m * k * 0.055, e - m * k * 0.045], fill=HARD, color="ink", width=0.5)
    a.polygon(spindle((0.45, 0.185), up - k * 0.02, 0.17), fill=FLESH, color="ink", width=0.6)
    a.polygon(spindle((0.45, -0.185), lo + k * 0.02, 0.17), fill="accent", color="ink", width=0.6)
    a.circle(tuple(h), 0.06, fill="white", color="ink", width=1.4)
    say(a, 0.85, 0.51, "straightens")
    lead(a, (0.85, 0.42), (0.95, 0.20))
    say(a, 0.85, -0.53, "bends")
    lead(a, (0.85, -0.44), (0.95, -0.20))
    say(a, 2.05, 0.51, "hinge")
    lead(a, (2.08, 0.42), (2.37, 0.05))
    say(a, 3.25, -0.73, "hard tube")
    lead(a, (3.25, -0.64), (3.33, -0.49))
    # the lever arms
    g = k * 0.44
    a.path([tuple(h + g), tuple(tip + g)], color="ink", width=0.8, arrow="<->")
    a.path([tuple(h + k * 0.07), tuple(h + g * 1.12)], color="muted", width=0.5, dash="dashed")
    a.path([tuple(tip + k * 0.11), tuple(tip + g * 1.12)], color="muted", width=0.5, dash="dashed")
    say(a, 3.95, 0.24, "long arm")
    a.path([tuple(h - k * 0.06), tuple(h - k * 0.245)], color="ink", width=2.0)
    say(a, 2.02, -0.66, "short arm")
    lead(a, (2.12, -0.57), tuple(h - k * 0.17))
    a.caption = "a pair of muscles"
    # ---------------------------------------------------------------- the knee of a spider
    b.view(0, W, -0.92, 0.66)
    h = np.array([2.32, 0.30])
    tube(b, (0.10, 0), (2.26, 0), 0.33, 0.33)
    lo = h - k * 0.60 + d * 0.30
    tip = h + d * 2.50 - k * 0.27
    b.polygon([h, tip + k * 0.12, tip + k * 0.075, h - k * 0.045 + d * 0.02], fill=HARD, color="ink", width=0.5)
    b.polygon([lo, tip - k * 0.12, tip - k * 0.075, lo + k * 0.045], fill=HARD, color="ink", width=0.5)
    b.spline([(2.25, -0.31), (2.28, -0.43), (2.39, -0.45), tuple(lo + d * 0.03 - k * 0.01)], color="muted", width=2.0)
    b.polygon(spindle((0.45, -0.185), lo + k * 0.03 + d * 0.02, 0.17), fill=FLESH, color="ink", width=0.6)
    b.circle(tuple(h), 0.06, fill="white", color="ink", width=1.4)
    for p, q in (((1.35, 0.12), (1.90, 0.12)), ((2.24, 0.08), (2.78, -0.10)), ((2.14, -0.08), (2.33, -0.36))):
        b.arrow(p, q, color="accent", width=2.0)
    say(b, 0.85, 0.51, "blood under pressure")
    lead(b, (1.15, 0.42), (1.42, 0.16))
    say(b, 0.85, -0.53, "bends")
    lead(b, (0.85, -0.44), (0.95, -0.20))
    say(b, 2.60, 0.51, "hinge at the edge", pos="right")
    lead(b, (2.58, 0.48), (2.38, 0.34))
    say(b, 2.02, -0.72, "soft skin")
    lead(b, (2.10, -0.63), (2.29, -0.44))
    b.caption = "the knee of a spider"
