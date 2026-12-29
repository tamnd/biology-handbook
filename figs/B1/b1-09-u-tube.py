"""B1, Chapter 9, fig:b1-09-u-tube (section 5). Two experiments with a filter that holds cells back: Davis 1950, Zinder and Lederberg 1952."""

import numpy as np

from _b1_09 import GREY, SEA, dish, lead, phage, rod, say, sh, spots, w
from bhb.figlib import figure

W, H = w(1), 3.3
VX, VY = 1.28, 1.42
R, T = 0.50, 0.19        # the middle line of the bend, and half the width of the tube
Y0, TOP = -0.10, 0.92


def outline(side):
    """The wall of the tube at the distance side from the middle line."""
    t = np.linspace(np.pi, 2 * np.pi, 40)
    r = R + side
    arc = np.stack([r * np.cos(t), Y0 + r * np.sin(t)], axis=1)
    return np.vstack([[(-r, TOP)], arc, [(r, TOP)]])


def u_tube(c, seed, phages):
    fluid = np.vstack([outline(T), outline(-T)[::-1]])
    fluid = fluid.copy()
    fluid[:, 1] = np.minimum(fluid[:, 1], TOP - 0.22)
    c.polygon(fluid, fill=SEA, color=None)
    for s in (T, -T):
        c.path(outline(s), color="ink", width=1.2)
    for m in (1, -1):
        c.segment((m * (R - T), TOP), (m * (R + T), TOP), color="ink", width=0.5)
    c.segment((0, Y0 - R - T), (0, Y0 - R + T), color="ink", width=2.6, dash="dotted")
    rs = sh.rng("tube", seed)
    for m, fill in ((-1, "dna"), (1, "white")):
        placed = []
        for _ in range(4000):
            if len(placed) == 10:
                break
            y = rs.uniform(-0.70, TOP - 0.30)
            if y > Y0:
                p = np.array([m * R + rs.uniform(-0.10, 0.10), y])
            else:
                g = rs.uniform(0.30, 1.45)
                p = np.array([m * (R + rs.uniform(-0.09, 0.09)) * np.cos(g), Y0 - R * np.sin(g)])
            if abs(p[0]) > 0.13 and all(np.hypot(*(p - q)) > 0.142 for q in placed):
                placed.append(p)
        for p in placed:
            rod(c, *p, 0.13, 0.05, rs.uniform(0, 180), fill=fill)
    if phages:
        for x, y in ((-0.21, -0.55), (-0.08, -0.65), (0.07, -0.54), (0.20, -0.64), (0.40, 0.10), (-0.57, 0.28), (0.60, 0.34)):
            c.circle((x, y), 0.024, fill="accent", color="accent", width=0.4)


@figure("b1-09-u-tube", size=(W, H), aspect="equal", panels=2,
        alt="Two U-shaped tubes, each with a filter at the lowest point. Blue rods, strain A, are in the left arm and white rods, strain B, in the right arm. Panel a: only "
            "fluid passes the filter, and the plates under both arms are empty. Panel b: small red dots, phages, are on both sides of the filter and in the arms, and the "
            "plate under the right arm has colonies.")
def tubes(a, b):
    for c, ph in ((a, False), (b, True)):
        c.view(-VX, VX, -VY, VY)
        u_tube(c, 7, ph)
        say(c, -R, TOP + 0.16, "strain A")
        say(c, R, TOP + 0.16, "strain B")
        for m in (-1, 1):
            c.arrow((m * 0.80, -0.52), (m * 0.80, -0.78), color="ink", width=1.1)
            dish(c, m * 0.80, -1.05, 0.44, spots(9, 9, 0.35) if ph and m > 0 else ())
    lead(a, (0.0, -0.40), (0.0, 0.04))
    say(a, 0.0, 0.13, "filter")
    lead(b, (0.07, -0.51), (0.0, 0.04))
    say(b, 0.0, 0.13, "phage")
    a.caption = r"\textit{E. coli}, Davis"
    b.caption = r"\textit{Salmonella}, Zinder"
