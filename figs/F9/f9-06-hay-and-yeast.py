"""F9, Chapter 6, fig:f9-06-hay-and-yeast. Why two honest results differ: spores in the hay. Not to scale."""

import math

from _f9_06 import BROTH, CLOUD, CODE, blob, bulb, life, specks, tube, w, words  # noqa: F401
from bhb.figlib import figure


def spores(c, x, y, pts=((-0.3, -0.25), (0.05, -0.38), (0.33, -0.2), (0.0, -0.1))):
    for dx, dy in pts:
        c.polygon([(x + dx + 0.13 * math.cos(t), y + dy + 0.08 * math.sin(t)) for t in (k * math.pi / 12 for k in range(24))],
                  fill="white", color="accent", width=1.4)


@figure("f9-06-hay-and-yeast", size=(w(1), 3.3), aspect="equal",
        alt="Two rows of three flasks. Yeast broth, Pasteur 1860: boiled and empty, opened on a mountain, clear, 1 of 20"
            " changed. Infusion of hay, Pouchet 1863: boiled with a few ovals left, opened on a mountain, dark, 8 of 8"
            " changed. A note says that spores stand the heat.")
def hay_and_yeast(c):
    c.view(0, 15.87, -0.6, 9.3)
    xs = (5.4, 9.2, 13.0)
    for x, t in zip(xs, ("boiled", "opened on a mountain", "after some days")):
        words(c, x, 8.9, [t], color="ink")
    for row, (y, head) in enumerate(((6.1, ["yeast broth", "Pasteur, 1860"]), (2.2, ["infusion of hay", "Pouchet and", "partners, 1863"]))):
        words(c, 1.65, y + 0.1, [head[0]], color="ink")
        words(c, 1.65, y - 0.4 - 0.25 * (len(head) - 2), head[1:], 0.5)
        for k, x in enumerate(xs):
            done = row == 1 and k == 2
            bulb(c, x, y, 0.95, 0.1, fill=CLOUD if done else BROTH)
            tube(c, [(x, y + 0.88), (x, y + 1.3), (x, y + 1.85)], 0.15)
            if k == 1:
                specks(c, x - 0.75, x + 0.75, y + 2.0, y + 2.3, 4, 3 + row, r=0.045, color="muted")
            else:
                c.circle((x, y + 1.9), 0.15, color="ink", width=1.0, fill="ink")
            if k < 2:
                c.arrow((x + 1.35, y), (x + 2.45, y), color="muted", width=1.2)
            if row == 1 and k < 2:
                spores(c, x, y)
        for dx in (-0.36, 0, 0.36):
            blob(c, xs[0] + dx, y - 1.72, 0.3, 0.62)
    life(c, xs[2], 2.2, 0.95, 0.1, 34, 5)
    words(c, xs[2], 6.1 - 1.4, ["1 of 20 changed"], color="ink")
    words(c, xs[2], 2.2 - 1.4, ["8 of 8 changed"], color="accent")
    c.segment((9.2, 1.72), (9.2, 0.85), color="muted", width=0.8)
    words(c, 9.2, 0.22, ["spores that", "stand the heat"], 0.46)
