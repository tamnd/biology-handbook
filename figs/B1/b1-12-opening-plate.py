"""B1, Chapter 12, fig:b1-12-opening-plate (index.md). A drop of pond water with everything at one scale: 1 inch is 200 micrometres."""

import math

import numpy as np

from _b1_12 import CODE, WATER, bar, barrel, boat, curve, lead, say, slipper, w, web  # noqa: F401
from bhb.figlib import MAIN, figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
UM = 1 / 200
X, Y, R = 2.72, 1.75, 1.70


def amoeba(c, x, y):
    """Amoeba proteus, about 300 micrometres across, with three blunt arms, a disc-shaped nucleus and food vacuoles."""
    s = 300 * UM
    parts = [sh.blob(0.24, 0.17, 0.06, sh.rng("body"))]
    for pts, wide in (([(-0.05, 0.0), (-0.25, 0.14), (-0.33, 0.33), (-0.28, 0.47)], 0.13), ([(0.0, 0.05), (0.16, 0.16), (0.22, 0.30)], 0.14), ([(0.05, -0.05), (0.22, -0.16), (0.31, -0.30)], 0.15),):
        p = curve(pts, 40)
        parts.append(sh.tube(p, np.full(40, wide)))
        parts.append(sh.blob(wide / 2, rough=0) + p[-1])
    out = sh.union(parts, 0.012, 3.0, n=130)
    q = lambda p: sh.place(np.asarray(p), (x, y), 0, s)  # noqa: E731
    c.spline(q(out), closed=True, fill=tint("muted", 0.70), color="ink", width=0.9)
    rs = sh.rng("grains")
    room = sh.Room(sh.offset(out, -0.030), 0.01)
    c.stipple(q(room.scatter(rs, 190, 0.020)), 0.010, color="muted", layer=MAIN)
    c.polygon(q(sh.blob(0.055, 0.045, rough=0) + (0.01, 0.02)), fill=tint("dna", 0.45), color="ink", width=0.6)
    for u, v, r in ((-0.13, -0.03, 0.035), (0.12, -0.07, 0.030), (0.14, 0.10, 0.026)):
        c.polygon(q(sh.blob(r, rough=0) + (u, v)), fill=tint("membrane", 0.5), color="ink", width=0.5)


def glass_row(c, x, y, angle, n=9, side=24):
    """A row of glass boxes from the side, 24 micrometres wide."""
    s = side * UM
    for k in range(n):
        q = lambda p, k=k: sh.place(np.asarray(p, float) + ((k - n / 2) * 1.12, 0), (x, y), angle, s)  # noqa: E731
        c.polygon(q([(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)]), fill="white", color="ink", width=0.7)
        c.polygon(q([(-0.30, -0.34), (0.32, -0.30), (0.28, 0.34), (-0.34, 0.30)]), fill=tint("membrane", 0.35), color=None)
        c.path(q([(0.08, -0.5), (0.08, 0.5)]), color="ink", width=0.4)


@figure("b1-12-opening-plate", size=(W, H), aspect="equal",
        alt="A round field of view with pond water. A slipper-shaped cell with a fringe of hairs swims across the middle. To its left a cell of no fixed shape "
            "spreads three blunt arms. Below lies a barrel-shaped hunter with two belts of hairs. A row of glass boxes, two boat-shaped golden cells and a branched "
            "thread of a mould lie at the edge. Tiny dark dashes between them are bacteria. A bar shows 100 micrometres.")
def plate(c):
    c.view(0, W, 0, H)
    c.circle((X, Y), R, fill=WATER, color=None)
    rs = sh.rng("bacteria")
    dashes = [[(X - 1.40 + u, Y - 0.30 + v), (X - 1.40 + u + 0.010, Y - 0.30 + v + 0.004)] for u, v in ((0.02, 0.0), (0.08, 0.05), (0.09, -0.05), (0.15, 0.01))]
    for _ in range(330):
        a, r = rs.uniform(0, 2 * math.pi), R * 0.97 * math.sqrt(rs.uniform(0, 1))
        t, h = rs.uniform(0, math.pi), rs.uniform(1.2, 2.6) * UM
        p = np.array([X + r * math.cos(a), Y + r * math.sin(a)])
        d = h * np.array([math.cos(t), math.sin(t)])
        dashes.append([p - d, p + d])
    c.shapes(dashes, color="ink", width=0.8, spline=False, closed=False, layer=MAIN)
    # the mould comes in from the lower left
    f = 5 * UM
    web(c, [[(X - 1.42, Y - 0.92), (X - 1.10, Y - 0.78), (X - 0.80, Y - 0.95), (X - 0.52, Y - 1.28)], [(X - 1.05, Y - 0.785), (X - 0.88, Y - 0.62), (X - 0.66, Y - 0.58)],
            [(X - 0.80, Y - 0.95), (X - 0.88, Y - 1.15), (X - 0.80, Y - 1.40)]], f, width=0.45, grain=0.004)
    amoeba(c, X - 0.76, Y + 0.22)
    slipper(c, X + 0.52, Y + 0.32, 250 * UM, angle=-24, vacuoles=[((-0.18, -0.045), 0.026, tint("membrane", 0.4)), ((0.13, 0.035), 0.020, tint("signal", 0.4)), ((-0.36, -0.02), 0.022, tint("membrane", 0.4))])
    barrel(c, X + 0.10, Y - 0.72, 110 * UM, angle=35)
    glass_row(c, X + 0.12, Y + 1.24, 9)
    boat(c, X + 0.98, Y - 0.62, 90 * UM, angle=-35)
    boat(c, X + 0.50, Y - 1.30, 75 * UM, angle=14)
    c.circle((X, Y), R, color="ink", width=2.2)
    # words
    say(c, 0.0, Y + 1.32, "amoeba", pos="right")
    lead(c, (0.56, Y + 1.32), (X - 1.18, Y + 0.80))
    say(c, 0.0, Y - 1.30, "mould", pos="right")
    lead(c, (0.60, Y - 1.27), (X - 1.02, Y - 0.82))
    say(c, W, Y + 1.42, "glass boxes", pos="left")
    lead(c, (W - 0.82, Y + 1.42), (X + 0.70, Y + 1.31))
    say(c, W, Y + 0.0, "slipper", pos="left")
    lead(c, (W - 0.70, Y + 0.01), (X + 1.04, Y + 0.06))
    say(c, W, Y - 1.02, "diatoms", pos="left")
    lead(c, (W - 0.58, Y - 1.02), (X + 1.10, Y - 0.72))
    say(c, W, Y - 1.42, "hunter", pos="left")
    lead(c, (W - 0.74, Y - 1.36), (X + 0.28, Y - 0.84))
    say(c, 0.0, Y - 0.30, "bacteria", pos="right")
    lead(c, (0.60, Y - 0.30), (X - 1.32, Y - 0.30))
    bar(c, 0.32, 0.27, 100 * UM, "100 µm")
