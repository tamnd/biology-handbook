"""A1, Chapter 2, fig:a1-02-symmetry (section 1). How many mirrors fit: none, several, one."""

import math

import numpy as np

from _a1_02 import PALE, oval, say, scaleworm_above, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
CY = 1.16


@figure("a1-02-symmetry", size=(W, H), aspect="equal",
        alt="Three animals seen from above. Panel a, breadcrumb sponge: an uneven crust with openings, and no mirror line. Panel b, moon jellyfish: a "
            "round bell with four horseshoe-shaped organs and a fringe, and four dashed mirror lines through its middle. Panel c, scale worm: a "
            "long body with two rows of scales, and one dashed mirror line from the front to the rear.")
def symmetry(c):
    c.view(0, W, 0, H)
    xs = (0.88, 2.64, 4.41)
    for x, head, foot in zip(xs, ("(a)~sponge", "(b)~jellyfish", "(c)~scale worm"), ("no mirror", "four mirrors", "one mirror"), strict=True):
        say(c, x, H - 0.13, head)
        say(c, x, 0.12, foot)
    x = xs[0]
    rs = sh.rng("a1-02-sponge", 5)
    body = sh.blob(0.70, 0.62, rough=0.26, rs=rs, n=60, modes=(2, 7)) + np.array([x, CY])
    c.spline(body, closed=True, fill=PALE, color="ink", width=0.9)
    for u, v, r in ((-0.34, 0.16, 0.07), (0.05, 0.30, 0.055), (0.34, 0.02, 0.08), (-0.10, -0.10, 0.06), (0.15, -0.33, 0.05), (-0.36, -0.22, 0.045)):
        c.polygon(oval(x + u, CY + v, r * 1.6, r * 1.6), fill=tint("ink", 0.72), color="ink", width=0.5)
        c.polygon(oval(x + u, CY + v, r * 0.8, r * 0.8), fill="ink", color=None)
    x = xs[1]
    n = 96
    for k in range(n):
        a = 2 * math.pi * k / n
        c.path([(x + 0.68 * math.cos(a), CY + 0.68 * math.sin(a)), (x + 0.76 * math.cos(a), CY + 0.76 * math.sin(a))], color="ink", width=0.4)
    t = np.linspace(0, 2 * math.pi, 160, endpoint=False)
    r = 0.70 - 0.035 * np.abs(np.cos(4 * t)) ** 10
    c.polygon(np.stack([x + r * np.cos(t), CY + r * np.sin(t)], axis=1), fill=PALE, color="ink", width=0.9)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        b = np.linspace(-2.25, 2.25, 20)
        m = np.array([x + 0.25 * math.cos(a), CY + 0.25 * math.sin(a)])
        c.spline(np.stack([m[0] + 0.115 * np.cos(b + a), m[1] + 0.115 * np.sin(b + a)], axis=1), color="ink", width=2.6)
    for k in range(4):
        a = k * math.pi / 4
        d = np.array([math.cos(a), math.sin(a)]) * 0.84
        c.path([(x - d[0], CY - d[1]), (x + d[0], CY + d[1])], color="accent", width=1.4, dash="dashed")
    x = xs[2]
    scaleworm_above(c, x - 0.07, CY, 1.36, fill=PALE)
    c.path([(x - 0.82, CY), (x + 0.84, CY)], color="accent", width=1.4, dash="dashed")
    say(c, x + 0.60, CY + 0.42, "front")
    say(c, x - 0.60, CY + 0.42, "rear")
