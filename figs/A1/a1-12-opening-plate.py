"""A1, Chapter 12, fig:a1-12-opening-plate (index.md). A starfish that turns itself over, and its larva much enlarged."""

import numpy as np

from _a1_12 import CODE, SKIN, larva, lead, lines, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
GROUND = 0.62
MID = (1.55, 1.72)
ARMS = [
    [MID, (1.22, 1.3), (0.98, 0.98), (0.62, 0.8), (0.2, 0.76)],
    [MID, (1.94, 1.3), (2.2, 0.98), (2.55, 0.8), (2.98, 0.76)],
    [MID, (1.1, 1.95), (0.68, 2.3), (0.5, 2.72)],
    [MID, (1.68, 2.25), (1.95, 2.72), (2.4, 2.98)],
    [MID, (2.15, 1.95), (2.65, 2.12), (3.1, 2.0)],
]


@figure("a1-12-opening-plate", size=(W, H), aspect="equal",
        alt="Left, a starfish stands on two arms that lie along the ground and hold it with rows of small feet, while the disc and three free arms are in the air; a bent arrow shows the"
            " way it folds over. Right, its larva much enlarged: a clear body with a gut in the middle, a dotted band of hairs along the edge, short arms in pairs, and a dashed mirror.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, GROUND - 0.12), (3.3, GROUND - 0.12), (3.3, GROUND), (0.02, GROUND)], fill=tint("muted", 0.72), color=None)
    c.segment((0.02, GROUND), (3.3, GROUND), color="ink", width=0.9)
    curves = [sh.resample(sh.spline(np.array(a, float), n=12), n=60) for a in ARMS]
    # feet along both sides of the groove, drawn before the body so that only their ends show at the ground
    for k in (0, 1):
        for j in range(33, 59, 3):
            p = curves[k][j]
            c.segment(p, (p[0], GROUND + 0.02), color="accent", width=1.3)
            c.segment((p[0] - 0.028, GROUND + 0.012), (p[0] + 0.028, GROUND + 0.012), color="accent", width=1.8)
    outlines = [sh.tube(p, np.concatenate([np.linspace(0.62, 0.44, 25), np.linspace(0.44, 0.17, 35)]) if k > 1
                        else np.concatenate([np.linspace(0.62, 0.36, 30), np.linspace(0.36, 0.13, 30)])) for k, p in enumerate(curves)]
    body = sh.union(outlines, grain=0.03)
    c.polygon(body, fill=SKIN, color="ink", width=0.9)
    # the grooves with their feet: we look at the lower side of the disc
    for k, p in enumerate(curves):
        nr = sh.normals(p)
        c.path(p[7:56 if k > 1 else 36], color="ink", width=0.7)
        for j in range(9, 55 if k > 1 else 34, 3):
            for m in (-1, 1):
                q = p[j] + nr[j] * m * 0.085
                c.segment(p[j] + nr[j] * m * 0.02, q, color="accent", width=1.0)
                c.circle(q, 0.021, fill="accent", color=None, n=12)
    c.circle(MID, 0.095, fill="white", color="ink", width=0.9, n=36)
    c.spline([(2.78, 2.9), (3.1, 2.72), (3.24, 2.45)], color="muted", width=1.5, arrow="->")
    say(c, 1.57, 1.0, "tube feet")
    lead(c, (1.3, 0.96), (0.98, 0.78))
    lead(c, (1.84, 0.96), (2.18, 0.78))
    say(c, 1.6, 0.3, "common starfish, 10 to 30 cm")
    # the larva
    larva(c, 4.34, 1.9, 1.05, arm=0.3, wide=1.1)
    c.segment((4.34, 0.78), (4.34, 3.12), color="muted", width=1.1, dash="dashed")
    say(c, 4.34, 3.3, "one mirror")
    lines(c, 4.34, 0.46, ["its larva,", "a few millimetres"])
