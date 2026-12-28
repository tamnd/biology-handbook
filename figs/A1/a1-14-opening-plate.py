"""A1, Chapter 14, fig:a1-14-opening-plate (index.md). An orange-spotted mudskipper on the mud at low tide."""

import numpy as np

from _a1_14 import CLEAR, CODE, MUD, SKIN, curve, lead, mudskipper, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3
FAR = 2.05


@figure("a1-14-opening-plate", size=(W, H), aspect="equal",
        alt="A mud bank at low tide. In the middle a small fish stands on wet mud, seen from the side: a blunt head with two eyes on top, a body that tapers to a tail fin, two fins"
            " on its back, and a strong front fin that props the head up. Behind it a trail of paired marks leads back to the edge of the water at the left, where the back and the eyes"
            " of a second fish show. At the right stand the roots of a mangrove.")
def plate(c):
    c.view(0, W, 0, H)
    edge = curve([(1.62, FAR), (1.28, 1.72), (1.02, 1.42), (1.0, 1.05), (0.72, 0.72), (0.66, 0.42)])
    c.polygon([(0.02, 0.42), (W - 0.02, 0.42), (W - 0.02, FAR), (0.02, FAR)], fill=MUD, color=None)
    c.polygon([(0.02, FAR), *edge, (0.02, 0.42)], fill=CLEAR, color=None)
    c.path(edge, color="ink", width=0.8)
    c.segment((0.02, FAR), (W - 0.02, FAR), color="muted", width=0.8)
    # the second fish, in the water
    c.polygon([*curve([(0.2, 1.42), (0.34, 1.47), (0.52, 1.5), (0.64, 1.51), (0.66, 1.57), (0.72, 1.575), (0.75, 1.52), (0.77, 1.56), (0.83, 1.55), (0.85, 1.47), (0.87, 1.42)], n=6)], fill=SKIN, color="ink", width=0.8)
    for x in (0.695, 0.805):
        c.circle((x, 1.545), 0.014, fill="ink", color=None, n=12)
    for y, a, b in ((1.4, 0.1, 0.95), (1.33, 0.25, 0.84), (1.02, 0.12, 0.5), (0.7, 0.2, 0.52), (1.82, 0.4, 0.85)):
        c.segment((a, y), (b, y), color="muted", width=0.7)
    # the trail: two rows of dents
    for k in range(5):
        x = 1.18 + 0.235 * k
        for dx, y in ((0.0, 1.16), (0.07, 0.86)):
            if k in (0, 4) and y > 1:
                continue
            c.polygon(oval(x + dx, y, 0.055, 0.026, turn=12), fill=tint("ink", 0.45), color=None)
    # the mangrove: a stem with roots that arch down to the mud
    roots = [[(4.71, 2.75), (4.5, 2.5), (4.34, 2.0), (4.28, 1.5)], [(4.72, 2.6), (4.58, 2.35), (4.52, 1.8), (4.56, 1.28)], [(4.72, 2.7), (4.94, 2.45), (5.06, 1.95), (5.08, 1.45)],
             [(4.73, 2.5), (4.84, 2.2), (4.83, 1.7), (4.8, 1.2)], [(4.72, 2.95), (4.42, 2.75), (4.14, 2.25), (4.03, 1.72)]]
    for r in roots:
        c.polygon(oval(r[-1][0], r[-1][1] + 0.005, 0.1, 0.03), fill=tint("ink", 0.62), color=None)
    for r in roots:
        c.polygon(sh.tube(curve(r), np.linspace(0.1, 0.055, 37)), fill=tint("muted", 0.45), color="ink", width=0.6)
    c.polygon(sh.tube(curve([(4.72, H), (4.71, 2.8), (4.73, 2.45)]), 0.17), fill=tint("muted", 0.45), color="ink", width=0.6)
    # the fish
    c.polygon(oval(2.95, 0.965, 1.0, 0.045), fill=tint("ink", 0.68), color=None)
    bend, tip = mudskipper(c, 2.35, 0.97, 1.55, lift=0.14, tip=(0.8, 0.0), spots=True, width=1.0)
    say(c, 2.95, 0.2, "orange-spotted mudskipper, up to about 10 cm")
    say(c, 3.72, 0.66, "front fin", pos="right")
    lead(c, (3.69, 0.69), (tip[0] - 0.05, tip[1] + 0.07))
    say(c, 1.25, 0.6, "marks of both front fins", pos="right")
    lead(c, (1.75, 0.69), (1.72, 0.81))
    say(c, 0.08, 2.3, "water's edge", pos="right")
    lead(c, (0.86, 2.2), (1.33, 1.8))
    say(c, 4.02, 3.05, "mangrove roots", pos="left")
    lead(c, (4.05, 3.02), (4.34, 2.66))
