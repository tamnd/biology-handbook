"""E4, Chapter 9, fig:e4-09-first-forests. Two early trees beside a person, and two root systems from above.

Calamophyton 2 to 4 m tall, after Davies and others (2024) and the press text of their university; the tree of Gilboa
(crown Wattieza, trunk Eospermatopteris) at least 8 m, after Stein and others (2007). Plan of the roots after Stein and
others (2020): Eospermatopteris with many small roots around the foot, Archaeopteris with long branched roots, more than
11 m in places. Redrawn in outline; the number of twigs and the course of each root are restored."""
import math
import random

from _e4_09 import frond_tree, smooth, w

from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.0
M = 0.235


def root(c, x, y, a, L, wid, rng, depth=0):
    pts, t = [(x, y)], a
    n = 7
    for _ in range(n):
        t += rng.uniform(-0.25, 0.25)
        pts.append((pts[-1][0] + L / n * math.cos(t), pts[-1][1] + L / n * math.sin(t)))
    c.path(smooth(pts, 5), color="membrane", width=wid)
    if depth < 2:
        for i in (2, 4, 5):
            s = rng.choice((1, -1))
            root(c, *pts[i], a + s * rng.uniform(0.5, 0.9), L * rng.uniform(0.28, 0.42), wid * 0.6, rng, depth + 1)


@figure("e4-09-first-forests", size=(W, H), aspect="equal",
        alt="On the left, beside a scale from 0 to 8 metres, stand a person, a tree Calamophyton of about 3 metres and a tree Wattieza of 8 metres. "
            "Both trees have a bare trunk and a crown of divided branches without flat leaves. On the right two root systems are "
            "seen from above at one scale. That of the Gilboa tree is a small disc with short threads. That of Archaeopteris "
            "spreads long branched roots up to 11 metres from the trunk. A bar shows 5 metres.")
def forests(c):
    c.view(0, W, 0, H)
    g = 0.40
    c.segment((0.36, g), (3.05, g), color="ink", width=0.8)
    c.segment((0.36, g), (0.36, g + 8 * M), color="ink", width=0.6)
    for k in range(0, 9, 2):
        c.segment((0.30, g + k * M), (0.36, g + k * M), color="ink", width=0.6)
        c.text((0.28, g + k * M), str(k), pos="left")
    c.text((0.04, g + 8 * M + 0.22), "metres", pos="right")
    ph.person(c, (0.62, g), 1.7 * M)
    frond_tree(c, 1.18, g, 2.55 * M, 0.055, 11, 0.36, rng=random.Random(4), twig=0.06, base=2.4)
    frond_tree(c, 2.28, g, 6.35 * M, 0.11, 13, 0.36, rng=random.Random(6), twig=0.035, base=3.4)
    c.text((1.06, 0.20), r"\textit{Calamophyton}", pos="center")
    c.text((2.32, 0.20), r"\textit{Wattieza}", pos="center")
    m = 0.082
    rng = random.Random(9)
    x, y = 3.60, 2.60
    for i in range(46):
        t = 2 * math.pi * i / 46
        L = rng.uniform(1.2, 1.9) * m
        c.segment((x + 0.4 * m * math.cos(t), y + 0.4 * m * math.sin(t)), (x + L * math.cos(t), y + L * math.sin(t)), color="membrane", width=0.6)
    c.circle((x, y), 0.45 * m, color="membrane", width=0.8, fill="membrane", n=30)
    c.text((x + 0.24, y), "Gilboa tree", pos="right")
    x, y = 4.28, 1.38
    for i, (a, L) in enumerate(((8, 9.0), (52, 7.5), (100, 7.0), (150, 10.2), (205, 11.0), (250, 8.0), (300, 8.6), (335, 7.0))):
        root(c, x, y, math.radians(a), L * m, 2.2, random.Random(20 + i))
    c.circle((x, y), 0.55 * m, color="membrane", width=0.8, fill="membrane", n=30)
    c.text((4.28, 0.20), r"\textit{Archaeopteris}", pos="center")
    c.segment((4.80, 2.60), (4.80 + 5 * m, 2.60), color="ink", width=1.6)
    c.text((4.80 + 2.5 * m, 2.60), "5 m", pos="above")
