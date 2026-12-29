"""P1, Chapter 14, fig:p1-14-net-pots (section 5). The box with five rooms of Li, George and Marschner (1991), without and with a fungus."""

import numpy as np

from _p1_14 import DARK_SOIL, LEAF, ROOT, SOIL, STEM, head, lead, line, oval, ray, say, sh, taper, thread, w
from bhb.figlib import figure

PANELS = 2
W, H = w(1), 2.75
X = [0.10, 0.50, 0.95, 1.65, 2.10, 2.50]     # the walls and the sheets between the five rooms
Y0, Y1 = 0.42, 1.28


def clover(c, x, y, s, stalks):
    for deg, long, r in stalks:
        p = ray((x, y), deg, long * s)
        m = ray((x, y), 0.5 * (deg + 90), 0.55 * long * s)
        line(c, (x, y), m, p, color=STEM, width=1.4)
        for d in (deg - 82, deg, deg + 82):
            q = ray(p, d, 0.62 * r * s)
            c.polygon(oval(*q, 0.66 * r * s, 0.52 * r * s, turn=d), fill=LEAF, color="plastid", width=0.7)
            c.path([ray(q, d + 130, 0.30 * r * s), ray(q, d, 0.22 * r * s), ray(q, d - 130, 0.30 * r * s)], color="white", width=0.9)


def box(c, fungus):
    side = 0.41 if fungus else 0.10
    c.polygon([(X[0], Y0), (X[5], Y0), (X[5], Y1), (X[0], Y1)], fill=DARK_SOIL, color=None)
    a, b = X[2] - side, X[3] + side
    e = 0.012 * np.sin(np.linspace(0, 14, 24))
    y = np.linspace(Y0, Y1, 24)
    c.polygon(np.vstack([np.stack([a + e, y], 1), np.stack([b - e, y], 1)[::-1]]), fill=SOIL, color=None)
    x = 1.30
    for k, (u, v, z) in enumerate(((-0.10, -0.24, 0.50), (0.12, 0.26, 0.56), (-0.03, -0.10, 0.76), (0.05, 0.13, 0.74), (-0.16, -0.28, 0.26), (0.18, 0.27, 0.22))):
        taper(c, [(x, Y1 + 0.02), (x + u, Y1 - 0.45 * z), (x + v, Y1 - z)], 0.040, fill=ROOT, tip=0.4, color="ink", width=0.4)
    if fungus:
        for k, (m, z, r) in enumerate(((-1, 0.20, 0.72), (-1, 0.44, 0.70), (-1, 0.66, 0.66), (1, 0.24, 0.72), (1, 0.48, 0.69), (1, 0.69, 0.66))):
            thread(c, [(x + m * 0.20, Y1 - z + 0.03), (x + m * 0.45, Y1 - z), (x + m * r, Y1 - z - 0.03)], f"n{k}", width=1.1, wander=0.012, sides=4, long=0.12)
    for k in (1, 4):
        c.path([(X[k], Y0), (X[k], Y1 + 0.03)], color="ink", width=2.0)
    for k in (2, 3):
        c.path([(X[k], Y0), (X[k], Y1 + 0.03)], color="ink", width=1.8, dash="dashed")
    c.path([(X[0], Y1 + 0.08), (X[0], Y0), (X[5], Y0), (X[5], Y1 + 0.08)], color="ink", width=2.0)
    if fungus:
        clover(c, x, Y1, 1.0, ((90, 0.66, 0.17), (128, 0.60, 0.16), (52, 0.60, 0.16), (154, 0.52, 0.15), (26, 0.52, 0.15)))
    else:
        clover(c, x, Y1, 1.0, ((90, 0.36, 0.12), (145, 0.34, 0.11), (35, 0.34, 0.11)))
    say(c, 0.62, 0.14, "film")
    lead(c, (0.58, 0.25), (0.51, 0.40))
    say(c, 1.72, 0.14, "net")
    lead(c, (1.70, 0.25), (1.655, 0.40))
    head(c, 1.30, 2.32, "with fungus" if fungus else "without fungus")


@figure("p1-14-net-pots", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Two boxes seen from the side, each with five rooms. In the left box a clover without fungus fills the middle room with roots. The soil is pale, meaning emptied, only in "
            "the middle room and close to the net. In the right box the clover is larger, and threads pass the nets into the next rooms, where the soil is pale too. The outer rooms "
            "stay dark in both.")
def pots(a, b):
    for c, f in ((a, False), (b, True)):
        c.view(0, 2.6, 0, 2.45)
        box(c, f)
    a.caption = "roots"
    b.caption = "roots and threads"
