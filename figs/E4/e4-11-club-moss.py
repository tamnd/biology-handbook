"""E4, Chapter 11, fig:e4-11-club-moss (01-a-forest-of-giant-club-mosses.md). The bark, the trunk cut across, and the growth.

Leaf cushions: a pattern after descriptions of Lepidodendron. Thickness of the bark: D'Antonio and co-workers (2020). Growth as a
pole first and a crown last: Thomas and Cleal (2018). The soft zone, the leaves and the crown are restored."""

import numpy as np

from _e4_11 import BARK, CODE, LEAF, club_moss, curve, hand, lead, oval, say, tuft, w, young_pole  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3


def cushion(c, x, y, a, b):
    """One leaf cushion: a diamond with bent sides, the scar of the leaf in its upper part, and a line below it."""
    side = lambda s: [(x, y + b), (x + 0.32 * s * a, y + 0.55 * b), (x + s * a, y + 0.02 * b), (x + 0.36 * s * a, y - 0.5 * b), (x, y - b)]  # noqa: E731
    c.polygon(np.concatenate([curve(side(1), n=6), curve(side(-1), n=6)[::-1]]), fill=tint("membrane", 0.62), color="ink", width=0.7)
    c.polygon([(x, y + 0.42 * b), (x + 0.36 * a, y + 0.2 * b), (x, y + 0.05 * b), (x - 0.36 * a, y + 0.2 * b)], fill=tint("membrane", 0.2), color="ink", width=0.5)
    c.segment((x, y + 0.05 * b), (x, y - 0.72 * b), color="ink", width=0.5)


@figure("e4-11-club-moss", size=(W, H), aspect="equal",
        alt="Three drawings. Part a, bark: rows of diamond-shaped cushions, each with a small leaf scar, and a hand for scale. Part b, trunk cut across: a thin dark core of wood, a wide"
            " pale zone of soft tissue and a brown outer ring of bark; a bar shows 50 centimetres. Part c, growing up: a low tuft, a short pole with a tuft of long leaves, a taller pole,"
            " and a full tree that forks at the top; a bar shows 10 metres.")
def club(c):
    c.view(0, W, 0, H)
    # (a) the bark; 1 cm = 0.055 in, so a cushion is 5 cm high and a hand 18.5 cm long
    x0, x1, y0, y1 = 0.115, 1.425, 1.796, 3.09
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=BARK, color=None)
    a, b = 0.075, 0.137
    for row in range(-1, 12):
        for col in range(-1, 10):
            x, y = x0 + 0.075 + col * 0.163 + (row % 2) * 0.0815, y0 - 0.005 + row * 0.147
            if x - a > x0 - 0.001 and x + a < x1 + 0.001 and y - b > y0 - 0.001 and y + b < y1 + 0.001:
                cushion(c, x, y, a, b)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.9, closed=True)
    hand(c, 2.0, 1.86, 18.5 * 0.055, flip=True)
    say(c, 0.12, 1.55, "(a)~bark", pos="right")
    # (b) the trunk cut across, one metre wide: 1 cm = 0.0145 in
    k, x, y = 0.0145, 3.6, 2.5
    r = sh.rng("trunk")
    ring = sh.blob(50 * k, 50 * k, rough=0.02, rs=r, n=60)
    c.polygon(ring + (x, y), fill=tint("membrane", 0.2), color="ink", width=1.0)
    c.polygon(oval(x, y, 45 * k), fill=tint("membrane", 0.92), color=None)
    c.path(oval(x, y, 45 * k), color="ink", width=0.7, dash="dashed", closed=True)
    c.polygon(oval(x, y, 5.5 * k), fill=tint("ink", 0.35), color="ink", width=0.8)
    say(c, 4.5, 3.08, "bark", pos="right")
    lead(c, (4.47, 3.06), (x + 47.5 * k * np.cos(0.75), y + 47.5 * k * np.sin(0.75)))
    say(c, 4.5, 2.62, "soft zone", pos="right")
    lead(c, (4.47, 2.61), (x + 0.42, y + 0.06))
    say(c, 4.5, 2.16, "wood", pos="right")
    lead(c, (4.47, 2.17), (x + 0.07, y - 0.04))
    c.segment((4.5, 1.76), (4.5 + 50 * k, 1.76), color="ink", width=1.6)
    say(c, 4.5 + 25 * k, 1.89, "50 cm")
    say(c, 2.9, 1.55, "(b)~trunk cut across", pos="right")
    # (c) growing up; 1 m = 0.036 in
    m, g = 0.036, 0.1
    c.segment((1.3, g), (5.05, g), color="ink", width=0.8)
    tuft(c, 1.6, g + 0.035, 0.12, 0.12, n=11, width=0.6, droop=0.0)
    young_pole(c, 2.35, g, 10 * m, 0.045, tuft_long=0.2)
    young_pole(c, 3.2, g, 22 * m, 0.05, tuft_long=0.24)
    club_moss(c, 4.2, g, 34 * m, 0.055, share=0.78, depth=2, width=0.5, marks=False, leaf=0.06, grain=0.006)
    say(c, 0.12, 0.98, "(c)~growing up", pos="right")
    for p, q in ((1.8, 2.1), (2.6, 2.95), (3.45, 3.8)):
        c.arrow((p, 0.3), (q, 0.3), color="muted", width=1.1)
    c.segment((0.2, 0.3), (0.2 + 10 * m, 0.3), color="ink", width=1.6)
    say(c, 0.2 + 5 * m, 0.43, "10 m")
