"""M1, Chapter 7, fig:m1-07-opening-plate. A tendon and a jelly: one protein in two arrangements. A drawing, not to scale."""

import math

import numpy as np

from _m1_07 import SHADES, curve, inch, lead, say, sh, tint, tubes, w, winding
from bhb.figlib import figure

W, H = w(1), 3.60
ROPES, NET, R = np.array([2.36, 2.42]), np.array([4.28, 2.42]), 0.66


@figure("m1-07-opening-plate", size=(W, H), aspect="equal",
        alt="Left: the lower leg and foot of a person standing on the ball of the foot. A pale tendon runs from the calf muscle to the raised heel. Right: a dome of jelly on "
            "a plate, with a spoon that has cut a piece out. From the tendon a line leads to a circle with many thin ropes side by side. From the jelly a line leads to a "
            "circle with a loose net of thin threads that cross in a few places.")
def opening_plate(c):
    inch(c, W, H)
    # the leg
    leg = curve([(0.66, 3.58), (0.63, 3.0), (0.68, 2.3), (0.75, 1.65), (0.72, 1.32), (0.60, 1.02), (0.44, 0.72), (0.30, 0.50), (0.15, 0.40), (0.05, 0.31), (0.06, 0.23),
                 (0.18, 0.20), (0.40, 0.20), (0.56, 0.23), (0.65, 0.35), (0.75, 0.56), (0.87, 0.72), (1.01, 0.79), (1.13, 0.88), (1.17, 1.02), (1.10, 1.22), (1.04, 1.48),
                 (1.09, 1.80), (1.27, 2.15), (1.43, 2.6), (1.47, 3.0), (1.41, 3.58)], 300)
    c.path(leg, closed=True, fill=tint("rna", 0.84), color=None)
    muscle = sh.spline([(1.20, 3.36), (1.02, 3.05), (0.98, 2.6), (1.06, 2.2), (1.13, 2.02), (1.26, 2.25), (1.38, 2.6), (1.42, 3.0), (1.36, 3.36)], 12, closed=True)
    c.path(muscle, closed=True, fill=tint("energy", 0.62), color=tint("energy", 0.30), width=0.8)
    left = curve([(1.08, 2.16), (1.02, 1.80), (0.975, 1.48), (1.02, 1.20), (1.06, 0.98)], 60)
    right = curve([(1.22, 2.20), (1.09, 1.86), (1.035, 1.50), (1.09, 1.24), (1.16, 1.00)], 60)
    c.path(np.vstack([left, right[::-1]]), closed=True, fill=tint("accent", 0.80), color="accent", width=1.1)
    c.path(leg, color="ink", width=1.3)
    c.path([(0.12, 0.36), (0.17, 0.31), (0.25, 0.32)], color="ink", width=0.7)
    c.path([(0.00, 0.17), (1.75, 0.17)], color="ink", width=1.0)
    say(c, 1.22, 1.02, "tendon", pos="right")
    lead(c, (1.06, 1.62), ROPES + R * np.array([math.cos(math.radians(212)), math.sin(math.radians(212))]))
    # ropes side by side, as steep as the tendon
    lines, colors = [], []
    turn = math.radians(8)
    e1, e2 = np.array([math.cos(turn), math.sin(turn)]), np.array([-math.sin(turn), math.cos(turn)])     # e2 runs along the ropes
    for k in range(-3, 4):
        q = 0.170 * k
        half = math.sqrt(R * R - (abs(q) + 0.05) ** 2) - 0.03
        for p, t in zip(winding(-half, half, 0, 0.045, 0.40, 1, 3, 90 + 55 * k), SHADES, strict=True):
            flat = ROPES + np.outer(p[:, 0], e2) + np.outer(q - p[:, 1], e1)      # a quarter turn of the page: no mirror
            lines.append(np.column_stack([flat, p[:, 2]]))
            colors.append(tint("protein", t))
    tubes(c, lines, colors, 2.4, 0.5, cut=4)
    c.circle(ROPES, R, color="ink", width=1.3)
    say(c, ROPES[0], ROPES[1] + R + 0.18, "ropes side by side")
    # the jelly
    x, y = 3.62, 0.62
    dome = curve([(-0.62, 0.0), (-0.57, 0.36), (-0.32, 0.56), (0.05, 0.58), (0.20, 0.53), (0.18, 0.40), (0.26, 0.25), (0.42, 0.19), (0.58, 0.20), (0.62, 0.0)], 120) + (x, y)
    c.path([(x - 0.95, y + 0.03), (x - 0.62, y - 0.13), (x + 0.62, y - 0.13), (x + 0.95, y + 0.03)], closed=True, fill="white", color="ink", width=1.3)
    c.path(dome, closed=True, fill=tint("accent", 0.66), color="accent", width=1.3)
    c.path(curve([(x - 0.46, y + 0.28), (x - 0.38, y + 0.40), (x - 0.24, y + 0.47)], 20), color="white", width=2.2)
    sx, sy = x + 0.68, y + 0.62
    piece = sh.spline([(-0.20, 0.02), (-0.17, 0.17), (-0.02, 0.24), (0.15, 0.18), (0.20, 0.02), (0.0, -0.04)], 10, closed=True)
    c.path(piece + (sx, sy), closed=True, fill=tint("accent", 0.66), color="accent", width=1.1)
    bowl = curve([(-0.26, 0.02), (-0.18, -0.08), (0.0, -0.12), (0.18, -0.08), (0.27, 0.03)], 40)
    c.path(np.vstack([bowl, [(-0.26, 0.02)]]) + (sx, sy), closed=True, fill=tint("muted", 0.70), color="ink", width=1.1)
    c.path(curve([(sx + 0.25, sy + 0.01), (sx + 0.45, sy + 0.14), (sx + 0.83, sy + 0.24)], 30), color="ink", width=3.6)
    say(c, x, 0.28, "jelly")
    lead(c, (x + 0.02, y + 0.50), NET + R * np.array([math.cos(math.radians(236)), math.sin(math.radians(236))]))
    # a loose net
    threads = [[(-0.62, 0.16), (-0.35, 0.33), (-0.10, 0.17), (0.12, 0.19), (0.33, 0.40), (0.42, 0.48)], [(-0.60, -0.20), (-0.35, -0.02), (-0.12, 0.13), (0.12, 0.13), (0.38, 0.06), (0.64, 0.10)],
               [(-0.40, 0.50), (-0.20, 0.42), (0.02, 0.50), (0.20, 0.36), (0.42, 0.28), (0.60, 0.24)], [(-0.45, -0.45), (-0.22, -0.30), (0.02, -0.33), (0.20, -0.18), (0.40, -0.22), (0.61, -0.18)],
               [(-0.16, -0.62), (-0.02, -0.42), (0.03, -0.27), (0.21, -0.12), (0.30, 0.03), (0.28, 0.22), (0.38, 0.34)], [(-0.64, 0.02), (-0.42, -0.10), (-0.30, -0.22), (-0.16, -0.28), (-0.02, -0.12), (-0.14, 0.06)]]
    for k, t in enumerate(threads):
        c.path(curve(t, 90) + NET, color=tint("protein", SHADES[k % 3] * 0.7), width=1.7)
    c.circle(NET, R, color="ink", width=1.3)
    say(c, NET[0], NET[1] + R + 0.18, "a loose net")
