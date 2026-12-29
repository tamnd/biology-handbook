"""M1, Chapter 6, fig:m1-06-opening-plate (index.md). A raw egg and a boiled egg, and what a lens that does not exist would show in each."""

import math

import numpy as np

from _m1_06 import beads, head, hexagon, inch, lead, net, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
YOLK, YOLKB = tint("rna", 0.25), tint("rna", 0.45)


def oval(x, y, a, b, n=80):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.column_stack([x + a * np.cos(t), y + b * np.sin(t)])


@figure("m1-06-opening-plate", size=(W, H), aspect="equal",
        alt="Left: a raw egg in a glass bowl, with a round yolk in clear liquid. A round field above it shows six separate small balls of beads, each with its filled beads inside. Right: "
            "a boiled egg cut in half, with a firm white ring round the yolk. The round field above it shows three long chains of beads that cling to each other in one net.")
def plate(c):
    inch(c)
    c.view(0, W, 0, H)
    # the bowl, seen from the side and a little from above
    x, y = 1.30, 0.62
    bowl = sh.spline(np.array([(-0.98, 0.24), (-0.86, -0.12), (-0.56, -0.42), (0.0, -0.52), (0.56, -0.42), (0.86, -0.12), (0.98, 0.24)]), 12) + [x, y]
    c.polygon(list(bowl) + list(oval(x, y + 0.24, 0.98, 0.22)[:41]), fill="white", color=None)
    egg = oval(x, y + 0.06, 0.84, 0.17)
    wet = sh.spline(np.array([(-0.84, 0.06), (-0.78, -0.12), (-0.50, -0.36), (0.0, -0.45), (0.50, -0.36), (0.78, -0.12), (0.84, 0.06)]), 12) + [x, y]
    c.polygon(list(wet) + list(egg[:41]), fill=tint("water", 0.86), color=None)
    c.polygon(egg, fill=tint("water", 0.90), color="water", width=0.8)
    c.polygon(oval(x - 0.06, y + 0.03, 0.37, 0.19), fill=YOLK, color="rna", width=1.0)
    c.path(list(oval(x - 0.14, y + 0.11, 0.13, 0.04)[8:30]), color="white", width=1.4)
    c.path(list(bowl), color="ink", width=1.4)
    c.polygon(oval(x, y + 0.24, 0.98, 0.22), fill=None, color="ink", width=1.2)
    # the boiled egg
    u = 3.96
    t = np.linspace(0, 2 * math.pi, 100, endpoint=False)
    shell = np.column_stack([u + 0.84 * np.cos(t) * (1 + 0.0 * t), y - 0.02 + (0.56 - 0.07 * np.cos(t)) * np.sin(t)])
    c.polygon(shell + [0.05, -0.05], fill=tint("ink", 0.72), color=None)
    c.polygon(shell, fill="white", color="ink", width=1.4)
    c.polygon(shell * [0.93, 0.90] + [u * 0.07, (y - 0.02) * 0.10], fill=tint("membrane", 0.96), color=None)
    c.circle((u - 0.10, y - 0.02), 0.33, fill=YOLKB, color="rna", width=1.0)
    # the two fields
    r, z = 0.92, 2.44
    for a, foot in ((x, (x + 0.60, y + 0.08)), (u, (u + 0.55, y + 0.06))):
        c.circle(foot, 0.045, color="ink", fill="white", width=0.9)
        lead(c, (foot[0] - 0.045, foot[1] + 0.02), (a + r * math.cos(4.15), z + r * math.sin(4.15)))
        lead(c, (foot[0] + 0.045, foot[1] + 0.02), (a + r * math.cos(5.65), z + r * math.sin(5.65)))
        c.circle((a, z), r, fill="white", color="ink", width=1.6)
    for dx, dy in ((-0.44, 0.40), (0.30, 0.50), (-0.52, -0.26), (0.10, -0.06), (0.52, -0.38), (-0.02, -0.62)):
        beads(c, hexagon((x + dx, z + dy), 0.090), 0.032, width=1.1)
    net(c, (u, z - 0.02), 0.115, 0.039, bar=3.4)
    say(c, 0.16, 0.16, "raw", pos="right")
    say(c, 2.94, 0.16, "boiled", pos="left")
