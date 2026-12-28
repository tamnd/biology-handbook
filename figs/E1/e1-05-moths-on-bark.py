"""E1, Chapter 5, fig:e1-05-moths-on-bark. The two forms of the peppered moth on bark with lichens and on dark bare bark.
Our own drawing, not to scale."""

import random

from _e1_05 import CODE, moth, w  # noqa: F401
from bhb.figlib import figure, tint

X1, Y1 = 4.4, 4.2


def bark(c, dark, rng):
    c.polygon([(0, 0), (X1, 0), (X1, Y1), (0, Y1)], fill=tint("ink", 0.3 if dark else 0.86), color="ink", width=0.8)
    for k in range(9):
        x = 0.28 + 0.48 * k
        y = 0.12
        while y < Y1 - 0.5:
            h = 0.5 + 0.7 * rng.random()
            e = min(Y1 - 0.1, y + h)
            c.spline([(x + 0.05 * rng.uniform(-1, 1), y + (e - y) * j / 4) for j in range(5)],
                     color=tint("ink", 0.05 if dark else 0.55), width=0.8)
            y = e + 0.18
    if not dark:
        spots = [(0.5, 3.7, 0.3), (1.9, 3.75, 0.26), (3.75, 3.65, 0.34), (0.45, 1.9, 0.32), (2.1, 2.05, 0.33),
                 (3.95, 1.95, 0.28), (0.75, 0.45, 0.33), (2.3, 0.5, 0.28), (3.7, 0.5, 0.32), (1.3, 0.95, 0.2),
                 (2.95, 3.55, 0.22), (1.2, 3.25, 0.22), (3.0, 1.1, 0.2), (0.35, 2.85, 0.24), (4.1, 2.8, 0.2)]
        for x, y, r in spots:
            c.circle((x, y), r, fill=tint("ink", 0.94), color=tint("ink", 0.45), width=0.6)
            for _ in range(int(60 * r)):
                q = 0.75 * r
                c.circle((x + rng.uniform(-q, q) * 0.8, y + rng.uniform(-q, q) * 0.8), 0.035, color=None,
                         fill=tint("ink", 0.3))


@figure("e1-05-moths-on-bark", size=(w(0.95), 3.1), panels=2, cols=2, aspect="equal",
        alt="Two drawings of bark, side by side, each with the same two moths resting on it, one pale with dark speckles"
            " and one dark. In panel a the bark is pale grey with round patches of lichen; the pale moth is hard to see"
            " and the dark moth stands out. In panel b the bark is dark and bare; the dark moth is hard to see and the"
            " pale moth stands out.")
def moths_on_bark(a, b):
    for c, dark, cap in ((a, False, "bark with lichens"), (b, True, "dark bare bark")):
        bark(c, dark, random.Random(5))
        moth(c, 1.3, 2.55, s=0.72)
        moth(c, 3.05, 2.55, s=0.72, dark=True)
        for x, name in ((1.15, "pale form"), (3.2, "dark form")):
            c.text((x, Y1 + 0.3), "\\strut " + name, pos="above", gap=1)
            c.segment((x, Y1 + 0.28), (1.3 if x < 2 else 3.05, 3.1), color="accent", width=0.9)
        c.caption = cap
