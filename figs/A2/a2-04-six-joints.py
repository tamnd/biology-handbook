"""A2, Chapter 4, fig:a2-04-six-joints (section 6). Six shapes of joints as solid models with the movements that they allow."""

import math

import numpy as np

from _a2_04 import View, brick, net, rod, w
from bhb.figlib import figure

W, H = w(1), 3.55
UP, LOW = "muted", "accent"
PI = math.pi


def arc(r, a0, a1, plane, at=(0, 0, 0), n=30):
    """A bow of the radius r in a plane "xz", "yz" or "xy", angles from the first axis."""
    t = np.radians(np.linspace(a0, a1, n))
    a, b, o = r * np.cos(t), r * np.sin(t), 0 * t
    q = {"xz": (a, o, b), "yz": (o, a, b), "xy": (a, b, o)}[plane]
    return np.stack(q, axis=1) + at


def bowl(v, a, b, d, thick=1.2, z=-0.15, n=26):
    """A cup around an egg with the half axes a, b, d, below the height z."""
    t, s0 = np.linspace(0, 2 * PI, n + 1), math.asin(z / d)
    s = np.linspace(-PI / 2, s0, 8)
    for k in (1.06, thick):
        v.add(net(lambda p, q: (k * a * math.cos(q) * math.cos(p), k * b * math.cos(q) * math.sin(p), k * d * math.sin(q)), t, s), LOW, out=((0, 0, 0), 1 if k == thick else -1))
    v.add(net(lambda p, k: (k * a * math.cos(s0) * math.cos(p), k * b * math.cos(s0) * math.sin(p), k * d * math.sin(s0)), t, np.linspace(1.06, thick, 3)), LOW)


def egg(v, a, b, d, n=26):
    v.add(net(lambda p, q: (a * math.cos(q) * math.cos(p), b * math.cos(q) * math.sin(p), d * math.sin(q)), np.linspace(0, 2 * PI, n + 1), np.linspace(-PI / 2, PI / 2, 16)), UP, out=((0, 0, 0), 1))


def many(v, nets, colour):
    """The nets of one body without dents."""
    o = np.concatenate([np.reshape(g, (-1, 3)) for g in nets])
    for g in nets:
        v.add(g, colour, out=((o.min(0) + o.max(0)) / 2, 1))


@figure("a2-04-six-joints", size=(W, H), aspect="equal", panels=6, cols=3,
        alt="Six panels, each with a simple solid model of a joint and arrows for its movements. Hinge: a trough that turns round a roller, one curved arrow. "
            "Pivot: a peg that turns in a ring, one arrow round the peg. Ellipsoid: an egg-shaped head in a shallow bowl, two crossed arrows. Saddle: two saddles "
            "that sit on each other at right angles, two crossed arrows. Plane: two flat blocks, a short straight arrow. Ball and socket: a ball in a cup, two "
            "crossed arrows and one round the shaft.")
