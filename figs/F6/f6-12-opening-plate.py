"""F6, Chapter 12, fig:f6-12-opening-plate (index.md). An ocellated lizard, and the rule for one scale of its skin."""

import math

import numpy as np

from _f6_12 import BLACK, LEAF, around, head, hexagon, lattice, say, skin, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
STEP = 0.082
SPINE = [(0.50, 2.38), (0.76, 2.46), (1.10, 2.57), (1.60, 2.66), (2.20, 2.62), (2.75, 2.50), (3.35, 2.46), (3.95, 2.62), (4.50, 2.90), (5.08, 2.98)]
WIDE = [0.26, 0.32, 0.38, 0.51, 0.55, 0.38, 0.22, 0.145, 0.08, 0.02]


def body():
    line = sh.spline(SPINE, 16)
    at = np.linspace(0, 1, len(SPINE))
    return line, np.interp(np.linspace(0, 1, len(line)), at, WIDE)


def leg(c, *pts, side=1):
    """A leg with five toes at its last point."""
    line = sh.spline(list(pts), 10)
    d = line[-1] - line[-4]
    a = math.degrees(math.atan2(d[1], d[0]))
    for t in (-62, -32, -4, 24, 52):
        e = line[-1] + 0.19 * np.array([math.cos(math.radians(a + t)), math.sin(math.radians(a + t))])
        c.path(sh.spline([line[-1], (line[-1] + e) / 2 + (0, 0.008), e], 6), color=tint("ink", 0.25), width=1.5)
    c.polygon(sh.tube(line, np.linspace(0.20, 0.10, len(line))), fill=tint("plastid", 0.52), color="ink", width=0.9)


def lizard(c):
    leg(c, (1.30, 2.45), (1.22, 2.18), (0.98, 2.02))
    leg(c, (1.34, 2.72), (1.44, 3.04), (1.24, 3.22))
    leg(c, (2.62, 2.42), (2.66, 2.12), (2.92, 1.98))
    leg(c, (2.62, 2.62), (2.86, 2.88), (3.12, 2.94))
    line, wide = body()
    out = sh.tube(line, wide)
    c.polygon(out, fill=BLACK, color="ink", width=1.4)
    box = sh.box(out)
    colours = skin(20, 64, 60, seed=4)
    spots = lattice(20, 64, STEP)
    inner = sh.tube(line, np.maximum(wide - 0.055, 0.0))
    pts = np.array([(box[0] + x, box[2] + y) for x, y in spots.values()])
    ok = sh.inside(inner, pts)
    for (key, green), p, yes in zip(colours.items(), pts, ok):
        if yes and p[0] > 0.72:
            c.polygon(hexagon(*p, 0.049), fill=LEAF if green else BLACK, color=tint("ink", 0.35), width=0.25)
    # the head, with its large plates and an eye on each side
    def q(pts):
        return sh.place(np.asarray(pts, float), (0.50, 2.375), 16, 1.0)
    c.polygon(q(sh.spline([(-0.31, 0.0), (-0.24, 0.085), (0.02, 0.165), (0.24, 0.17), (0.33, 0.0), (0.24, -0.17), (0.02, -0.165), (-0.24, -0.085)], 10, closed=True)), fill=tint("plastid", 0.48), color="ink", width=1.0)
    for line in ([(-0.10, -0.12), (-0.05, 0.0), (-0.10, 0.12)], [(-0.05, 0.0), (0.12, 0.0)], [(0.20, -0.14), (0.12, 0.0), (0.20, 0.14)]):
        c.path(q(line), color=tint("ink", 0.35), width=0.6)
    for y in (0.135, -0.135):
        p = q([(-0.04, y)])[0]
        c.circle(p, 0.034, n=20, fill="white", color="ink", width=0.8)
        c.circle(p, 0.015, n=12, fill="ink", color=None)


def patch(c, x, y, colours, picked):
    """A piece of the skin, with one scale and its six neighbours marked."""
    r = 0.135
    spots = lattice(5, 7, r * math.sqrt(3))
    for key, (a, b) in spots.items():
        c.polygon(hexagon(x + a, y + b, r), fill=LEAF if colours[key] else BLACK, color="white", width=1.0)
    for key in around(*picked):
        a, b = spots[key]
        c.circle((x + a, y + b), 0.035, n=20, fill="white", color=None)
    a, b = spots[picked]
    c.polygon(hexagon(x + a, y + b, r), color="accent", width=2.4)


@figure("f6-12-opening-plate", size=(W, H), aspect="equal",
        alt="A green and black lizard from above. Its skin is a lattice of small scales in a pattern like a maze."
            " Below are two enlarged pieces of skin. In the first a green scale has a frame, and five of its six "
            "neighbours are green. In the second the framed scale is black.")
def plate(c):
    c.view(0, W, 0, H)
    lizard(c)
    before = skin(5, 7, 14, seed=6)
    picked = (2, 3)
    before[picked] = True
    for k, key in enumerate(around(*picked)):
        before[key] = k != 1
    after = dict(before)
    after[picked] = False
    patch(c, 0.40, 0.34, before, picked)
    patch(c, 3.24, 0.34, after, picked)
    c.arrow((2.36, 0.74), (2.96, 0.74), width=1.6)
    say(c, 2.66, 0.98, "later")
    head(c, 0.24, 1.62, "five of six neighbours are green", pos="right")
    head(c, 3.08, 1.62, "the scale is black", pos="right")
