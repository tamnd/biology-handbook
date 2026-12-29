"""F6, Chapter 10, fig:f6-10-opening-plate (index.md). One bird, two numbers, one point."""

import numpy as np

from _f6_10 import STONE, WING, birds, card, oval, penguin, put, ruler, say, sh, sheet, w
from bhb.figlib import figure, tint

W, H = w(1), 3.30


@figure("f6-10-opening-plate", size=(W, H), aspect="equal",
        alt="On the left a penguin stands in profile, with a ruler along one flipper and a hanging spring scale beside it. "
            "Two cards carry its two numbers, 181 mm and 3,750 g. An arrow leads from the two cards to a sheet of paper on "
            "the right with two axes, flipper length to the right and body mass upwards. One large blue circle stands on "
            "the sheet at 181 mm and 3,750 g, and thin dashed lines join it to both axes. Behind it are 341 small pale "
            "dots, one for each other penguin.")
def opening_plate(c):
    c.view(0, W, 0, H)
    # the ground with a few stones
    x = np.linspace(0.10, 2.06, 40)
    c.path(np.stack([x, 0.30 + 0.012 * np.sin(5 * x)], axis=1), color="ink", width=1.0)
    rs = sh.rng("stones", 4)
    for v in np.linspace(0.12, 1.95, 11):
        r = rs.uniform(0.035, 0.065)
        c.polygon(sh.blob(1.2 * r, 0.8 * r, 0.06, rs, n=24) + (v, 0.30 - 1.6 * r), fill=tint("ink", 0.75), color="ink", width=0.5)
    # the penguin with its flipper held out along a ruler
    px, py, s = 1.20, 0.31, 2.10
    penguin(c, "Adelie", px, py, s, fine=True, wing=False)
    turn = np.radians(-58)
    m = np.array([[np.cos(turn), -np.sin(turn)], [np.sin(turn), np.cos(turn)]])
    joint = np.array([-0.085, 0.665])
    wing = (np.array(WING) - joint) @ m.T * 1.12 + joint
    q = put(px, py, s)
    c.polygon(q(sh.spline(wing, 8, closed=True)), fill="ink", color="white", width=0.8)
    along = m @ np.array([0.0, -1.0])
    side = np.array([-along[1], along[0]])
    tip = wing[4] + 0.0 * along
    p0 = joint + 0.075 * side + along * 0.02
    p1 = p0 + along * (np.dot(tip - p0, along) + 0.02)
    a, b = q([p0, p1])
    ruler(c, tuple(a), tuple(b), 0.17, 20, side=-1)
    # the spring scale
    u = 1.92
    c.segment((u, 3.22), (u, 3.05), color="ink", width=1.2)
    c.path(oval(u, 3.00, 0.055, 0.055), color="ink", width=1.3, closed=True)
    c.rounded_rect(u - 0.105, 1.92, u + 0.105, 2.94, 0.04, fill="white", color="ink", width=1.0)
    c.segment((u, 2.86), (u, 2.02), color=STONE, width=2.4)
    for i in range(11):
        c.segment((u + 0.105, 2.86 - 0.084 * i), (u + (0.03 if i % 5 == 0 else 0.06), 2.86 - 0.084 * i), color="ink", width=0.7)
    v = 2.86 - 0.84 * 0.75
    c.segment((u - 0.10, v), (u + 0.10, v), color="ink", width=2.2)
    c.segment((u, 1.92), (u, 1.80), color="ink", width=1.4)
    t = np.linspace(np.pi / 2, -np.pi * 0.85, 20)
    c.path(np.stack([u + 0.055 * np.cos(t), 1.745 + 0.055 * np.sin(t)], axis=1), color="ink", width=1.5)
    # the two cards
    card(c, 2.48, 2.30, 0.72, "181 mm", "flipper")
    card(c, 2.48, 1.58, 0.72, "3,750 g", "mass")
    c.arrow((2.90, 1.86), (3.20, 1.86), width=1.8)
    # the sheet with its axes
    sheet(c, 3.26, 0.16, 2.00, 3.02, fold=0.16)
    x0, x1, y0, y1 = 3.62, 5.12, 0.62, 2.66
    c.arrow((x0, y0), (x1 + 0.08, y0), width=1.0)
    c.arrow((x0, y0), (x0, y1 + 0.12), width=1.0)
    say(c, (x0 + x1) / 2, 0.32, "flipper length")
    say(c, x0 - 0.22, y1 + 0.27, "body mass", pos="right")

    def at(a, b):
        return x0 + (a - 170) / 65 * (x1 - x0), y0 + (b - 2500) / 4000 * (y1 - y0)
    for _, a, b in birds()[1:]:
        c.circle(at(a, b), 0.019, n=12, fill=tint("ink", 0.70), color=None)
    x, y = at(181, 3750)
    c.segment((x, y), (x, y0), color="ink", width=0.9, dash="dashed")
    c.segment((x, y), (x0, y), color="ink", width=0.9, dash="dashed")
    c.circle((x, y), 0.085, n=40, fill="series1", color="white", width=1.0)
    say(c, x, y0 - 0.12, "181")