def six(*cs):
    for c, words in zip(cs, ("hinge", "pivot", "ellipsoid", "saddle", "plane", "ball and socket"), strict=True):
        c.view(-2.2, 2.2, -1.42, 1.90)
        c.caption = words

    # hinge: a roller at the end of a shaft in a trough
    c = cs[0]
    v = View()
    t = np.linspace(PI, 2 * PI, 15)
    Y = np.linspace(-0.85, 0.85, 8)
    for r in (0.76, 1.12):
        v.add(net(lambda a, y: (r * math.cos(a), y, r * math.sin(a)), t, Y), LOW)
    for y in (-0.85, 0.85):
        v.add(net(lambda a, r: (r * math.cos(a), y, r * math.sin(a)), t, np.linspace(0.76, 1.12, 4)), LOW)
    for x in (-1, 1):
        v.add(net(lambda r, y: (x * r, y, 0.0), np.linspace(0.76, 1.12, 4), Y), LOW)
    many(v, rod(0.70, -0.78, 0.78, axis="y"), UP)
    many(v, rod(0.34, 0.45, 1.6), UP)
    v.show(c)
    v.arrow(c, arc(1.62, 28, 78, "xz"), both=True)

    # pivot: a peg in a ring
    c = cs[1]
    v = View(high=28)
    many(v, rod(0.42, -1.25, 1.45, k=16), UP)
    t = np.linspace(0, 2 * PI, 31)
    for r in (0.50, 1.05):
        v.add(net(lambda a, z: (r * math.cos(a), r * math.sin(a), z), t, np.linspace(-0.30, 0.22, 4)), LOW)
    for z in (-0.30, 0.22):
        v.add(net(lambda a, r: (r * math.cos(a), r * math.sin(a), z), t, np.linspace(0.50, 1.05, 5)), LOW)
    v.show(c)
    v.arrow(c, arc(0.74, -175, 45, "xy", (0, 0, 1.12)), both=True)

    # ellipsoid: an egg in a shallow bowl
    c = cs[2]
    v = View(turn=-50)
    bowl(v, 1.18, 0.76, 0.66, z=-0.18)
    egg(v, 1.18, 0.76, 0.66)
    many(v, rod(0.30, 0.5, 1.45), UP)
    v.show(c)
    v.arrow(c, arc(1.78, 52, 128, "xz"))
    v.arrow(c, arc(1.78, 52, 128, "yz"))

    # saddle: two saddles, one across the other
    c = cs[3]
    v = View(turn=-55, high=22)
    X = np.linspace(-1, 1, 13)
    f = lambda x, y: 0.42 * x * x - 0.42 * y * y                    # noqa: E731
    v.add(net(lambda x, y: (x, y, f(x, y) - 0.42), X, X), LOW)
    for k in (-1, 1):
        v.add(net(lambda x, z: (x, k, -1.0 + (f(x, k) - 0.42 + 1.0) * z), X, np.linspace(0, 1, 7)), LOW)
        v.add(net(lambda y, z: (k, y, -1.0 + (f(k, y) - 0.42 + 1.0) * z), X, np.linspace(0, 1, 7)), LOW)
    v.show(c)
    v = View(turn=-55, high=22)
    q = 0.86
    X = np.linspace(-q, q, 13)
    v.add(net(lambda x, y: (x, y, f(x, y) + 0.24), X, X), UP)
    for k in (-q, q):
        v.add(net(lambda x, z: (x, k, 1.1 + (f(x, k) + 0.24 - 1.1) * z), X, np.linspace(0, 1, 7)), UP)
        v.add(net(lambda y, z: (k, y, 1.1 + (f(k, y) + 0.24 - 1.1) * z), X, np.linspace(0, 1, 7)), UP)
    v.add(net(lambda x, y: (x, y, 1.1), X, X), UP)
    v.show(c)
    v.arrow(c, [(-0.85, 0, 1.5), (0.85, 0, 1.5)])
    v.arrow(c, [(0, -0.85, 1.5), (0, 0.85, 1.5)])

    # plane: two flat blocks
    c = cs[4]
    v = View(turn=-60, high=26)
    many(v, brick(-1.15, 1.15, -0.8, 0.8, -0.85, -0.12), LOW)
    v.show(c)
    many(v, brick(-0.80, 1.40, -0.7, 0.7, -0.06, 0.62), UP)
    v.show(c)
    v.arrow(c, [(-0.25, 0, 1.0), (0.95, 0, 1.0)])

    # ball and socket
    c = cs[5]
    v = View(turn=-50)
    bowl(v, 0.88, 0.88, 0.88, z=-0.10)
    egg(v, 0.88, 0.88, 0.88)
    many(v, rod(0.28, 0.7, 1.58), UP)
    v.show(c)
    v.arrow(c, arc(1.88, 54, 126, "xz"))
    v.arrow(c, arc(1.88, 54, 126, "yz"))
    v.arrow(c, arc(0.48, -170, 40, "xy", (0, 0, 1.18)))
