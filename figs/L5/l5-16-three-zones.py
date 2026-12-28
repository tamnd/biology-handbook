"""L5, Chapter 16, fig:l5-16-three-zones (01-how-near-is-too-near.md). One walk towards a pigeon, seen from the side: calm,
alert, away. Our own drawing, not to scale."""

import numpy as np

from _l5_16 import DARK, PALE, SOFT, flying, lines, person, put, tint, w
from bhb.figlib import figure

W, H = w(1), 2.85


@figure("l5-16-three-zones", size=(W, H), aspect="equal",
        alt="A person walks from the left towards a pigeon on the right, in three zones of the ground. In the far zone, calm, the"
            " pigeon pecks: it feeds. In the middle zone, alert, it stands tall: the head is up, it stops. In the near zone,"
            " away, it is in the air: it flies. A red line stands where calm ends and alert begins, with the words: turn back here.")
def zones(c):
    c.view(0, W, 0, H)
    g = 0.62
    X = [0.05, 2.0, 3.55, 5.18]
    fills = ["white", tint("accent", 0.90), tint("accent", 0.76)]
    for k in range(3):
        c.polygon([(X[k], g), (X[k + 1], g), (X[k + 1], H - 0.03), (X[k], H - 0.03)], fill=fills[k], color=None)
    c.segment((0.05, g), (5.18, g), color="ink", width=1.0)
    mid = [(X[k] + X[k + 1]) / 2 for k in range(3)]
    for k, (one, two) in enumerate((("calm", "it feeds"), ("alert", "head up, it stops"), ("away", "it flies"))):
        c.text((mid[k], 2.66), r"\strut \textbf{%s}" % one)
        c.text((mid[k], 2.48), r"\strut " + two)
    # what the bird does
    for k, name in enumerate(("pigeon-peck", "pigeon-alert")):
        c.segment((mid[k] - 0.42, 1.68), (mid[k] + 0.42, 1.68), color="muted", width=0.7)
        put(c, name, mid[k] - 0.05, 1.68, 0.74).shadow(DARK)
    flying(c, mid[2] - 0.02, 1.86, 0.62, fill=DARK)
    # one walk
    for k, x in enumerate((0.55, 1.35)):
        person(c, x, g, 0.86, pose="walk", plain=tint("ink", 0.72) if k == 0 else None)
    person(c, 2.72, g, 0.86, pose="walk", plain=tint("ink", 0.72))
    person(c, 3.95, g, 0.86, pose="walk", plain=tint("ink", 0.72))
    put(c, "pigeon-alert", 4.88, g, 0.36).shadow(DARK)
    c.segment((X[1], 0.34), (X[1], H - 0.03), color="accent", width=1.8)
    c.text((X[1], 0.2), r"\strut turn back here", color="accent")
    c.path([(3.3, 0.2), (5.1, 0.2)], color="mutedtext", width=0.9, arrow="->")
    c.text((4.15, 0.40), r"\strut nearer to the bird", color="mutedtext")
