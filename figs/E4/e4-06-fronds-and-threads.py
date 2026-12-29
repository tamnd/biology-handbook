"""E4, Chapter 6, fig:e4-06-fronds-and-threads (06-fronds-in-the-dark-water.md). Charnia with a hand, and a restored sea floor.

The frond (branches left and right in turn, each with small branches, new ones at the tip, a disc as foot) follows the description of
Dunn and co-workers (2021); 45 cm is the length that the largest of their Charnwood fossils passes. The threads follow Liu and Dunn (2020)."""

import numpy as np

from _e4_06 import CODE, FOUND, RESTORED, SAND, curve, frond, hand, lead, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6
CM = 0.0625


@figure("e4-06-fronds-and-threads", size=(W, H), aspect="equal",
        alt="Left, on a slab: a leaf-shaped frond, 40 cm long, with branches that leave a zigzag line in turn left and right, each with small branches; it stands on a short stalk with a"
            " round disc. The tip is tinted. An open hand beside it is less than half as long. Right, a sea floor in dark water, restored: five pale fronds of different size stand on"
            " discs, and thin threads run over the floor from one to the next.")
def fronds(c):
    c.view(0, W, 0, H)
    c.polygon([(0.05, 0.42), (0.02, 1.8), (0.08, H - 0.05), (1.4, H - 0.02), (2.62, H - 0.06), (2.66, 1.7), (2.6, 0.4), (1.2, 0.45)], fill=SAND, color="ink", width=0.8)
    c.polygon(oval(0.8, 0.72, 0.2, 0.17), fill=FOUND, color="ink", width=0.8)
    c.polygon(oval(0.8, 0.72, 0.09, 0.075), fill=FOUND, color="ink", width=0.5)
    c.polygon(sh.tube(curve([(0.8, 0.74), (0.8, 0.9), (0.81, 1.06)]), 0.075), fill=FOUND, color="ink", width=0.7)
    frond(c, 0.81, 1.0, 38 * CM, n=16, wide=0.38, last=tint("accent", 0.35))
    hand(c, 2.05, 0.72, 18.5 * CM, width=0.8)
    say(c, 1.95, 3.2, "new branches")
    lead(c, (1.46, 3.2), (0.9, 3.28))
    say(c, 1.42, 0.62, "disc", pos="center")
    lead(c, (1.26, 0.65), (1.02, 0.7))
    say(c, 1.33, 0.18, "(a)~found")
    # (b) the dark sea floor
    x0, x1 = 2.85, 5.24
    c.polygon([(x0, 0.42), (x1, 0.42), (x1, H - 0.05), (x0, H - 0.05)], fill=tint("water", 0.05), color=None)
    c.polygon([(x0, 0.42), (x1, 0.42), *curve([(x1, 1.05), (4.5, 1.12), (3.7, 1.1), (x0, 1.16)], n=8)], fill=tint("muted", 0.35), color=None)
    feet = [(3.18, 0.98, 0.9), (3.72, 0.66, 1.5), (4.16, 1.0, 0.62), (4.52, 0.62, 1.15), (4.98, 0.95, 1.0)]
    order = sorted(feet, key=lambda p: -p[1])
    pairs = [((3.18, 0.98), (3.72, 0.66)), ((3.72, 0.66), (4.16, 1.0)), ((4.16, 1.0), (4.98, 0.95)), ((4.52, 0.62), (4.98, 0.95)), ((3.72, 0.66), (4.52, 0.62)), ((3.18, 0.98), (4.16, 1.0))]
    for k, (p, q) in enumerate(pairs):
        p, q = np.array(p), np.array(q)
        d = q - p
        n = np.array([-d[1], d[0]])
        c.path(curve([p, p + 0.33 * d + 0.09 * n * (-1) ** k, p + 0.66 * d - 0.08 * n * (-1) ** k, q]), color="white", width=0.9)
    for k, (x, y, s) in enumerate(order):
        c.polygon(oval(x, y, 0.075, 0.034), fill=RESTORED, color="ink", width=0.6)
        c.segment((x, y), (x, y + 0.13), color=RESTORED, width=2.6)
        frond(c, x, y + 0.1, s, n=12, wide=0.36, fill=RESTORED, width=0.6, fine=0.25, ribs=4, bend=0.06)
    say(c, 4.05, 3.25, "no light, no waves", color="white")
    say(c, 4.05, 0.18, "(b)~restored")
