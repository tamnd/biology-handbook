"""E4, Chapter 8, fig:e4-08-trilobite (02-trilobites-in-a-queue.md). A trilobite from above, one ring cut across, and five Ampyx in a line.

(a) is a general trilobite of the Ordovician with a rounded head shield and eleven rings. (b) follows the words of
Hou, Hughes and Hopkins (2021) on Triarthrus: two branches on each limb, the lower a walking leg, the upper a gill with a
comb of threads; the number and the angle of the threads are chosen for a clear drawing. (c) follows the description of
Ampyx priscus by Vannier and co-workers (2019): a mean body length of 18.3 mm, no eyes, one spine in front, two long
spines that point back over the next animal."""

import numpy as np

from _e4_08 import HARD, SOFT, W, ampyx, bar, curve, lead, oval, say, trilobite
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

H = 3.58


@figure("e4-08-trilobite", size=(W, H), aspect="equal",
        alt="A trilobite from above with its three strips, one ring cut across with a walking leg and a gill on each side, and five small trilobites with long spines in a line.")
def trilobite_figure(c):
    c.view(0, W, 0, H)
    # (a) from above
    x, y, s = 1.33, 2.30, 2.2
    say(c, 0.03, 3.43, "(a)", pos="right")
    trilobite(c, x, y, s, width=0.9)
    for m in (1, -1):
        c.path([(x - 0.52 * s, y + m * 0.062 * s), (x - 0.31 * s, y + m * 0.074 * s), (x + 0.17 * s, y + m * 0.108 * s), (x + 0.54 * s, y + m * 0.108 * s)], color="accent", width=1.1, dash="dashed")
    for u, t in ((0.33, "head shield"), (-0.07, "rings"), (-0.42, "tail shield")):
        px = x + u * s
        say(c, px + (0.1 if u < -0.3 else 0), 3.22, t)
        lead(c, (px, 3.13), (px, y + {0.33: 0.236, -0.07: 0.235, -0.42: 0.115}[u] * s))
    say(c, x + 0.02 * s, 1.52, "side strip", color="ink")
    lead(c, (x + 0.02 * s, 1.61), (x + 0.02 * s, y - 0.19 * s))
    say(c, x - 0.38 * s, 1.52, "middle strip")
    lead(c, (x - 0.35 * s, 1.61), (x - 0.27 * s, y - 0.02 * s))
    # (b) one ring cut across
    X, Y = 3.98, 2.42
    say(c, 2.72, 3.43, "(b)", pos="right")
    c.segment((2.86, 1.80), (5.10, 1.80), color="muted", width=1.4)
    for m in (1, -1):
        q = lambda p, m=m: np.array(p) * np.array([m, 1]) + np.array([X, Y])         # noqa: E731
        shaft = curve([(0.20, 0.10), (0.48, 0.10), (0.80, 0.02), (1.00, -0.09)], 14)
        for k in range(3, len(shaft), 2):
            p0 = shaft[k]
            ln = 0.27 - 0.0035 * k
            c.path(q(curve([p0, p0 + np.array([0.02, -0.5 * ln]), p0 + np.array([-0.015, -ln])], 6)), color="rna", width=1.0)
        c.polygon(q(sh.tube(shaft, np.linspace(0.07, 0.03, len(shaft)))), fill=SOFT, color="ink", width=0.7)
        joints = [(0.19, 0.0), (0.37, -0.07), (0.55, -0.20), (0.70, -0.35), (0.79, -0.48), (0.84, -0.57), (0.87, -0.62)]
        for k in range(len(joints) - 1):
            a, b = np.array(joints[k]), np.array(joints[k + 1])
            wd = 0.105 - 0.013 * k
            c.polygon(q(sh.tube(np.linspace(a, b, 6), np.linspace(wd, wd * 0.86, 6))), fill=SOFT, color="ink", width=0.7)
    body = curve([(-0.20, 0.02), (-0.24, 0.16), (-0.18, 0.33), (0.0, 0.39), (0.18, 0.33), (0.24, 0.16), (0.20, 0.02), (0.0, -0.05)], 8, True)
    c.polygon(body + np.array([X, Y]), fill=SOFT, color="ink", width=0.8)
    c.polygon(oval(X, Y + 0.17, 0.085, 0.075), fill="white", color="ink", width=0.7)
    c.circle((X, Y + 0.32), 0.028, fill="white", color="ink", width=0.7, n=20)
    c.circle((X, Y + 0.015), 0.025, fill="white", color="ink", width=0.7, n=20)
    arch = curve([(-1.17, 0.13), (-0.95, 0.30), (-0.62, 0.38), (-0.33, 0.33), (-0.22, 0.42), (0.0, 0.50), (0.22, 0.42), (0.33, 0.33), (0.62, 0.38), (0.95, 0.30), (1.17, 0.13)], 10)
    c.polygon(sh.tube(arch, np.full(len(arch), 0.075)) + np.array([X, Y]), fill=HARD, color="ink", width=0.8)
    say(c, X, 3.22, "hard cover")
    lead(c, (X, 3.13), (X, Y + 0.54))
    say(c, 2.72, 1.98, "gill", pos="right")
    lead(c, (2.98, 2.03), (3.20, 2.21))
    say(c, X, 1.62, "walking leg")
    lead(c, (X + 0.2, 1.71), (X + 0.52, 2.17))
    # (c) the queue
    say(c, 0.03, 1.22, "(c)", pos="right")
    s = 0.72                        # one body of 18.3 mm
    for k in range(5):
        ampyx(c, 1.18 + 0.78 * k, 0.72 + (0.0, 0.02, -0.015, 0.015, 0.0)[k], s)
    two = 20 / 18.3 * s
    bar(c, 0.35, 0.35 + two, 0.22, "2 cm")
