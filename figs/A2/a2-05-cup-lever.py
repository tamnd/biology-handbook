"""A2, Chapter 5, fig:a2-05-cup-lever (section 2). The forces on a level forearm with a cup, to scale."""

import numpy as np

from _a2_05 import REST, SKIN, Arm, lead, mug, oval, say, tube, w
from bhb.figlib import figure

W, H = w(1), 3.45
S = 1 / 102            # inches for one millimetre
N = 1.86 / 81.5        # inches for one newton
PULL, ARM, CUP = 81.5, 1.68 * 9.81, 0.40 * 9.81
ALT = ("Side view of an arm at the elbow, upper arm upright, forearm level, with a cup in the hand at the right. Three arrows act on the forearm. A long arrow up at "
       "4.7 centimetres from the hinge is the muscle, 82 newtons. A short arrow down at 16 centimetres is the weight of forearm and hand, 16 newtons. A shorter "
       "arrow down at 33 centimetres is the cup, 3.9 newtons. Below the arm a line with three distances from the hinge.")


@figure("a2-05-cup-lever", size=(W, H), aspect="equal", alt=ALT)
def lever(c):
    c.view(0, W, 0, H)
    a = Arm(c, (0.80, 1.36), S)
    hand = [oval(*a.f(272, 0), 44 * S, 34 * S), oval(*a.f(305, -14), 42 * S, 15 * S)]
    a.skin(hand, upper=290, wide=(100, 100, 100, 92, 78), low=(78, 86, 76, 60, 50))
    a.bones()
    a.triceps(30, REST, bow=4)
    a.biceps(44, REST, bow=14)
    a.cut(203)
    x, y = a.f(330, 40)
    mug(c, x, y, 78 * S, 84 * S, handle=1)
    thumb = tube([a.f(252, 2), a.f(282, 28), a.f(312, 44)], np.array([34, 24, 22, 12]) * S)
    c.polygon(thumb, fill=SKIN, color="ink", width=1.0)
    c.polygon(oval(*a.f(262, 9), 27 * S, 23 * S), fill=SKIN, color=None)
    for d in (47, 160, 330):
        c.segment(a.f(d, 0 if d < 330 else -34), (a.f(d)[0], {47: 0.66, 160: 0.42, 330: 0.18}[d]), color="muted", width=0.7, dash="dashed")
    c.segment(a.E, (a.E[0], 0.12), color="muted", width=0.7, dash="dashed")
    for d, v, words in ((47, 0.68, "4.7 cm"), (160, 0.44, "16 cm"), (330, 0.20, "33 cm")):
        c.arrow((a.E[0], v), (a.f(d)[0], v), color="ink", width=1.0)
        say(c, a.f(d)[0] + 0.07, v, words, pos="right")
    p = a.f(47, 8)
    c.arrow(p, (p[0], p[1] + PULL * N), color="accent", width=3.0)
    say(c, p[0] + 0.52, p[1] + PULL * N * 0.80, "muscle, 82 N", pos="right", color="accent")
    lead(c, (p[0] + 0.50, p[1] + PULL * N * 0.80), (p[0] + 0.05, p[1] + PULL * N * 0.80))
    q = a.f(160, 0)
    c.circle(q, 0.03, fill="ink", color=None)
    c.arrow(q, (q[0], q[1] - ARM * N), color="ink", width=2.4)
    say(c, q[0] - 0.10, q[1] + 1.02, "forearm and hand, 16 N", pos="right")
    lead(c, (q[0] + 0.10, q[1] + 0.92), (q[0] + 0.02, q[1] + 0.05))
    c.circle((x, y), 0.022, fill="ink", color=None)
    c.arrow((x, y), (x, y - CUP * N), color="ink", width=1.6)
    say(c, x - 0.12, q[1] + 1.02, "cup, 3.9 N", pos="right")
    lead(c, (x, q[1] + 0.92), (x, y + 0.05))
    a.hinge(5)
