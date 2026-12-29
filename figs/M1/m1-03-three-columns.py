"""M1, Chapter 3, fig:m1-03-three-columns. Three columns of beads that ask three questions."""

import math

import numpy as np
from _m1_03 import CODE, MINUS, PALE, PLUS, blob, inch, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

WIDE, LOW, HIGH = 0.62, 0.0, 2.35


def glass(c, x):
    """A column: open at the top, with a narrow tap below."""
    w = WIDE
    c.path([(x - w, HIGH + 0.2), (x - w, LOW), (x - 0.09, LOW - 0.17), (x - 0.09, LOW - 0.36)], width=1.4)
    c.path([(x + w, HIGH + 0.2), (x + w, LOW), (x + 0.09, LOW - 0.17), (x + 0.09, LOW - 0.36)], width=1.4)
    water = [(x - w, HIGH + 0.1), (x - w, LOW), (x - 0.09, LOW - 0.17), (x - 0.09, LOW - 0.34), (x + 0.09, LOW - 0.34), (x + 0.09, LOW - 0.17), (x + w, LOW), (x + w, HIGH + 0.1)]
    c.polygon(water, fill=tint("water", 0.88), color=None, layer=BACK)


def places(x, dy=0.46):
    """The middles of the beads: two in a row, then one."""
    out = []
    for k in range(5):
        y = 0.22 + k * dy
        out += [(x - 0.33, y), (x + 0.33, y)] if k % 2 == 0 else [(x, y)]
    return out


def sign(c, x, y, s):
    c.label((x, y), s, pos="center")


@figure(
    "m1-03-three-columns",
    size=(5.29, 3.55),
    alt=(
        "Three glass columns side by side. Panel a, charge: the beads carry minus signs. Small proteins with "
        "plus signs sit on the beads, and larger proteins with minus signs flow out below. Panel b, size: the "
        "beads have pores. The largest protein is lowest in the column between the beads, a middle one is "
        "above it, and the smallest are inside the pores near the top. Panel c, grip: short chains stick out "
        "from the beads. The protein with a notch that fits holds on, and other shapes flow out below."
    ))
def three_columns(c):
    inch(c)
    xs = (0.72, 2.6, 4.48)
    for x in xs:
        glass(c, x)
    # (a) charge
    x = xs[0]
    for p in places(x):
        c.circle(p, 0.2, fill=PALE, color="ink", width=0.9)
        sign(c, *p, "-")
    hold = [(-0.067, 2.156), (0.234, 1.797), (0.0, 1.32), (-0.33, 1.42), (0.33, 1.42), (0.379, 0.864)]
    for q in hold:
        c.circle((x + q[0], q[1]), 0.08, fill=PLUS, color="ink", width=0.9)
        sign(c, x + q[0], q[1], "+")
    for k, q in enumerate([(-0.3, -0.42), (0.34, -0.46), (0.0, -0.6)]):
        blob(c, x + q[0], q[1], 0.14, MINUS, seed=k)
        sign(c, x + q[0], q[1], "-")
    # (b) size
    x = xs[1]
    for p in places(x):
        c.circle(p, 0.24, fill=PALE, color="ink", width=0.9)
        for a in (25, 97, 169, 241, 313):
            u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            n = np.array([-u[1], u[0]])
            pore = [(0.246, 0.045), (0.12, 0.04), (0.085, 0.02), (0.085, -0.02), (0.12, -0.04), (0.246, -0.045)]
            c.polygon([np.array(p) + a * u + b * n for a, b in pore], fill=tint("water", 0.88), color=None)
            c.path([np.array(p) + a * u + b * n for a, b in ((0.236, 0.045), *pore[1:5], (0.236, -0.045))], color="ink", width=0.6)
    for i, a in ((6, 25), (7, 169), (7, 313), (6, 241), (5, 97)):
        p = places(x)[i]
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.circle(np.array(p) + 0.17 * u, 0.034, fill=PLUS, color="ink", width=0.7)
    blob(c, x - 0.43, 1.6, 0.095, MINUS, seed=4, bump=0.06)
    blob(c, x + 0.43, 1.6, 0.095, MINUS, seed=5, bump=0.06)
    blob(c, x - 0.43, 0.68, 0.15, MINUS, seed=6, bump=0.06)
    blob(c, x + 0.43, 0.68, 0.15, MINUS, seed=8, bump=0.06)
    # (c) grip
    x = xs[2]

    def hand(p, a, held):
        t = math.radians(a)
        u, n = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
        p = np.array(p)
        tip = p + 0.235 * u
        c.segment(p + 0.16 * u, tip, width=1.2)
        if held:
            # a round protein with a round bite that takes the tip
            r, bite, far = 0.125, 0.055, 0.115
            m = p + (0.235 + far) * u
            wide = math.acos((far**2 + r**2 - bite**2) / (2 * far * r))
            deep = math.acos((far**2 + bite**2 - r**2) / (2 * far * bite))
            outer = [m + r * (-math.cos(s) * u + math.sin(s) * n) for s in np.linspace(wide, 2 * math.pi - wide, 30)]
            inner = [tip + bite * (math.cos(s) * u - math.sin(s) * n) for s in np.linspace(deep, -deep, 12)]
            c.polygon([*outer, *inner], fill=PLUS, color="ink", width=0.9)
        c.circle(tip, 0.04, fill="ink", color="ink", width=0.4)

    arms = {0: "90", 1: "90", 2: "170 15", 3: "20h 100", 4: "85 -90", 5: "180h -30", 6: "10h", 7: "100 -75h"}
    for i, p in enumerate(places(x)):
        c.circle(p, 0.16, fill=PALE, color="ink", width=0.9)
        for a in arms[i].split():
            hand(p, float(a.strip("h")), a.endswith("h"))
    blob(c, x - 0.32, -0.42, 0.12, MINUS, seed=11, bump=0.05)
    c.rounded_rect(x + 0.22, -0.55, x + 0.44, -0.33, 0.03, fill=MINUS, color="ink", width=0.9)
    c.polygon([(x - 0.13, -0.68), (x + 0.13, -0.68), (x, -0.46)], fill=MINUS, color="ink", width=0.9)
    for x, words in zip(xs, ("(a)~charge", "(b)~size", "(c)~grip"), strict=True):
        say(c, x, -0.86, words)
