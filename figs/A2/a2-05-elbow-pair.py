"""A2, Chapter 5, fig:a2-05-elbow-pair (section 1). One arm, bent and stretched, with the muscle that works in each case."""

import numpy as np

from _a2_05 import REST, WORK, Arm, lead, say, tube, w
from bhb.figlib import figure

W, H = w(1), 2.95
S = 1 / 200
ALT = ("Two side views of the same arm with its bones. Panel a, lift: the muscle on the front of the upper arm is short, thick and dark, the muscle on the back is "
       "long, thin and pale, and the forearm points up. An arrow along the front muscle shows its pull. Panel b, push: the muscle on the back is short, thick and "
       "dark, the front one is long and pale, and the forearm is stretched out against a wall. An arrow along the back muscle shows its pull towards the shoulder. "
       "In both panels a dot marks the hinge of the elbow.")


def palm(a):
    """A hand laid flat against a wall, with the fingers up."""
    x = a.f(272, 0)
    return [tube([a.f(225), a.f(262, 4)], np.array([44, 46]) * a.s), tube([x + np.array([0, -34]) * a.s, x + np.array([2, 30]) * a.s, x + np.array([5, 92]) * a.s], np.array([26, 30, 22, 16]) * a.s)]


@figure("a2-05-elbow-pair", size=(W, H), panels=2, cols=2, aspect="equal", alt=ALT)
def pair(a, b):
    pw = W / 2 - 0.06
    for c in (a, b):
        c.view(0, pw, 0, H - 0.30)
    p = Arm(a, (0.98, 0.50), S, up=94, fore=58)
    p.skin([p.fist()], upper=345, wide=(120, 116, 122, 104, 80))
    p.bones()
    p.triceps(30, REST, bow=6)
    p.biceps(56, WORK, ends=0.20, bow=16)
    p.hinge()
    p.fingers()
    p.cut()
    a.arrow(p.u(128, 32), p.u(212, 31), color="white", width=2.2)
    say(a, 0.02, 1.62, "back", pos="right")
    lead(a, (0.36, 1.62), p.u(172, -36))
    say(a, 1.50, 2.30, "front", pos="right")
    lead(a, (1.48, 2.27), p.u(222, 34))
    a.caption = "lift"

    q = Arm(b, (1.12, 0.86), S, up=125, fore=-8)
    wall = 2.52
    b.polygon([(wall, 0.05), (pw - 0.01, 0.05), (pw - 0.01, H - 0.36), (wall, H - 0.36)], fill="light", color=None)
    b.segment((wall, 0.05), (wall, H - 0.36), color="ink", width=1.2)
    q.skin(palm(q), upper=345, wide=(126, 128, 132, 108, 80))
    q.bones()
    q.biceps(26, REST, ends=0.12, bow=8)
    q.triceps(52, WORK, ends=0.18, bow=14)
    q.hinge()
    q.cut()
    b.arrow(q.u(96, -33), q.u(180, -34), color="white", width=2.2)
    say(b, 1.36, 2.36, "front", pos="right")
    lead(b, (1.34, 2.34), q.u(190, 25))
    say(b, 0.02, 0.70, "back", pos="right")
    lead(b, (0.34, 0.78), q.u(118, -48))
    b.caption = "push"
