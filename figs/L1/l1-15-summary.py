"""L1, Chapter 15, fig:l1-15-summary. The chapter in three pictures: a river, two taps, a hill. A drawing."""

import math

from _l1_15 import CODE, ROLE, WATER, heat, role, slab, w  # noqa: F401
from bhb.figlib import figure, tint


def tap(c, x, y, s, wide):
    grey = tint("ink", 0.7)
    slab(c, x - 0.9 * s, x + 0.1 * s, y, y + 0.32 * s, grey, width=0.8)
    slab(c, x - 0.12 * s, x + 0.2 * s, y - 0.3 * s, y + 0.32 * s, grey, width=0.8)
    c.segment((x - 0.5 * s, y + 0.32 * s), (x - 0.5 * s, y + 0.62 * s), color="ink", width=1.2)
    c.segment((x - 0.75 * s, y + 0.62 * s), (x - 0.25 * s, y + 0.62 * s), color="ink", width=1.8)
    return x + 0.04 * s, y - 0.3 * s


@figure("l1-15-summary", size=(w(1), 2.45), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a, a river: a green band that gets thinner in three steps, marked P, H and C, with "
            "red wavy arrows of heat that leave at each step. Panel b, a tap: a small basin of algae under a wide "
            "open tap, and beside it a large basin of animals under a dripping tap. Panel c, a hill: a large circle "
            "with many small pale dots for prey and one dark dot for a hunter.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(0, 4.4, 0, 4.6)
    half = (0.95, 0.45, 0.16)
    y, top, low = 1.7, [(0.0, 1.7 + half[0])], [(0.0, 1.7 - half[0])]
    for x, h, n in ((1.15, half[0], half[1]), (2.55, half[1], half[2])):
        top += [(x, y + h), (x + 0.35, y + n)]
        low += [(x, y - h), (x + 0.35, y - n)]
    top.append((4.3, y + half[2]))
    low.append((4.3, y - half[2]))
    a.polygon(top + low[::-1], fill=ROLE["P"], color="ink", width=0.9)
    for x, letter, h, wd in ((0.75, "P", 0.95, 2.4), (2.1, "H", 0.45, 1.6), (3.55, "C", 0.16, 1.0)):
        role(a, x, y, letter, 0.34)
        heat(a, x, y + max(h, 0.36) + 0.12, 0.95, 90, waves=2, amp=0.1, width=wd)
    a.caption = "the river"
    for x, wide, r, h, level, fill in ((1.15, 0.24, 0.42, 0.75, 0.6, ROLE["P"]), (3.15, 0.0, 0.95, 1.6, 1.4, ROLE["H"])):
        px, py = tap(b, x, 3.4, 0.85, wide)
        slab(b, x - r, x + r, 0.35, 0.35 + level, fill, edge=None)
        if wide:
            slab(b, px - wide / 2, px + wide / 2, 0.35 + level, py, fill, edge=None)
        else:
            for v in (2.1, 2.6):
                b.circle((px, v), 0.07, fill=fill, color="ink", width=0.6)
        b.path([(x - r, 0.35 + h), (x - r, 0.35), (x + r, 0.35), (x + r, 0.35 + h)], color="ink", width=1.3)
    b.caption = "the tap"
    c.circle((2.2, 2.2), 1.95, fill=tint("plastid", 0.88), color="muted", width=0.9)
    n = 60
    for k in range(4, n + 4):
        r, t = 1.8 * math.sqrt(k / (n + 4)), 2.39996 * k
        c.circle((2.2 + r * math.cos(t), 2.2 + r * math.sin(t)), 0.07, fill=tint("rna", 0.45), color="ink", width=0.4)
    c.circle((2.2, 2.2), 0.2, fill="ink", color=None)
    c.caption = "the hill"
