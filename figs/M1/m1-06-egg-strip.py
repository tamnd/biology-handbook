"""M1, Chapter 6, fig:m1-06-egg-strip (section 1). What heat does to the folded chains of egg white, in four steps, with a made-up chain of 19 beads."""

import numpy as np

from _m1_06 import beads, hexagon, inch, net, say, wander
from bhb.figlib import figure

PANELS = 4
W, H = 5.24, 3.55
PW, PH = 2.58, 1.42
S, R = 0.155, 0.052


def loose(at, ways):
    """The folded chain with its last six beads swung out, one in each direction of ways (degrees)."""
    p = hexagon((0, 0), S)[:13]
    for a in np.radians(ways):
        p = np.vstack([p, p[-1] + S * np.array([np.cos(a), np.sin(a)])])
    return np.asarray(at) + p


@figure("m1-06-egg-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: three compact chains of beads, each with its seven filled oily beads in the middle and twelve open beads around them. Panel b: in each "
            "chain a part has swung out, and one or two filled beads lie open to the water. Panel c: the three chains lie open as long bent threads, with filled "
            "and open beads in the same order as before. Panel d: the three threads lie across each other in one net, held together where filled beads of different "
            "chains touch.")
def strip(*panels):
    words = ("folded, oily beads inside", "heat shakes a part loose", "open chains, oily beads out", "oily beads cling: one net")
    for c, t in zip(panels, words, strict=True):
        inch(c)
        c.view(0, PW, 0, PH)
        c.caption = t
    a, b, op, last = panels
    for x, y in ((0.45, 0.88), (1.31, 0.52), (2.17, 0.90)):
        beads(a, hexagon((x, y), S), R)
    for x, y, ways in ((0.40, 0.40, (70, 95, 60, 20, -10, -40)), (1.25, 0.40, (50, 80, 110, 80, 40, 10)), (2.12, 0.42, (100, 80, 110, 140, 170, 190))):
        beads(b, loose((x, y), ways), R)
    for x, y, seed in ((0.63, 1.05, 4), (1.91, 1.02, 5), (1.25, 0.35, 8)):
        beads(op, wander((x, y), 0.96 * S, seed, bend=0.9, box=(7.6 if x < 1 else 8.2, 3.6)), R)
    net(last, (PW / 2, PH / 2), S, R)
    say(a, 1.31, 1.22, "water")
