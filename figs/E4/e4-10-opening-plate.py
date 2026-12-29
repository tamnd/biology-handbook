"""E4, Chapter 10, fig:e4-10-opening-plate (index.md). Acanthostega in shallow river water among plants, one hand on a sunken log."""

import math

import numpy as np

from _e4_10 import CLEAR, CODE, MUD, PALE, SKIN, acantho_body, curve, lead, oval, paddle, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
TOP = 3.02                      # the surface of the water


def stem(c, x, lean, high, side, width=2.2):
    """The stem of a water plant with short twigs."""
    y = np.linspace(0.34, high, 30)
    u = (y - 0.34) / (high - 0.34)
    pts = np.stack([x + lean * u ** 1.5 + 0.02 * np.sin(6 * u), y], axis=1)
    col = tint("plastid", 0.5)
    c.path(list(pts), color=col, width=width)
    for k in range(5, 28, 4):
        for sgn in (-1, 1):
            p = pts[k]
            c.spline([p, p + (0.09 * sgn, 0.07), p + (0.16 * sgn * side, 0.18)], color=col, width=width * 0.45)


def small_fish(c, x, y, s, flip=1):
    q = lambda pts: np.asarray(pts, float) * s * np.array([flip, 1]) + np.array([x, y])  # noqa: E731
    c.polygon(q([(0.06, 0.0), (-0.12, 0.09), (-0.08, 0.0), (-0.12, -0.09)]), fill=PALE, color="ink", width=0.5)
    c.polygon(q(curve([(0.0, 0.0), (0.2, 0.1), (0.5, 0.14), (0.8, 0.08), (0.92, 0.0), (0.8, -0.07), (0.5, -0.13), (0.2, -0.09)], n=5, closed=True)), fill=tint("ink", 0.72), color="ink", width=0.5)
    c.circle(q([(0.78, 0.03)])[0], 0.03 * s, fill="ink", color=None, n=12)


@figure("e4-10-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of an animal about 60 centimetres long that hangs in shallow river water among the stems of water plants, seen from the side. It has a flat head with the eyes near the"
            " top, a long body, a tail with a wide fin above and below, and two pairs of short limbs. The front limb nearest to us is a paddle with eight digits; it rests on a sunken log. The"
            " belly does not touch the muddy bottom. Small fishes swim behind it.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0), (W, 0), (W, TOP), (0, TOP)], fill=CLEAR, color=None)
    mud = curve([(0, 0.34), (0.8, 0.38), (1.8, 0.32), (2.8, 0.37), (3.9, 0.33), (4.7, 0.39), (W, 0.36)])
    for x, lean, high, side in ((0.35, 0.12, 3.3, 1), (1.78, -0.1, 2.75, 1), (2.45, 0.1, 3.4, 1), (4.95, -0.12, 3.32, 1)):
        stem(c, x, lean, high, side)
    for x, y, s, f in ((0.55, 2.2, 0.34, 1), (1.1, 2.55, 0.3, 1), (2.0, 2.2, 0.32, 1), (3.3, 2.62, 0.28, -1)):
        small_fish(c, x, y, s, f)
    c.polygon(np.vstack([mud, [(W, 0), (0, 0)]]), fill=MUD, color=None)
    c.path(list(mud), color="ink", width=0.8)
    # the log
    log = curve([(2.75, 0.3), (2.85, 0.56), (3.3, 0.63), (4.2, 0.66), (4.9, 0.72), (5.0, 0.55), (4.85, 0.4), (4.0, 0.3), (3.2, 0.24)], n=8, closed=True)
    c.polygon(log, fill=tint("ink", 0.62), color="ink", width=0.9)
    c.polygon(oval(4.9, 0.56, 0.075, 0.155, turn=6), fill=tint("ink", 0.82), color="ink", width=0.7)
    c.polygon(oval(4.9, 0.56, 0.035, 0.08, turn=6), fill=None, color="ink", width=0.4)
    for a, b, y in ((3.0, 3.35, 0.4), (3.7, 4.5, 0.42), (4.25, 4.7, 0.52), (3.05, 3.3, 0.5)):
        c.spline([(a, y), ((a + b) / 2, y + 0.025), (b, y + 0.015)], color="ink", width=0.4)
    # the animal
    s, x0, y0 = 4.1, 0.52, 1.5
    q = acantho_body(c, x0, y0, s, 1.0, back=[(0.435, -0.03), (0.405, -0.08), (0.365, -0.095), (0.17, 0.85, 0.085, 8, 0.15, 0.036, 62, 0)])
    # the limbs near to us
    hind = paddle(*q([(0.478, -0.03), (0.472, -0.085), (0.435, -0.118)]), 0.25, 0.8, 0.12, 8, 0.2, 0.04, 66, 0)[0]
    arm = paddle(*q([(0.715, -0.03), (0.733, -0.09), (0.765, -0.128)]), 0.27, 0.8, 0.14, 8, 0.27, 0.046, 72, 8)[0]
    for limb, x in ((hind, 0.478), (arm, 0.715)):
        c.polygon(limb, fill=SKIN, color="ink", width=0.9)
        c.polygon(oval(*q([(x - 0.002, -0.013)])[0], 0.17, 0.115), fill=SKIN, color=None)
    # the surface, over the plants
    t = np.linspace(0, W, 160)
    c.path([(x, TOP + 0.018 * math.sin(9 * x)) for x in t], color="water", width=1.6)
    say(c, 2.75, 3.28, "surface of the water", pos="right")
    say(c, 2.75, 2.28, "\\textit{Acanthostega}, about 60 cm", pos="right")
    say(c, 0.5, 0.7, "tail fin with rays", pos="right")
    lead(c, (1.0, 0.81), (1.05, 1.27))
    say(c, 4.42, 1.16, ["eight", "digits"], pos="right")
    lead(c, (4.38, 1.06), (4.12, 0.92))


