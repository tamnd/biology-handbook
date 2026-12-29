"""P1, Chapter 13, fig:p1-13-two-sides (01-a-bean-turns-to-the-window.md). A straight and a bent shoot with marks. The bent one is a true piece of a ring: the inner gaps keep
their length, and the outer length is the inner length plus thickness times angle."""

import math

import numpy as np

from _p1_13 import SOFT, Tissue, bent, lead, light, say, w
from bhb.figlib import figure

W, H = w(1), 3.05
D, GAPS, G, DEG = 0.34, 4, 0.33, 48
LOW, TOP = 0.30, 0.52


def shoot(c, x, deg):
    inner = GAPS * G
    arc = inner + D / 2 * math.radians(deg)
    p = bent(x, 0.16, LOW, arc, deg, TOP, n=240)
    t = Tissue(p, D, tip=1.1)
    c.polygon(t.edge(), fill=SOFT, color="ink", width=1.0)
    s = np.linspace(LOW, LOW + arc, GAPS + 1) / (LOW + arc + TOP)
    for q in s:
        for m in (-1, 1):
            c.circle(tuple(t.at(q, m)), 0.036, fill="ink", color=None)
    return p, t, s


@figure("p1-13-two-sides", size=(W, H), aspect="equal",
        alt="Two shoots side by side. The first is straight, with the same four gaps between marks on its left and right side. The second bends to the left, where light arrows "
            "come from. On its left side, the inner side of the bend, the gaps between the marks are as before, and on its right side, the outer side, each gap is wider. "
            "The angle between the old and the new direction of the tip is marked.")
def two_sides(c):
    c.view(0, W, 0, H)
    shoot(c, 0.95, 0)
    x = 3.72
    p, t, s = shoot(c, x, DEG)
    light(c, 2.02, 2.52, 1.72, 1.36, 1.00)
    say(c, 2.27, 0.76, "light")
    # the angle: the old direction, and the new one from the place where the two lines meet
    r = p[-1] - p[0]
    a = math.radians(90 + DEG)
    k = r[0] / math.cos(a)
    q = np.array([x, p[-1][1] - k * math.sin(a)])
    c.path([q, q + [0, 1.52]], color="muted", width=0.9, dash="dashed")
    e = np.array([math.cos(a), math.sin(a)])
    c.path([p[-1] + e * 0.06, p[-1] + e * 0.40], color="muted", width=0.9, dash="dashed")
    v = np.radians(np.linspace(90, 90 + DEG, 24))
    c.path(q + (np.hypot(*(p[-1] - q)) + 0.24) * np.stack([np.cos(v), np.sin(v)], 1), color="ink", width=0.8)
    say(c, x + 0.10, q[1] + np.hypot(*(p[-1] - q)) + 0.24, "the turn", pos="right")
    m = t.at((s[1] + s[2]) / 2, 1) + [0.04, 0.0]
    say(c, x + 0.52, m[1] - 0.10, "wider gaps", pos="right")
    lead(c, (x + 0.52, m[1] - 0.10), m)
    m = t.at((s[0] + s[1]) / 2, -1) + [-0.04, 0.0]
    say(c, x - 0.44, m[1] - 0.24, "gaps as before", pos="left")
    lead(c, (x - 0.46, m[1] - 0.22), m)
    say(c, 1.30, 1.18, "equal gaps", pos="right")
    lead(c, (1.30, 1.18), (0.95 + D / 2 + 0.04, 0.16 + LOW + 2.5 * G - 0.10))
