"""E4, Chapter 10, fig:e4-10-three-turns (04-limbs-under-water.md). The three ways in which an upper arm can move in its shoulder joint."""

import math

import numpy as np

from _e4_10 import CODE, MUD, ONE, SKIN, bone, curve, frame, oval, rod, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.0
SHOULDER = (0.62, 0.8)


def arm(p, turn, dash=False):
    """An upper arm bone from the shoulder outward, turned by `turn` degrees."""
    bone(p, frame(*SHOULDER, 1.0, 90 + turn), rod((0, -0.03), (0, -0.68), 0.17, 0.2, 0.62), ONE, 0.7, dash)


def swing(p, half):
    """A double arrow past the end of the arm, on a circle round the shoulder."""
    x, y = SHOULDER
    t = np.radians(np.linspace(-half, half, 40))
    q = np.stack([x + 0.86 * np.cos(t), y + 0.86 * np.sin(t)], axis=1)
    p.path(list(q), color="ink", width=1.3, arrow="<->")


def cup(p):
    x, y = SHOULDER
    p.circle((x, y), 0.055, fill="ink", color=None, n=30)


@figure("e4-10-three-turns", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels with an upper arm bone in a shoulder joint. Panel a, forward and back: the bone seen from above with a curved double arrow. Panel b, up and down: the bone seen from"
            " the front with a curved double arrow. Panel c, a turn about its own length: the bone with a ring-shaped arrow round its shaft, crossed out by a bar for Ichthyostega.")
def turns(a, b, c):
    for p in (a, b, c):
        p.view(0, 1.72, 0, 1.6)
    # from above: the head at the top
    body = curve([(0.62, 0.0), (0.64, 0.4), (0.6, 0.8), (0.57, 1.05), (0.52, 1.3), (0.33, 1.55), (0.14, 1.3), (0.09, 1.05), (0.06, 0.8), (0.02, 0.4), (0.04, 0.0)])
    a.polygon(body, fill=SKIN, color="ink", width=0.8)
    for x in (0.23, 0.43):
        a.circle((x, 1.27), 0.035, fill="ink", color=None, n=20)
    arm(a, 32, True)
    arm(a, -32, True)
    arm(a, 0)
    cup(a)
    swing(a, 38)
    a.caption = "forward and back"
    # from the front
    b.segment((0, 0.12), (1.72, 0.12), color="muted", width=1.2)
    b.polygon(oval(0.32, 0.82, 0.32, 0.26), fill=SKIN, color="ink", width=0.8)
    for x in (0.2, 0.44):
        b.circle((x, 1.02), 0.035, fill="ink", color=None, n=20)
    b.spline([(0.12, 0.78), (0.32, 0.72), (0.52, 0.78)], color="ink", width=0.7)
    arm(b, 32, True)
    arm(b, -32, True)
    arm(b, 0)
    cup(b)
    swing(b, 38)
    b.caption = "up and down"
    # about its own length
    c.polygon(oval(0.32, 0.82, 0.32, 0.26), fill=SKIN, color="ink", width=0.8)
    for x in (0.2, 0.44):
        c.circle((x, 1.02), 0.035, fill="ink", color=None, n=20)
    c.spline([(0.12, 0.78), (0.32, 0.72), (0.52, 0.78)], color="ink", width=0.7)
    x, y = 1.0, SHOULDER[1]
    t = np.radians(np.linspace(75, 285, 40))
    c.path([(x + 0.1 * math.cos(k), y + 0.25 * math.sin(k)) for k in t][::-1], color="ink", width=1.3)
    arm(c, 0)
    cup(c)
    t = np.radians(np.linspace(-75, 78, 40))
    c.path([(x + 0.1 * math.cos(k), y + 0.25 * math.sin(k)) for k in t], color="ink", width=1.3, arrow="->")
    c.segment((0.74, 1.16), (1.26, 0.44), color="ink", width=2.2)
    say(c, 1.02, 0.29, ["\\textit{Ichthyostega}:", "almost none"])
    c.caption = "a turn on itself"


