"""E4, Chapter 10, fig:e4-10-eusthenopteron (01-a-fish-with-an-arm.md). Eusthenopteron from the side, and the bones of its front fin."""

import numpy as np

from _e4_10 import CODE, SKIN, curve, eusthenopteron, fish, frame, lead, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6


@figure("e4-10-eusthenopteron", size=(W, H), aspect="equal",
        alt="Above, a long fish from the side with a pointed head, two fins on its back far behind, a front fin low on the body, and a tail with three points. Below, its front fin drawn"
            " larger, with the body at the left: one stout bone, then a long bone and a short bone side by side, then small flat bones, with a wide fan of thin rays round the end and both"
            " sides.")
def eusth(c):
    c.view(0, W, 0, H)
    fish(c, 1.35, 2.94, 3.4, width=0.9)
    # the fin, larger; the shoulder at the left, the front side up
    x, y, s = 1.42, 1.08, 0.37
    side = curve([(1.3, 2.08), (1.47, 1.75), (1.5, 1.1), (1.46, 0.45), (1.28, 0.12)])
    c.polygon(np.vstack([side, [(0.95, 0.12), (0.95, 2.08)]]), fill=SKIN, color=None)
    c.path(list(side), color="ink", width=0.9)
    eusthenopteron(c, frame(x, y, s, turn=90, flip=True), width=0.8, n=52, ray=0.45)
    say(c, 0.05, 1.5, "humerus", pos="right")
    lead(c, (0.5, 1.39), (1.68, 1.1))
    say(c, 1.62, 2.12, "radius", pos="right")
    lead(c, (1.95, 2.02), (2.25, 1.4))
    say(c, 1.62, 0.18, "ulna", pos="right")
    lead(c, (1.84, 0.28), (2.13, 0.92))
    say(c, 4.1, 0.62, "small bones", pos="right")
    lead(c, (4.06, 0.63), (3.14, 0.86))
    say(c, 4.1, 1.75, "fin rays", pos="right")
    lead(c, (4.06, 1.73), (3.7, 1.55))
