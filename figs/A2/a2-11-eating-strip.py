"""A2, Chapter 11, fig:a2-11-eating-strip (Section 4). One neutrophil and one bacterium in five steps. 12 micrometres are one inch."""

import math

import numpy as np

from _a2_11 import BLOOD, CELL, NUCLEUS, broken, line, lobes, oval, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 5
W, H = w(1), 3.60
M, T = 1.63, 1.38
UM = 1 / 12
BAC = 2 * UM
BAGS = tint("signal", 0.35)


def skin(c, shapes, holes=()):
    """One outline round the shapes: the membrane of the cell."""
    c.spline(list(sh.union(shapes, 0.012, 2.0, n=90)), closed=True, fill=CELL, color="ink", width=1.2)


def bags(c, places):
    for x, y in places:
        c.circle((x, y), 0.030, fill=BAGS, color="signal", width=0.6, n=16)


@figure("a2-11-eating-strip", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Five panels. Panel a: a small blood vessel with a round white cell squeezing out between two wall cells. Panel b: the white cell, long and with a broad front, crawls to a rod-shaped bacterium that "
            "gives off dots. Panel c: two arms of the cell reach round the bacterium. Panel d: the bacterium lies in a bag inside the cell, and small bags empty into it; the rod is broken. Panel e: a large cell "
            "takes in the shrunken white cell. A bar of 10 micrometres stands under panel b.")
def strip(a, b, d, e, f):
    for c, words in ((a, "leave the blood"), (b, "follow"), (d, "wrap"), (e, "kill"), (f, "clean up")):
        c.view(0, M, 0, T)
        c.caption = words
    # a: out of the vessel
    a.polygon([(0, 0.02), (M, 0.02), (M, 0.52), (0, 0.52)], fill=tint("energy", 0.72), color=None)
    a.polygon(sh.place(sh.capsule(0.60, 0.18), (0.34, 0.20), 8), fill=BLOOD, color="energy", width=0.8)
    for q in ([(-0.02, 0.56), (0.30, 0.57), (0.62, 0.55)], [(1.02, 0.55), (1.34, 0.57), (M + 0.02, 0.56)]):
        a.polygon(np.clip(sh.tube(sh.spline(q, 8), 0.10), [0, 0], [M, T]), fill=tint("membrane", 0.62), color="ink", width=0.8)
        a.polygon(oval(q[1][0], 0.57, 0.13, 0.045), fill=NUCLEUS, color="dna", width=0.7)
    skin(a, [oval(0.82, 0.82, 0.36, 0.25), sh.capsule(0.50, 0.17) @ np.array([[0, 1], [-1, 0]]) + [0.82, 0.55], oval(0.82, 0.31, 0.27, 0.17)])
    lobes(a, 0.82, 0.84, 0.36)
    a.arrow((0.82, 1.12), (0.82, 1.34), width=1.6)
    say(a, 0.02, 1.02, "outside", pos="right")
    say(a, 1.61, 0.18, "blood", pos="left")
    # b: on the trail
    skin(b, [oval(0.34, 0.74, 0.28, 0.17), oval(0.66, 0.76, 0.32, 0.27), oval(0.86, 0.78, 0.17, 0.36), sh.tube(sh.spline([(0.20, 0.72), (0.06, 0.66)], 6), 0.12)])
    lobes(b, 0.50, 0.74, 0.34, 6)
    rs = sh.rng("trail")
    for k in range(46):
        r, g = 0.13 + 0.42 * rs.rand() ** 1.6, 2 * math.pi * rs.rand()
        x, y = 1.42 + r * math.cos(g), 0.80 + r * math.sin(g)
        if 1.05 < x < M - 0.02:
            b.circle((x, y), 0.013, fill="signal", color=None, n=8)
    rod(b, 1.42, 0.80, BAC, 60)
    b.arrow((0.72, 1.24), (1.10, 1.24), width=1.6)
    b.segment((0.40, 0.22), (0.40 + 10 * UM, 0.22), color="ink", width=1.8)
    say(b, 0.40 + 5 * UM, 0.09, r"10 $\mu$m")
    # c: two arms
    skin(d, [oval(0.62, 0.70, 0.48, 0.46), sh.tube(sh.spline([(0.92, 0.98), (1.20, 1.02), (1.42, 0.92)], 8), 0.17), sh.tube(sh.spline([(0.92, 0.42), (1.20, 0.38), (1.42, 0.50)], 8), 0.17)])
    lobes(d, 0.48, 0.70, 0.40)
    rod(d, 1.27, 0.70, BAC, 70)
    bags(d, [(0.72, 0.98), (0.80, 0.52), (0.62, 0.36), (0.88, 0.74), (0.46, 1.00)])
    # d: the bag inside
    skin(e, [oval(0.82, 0.70, 0.54, 0.52)])
    lobes(e, 0.60, 0.62, 0.38, 80)
    e.spline(list(oval(1.06, 0.74, 0.19, 0.18)), closed=True, fill="white", color="ink", width=1.2)
    broken(e, 1.06, 0.74, BAC * 1.15, 65)
    bags(e, [(0.92, 1.08), (1.16, 0.44), (0.96, 0.34), (0.78, 0.96), (0.76, 0.30)])
    for x, y in ((0.866, 0.80), (1.10, 0.925), (1.03, 0.555), (1.24, 0.66)):
        e.circle((x, y), 0.030, fill=BAGS, color="signal", width=0.6, n=16)
    # e: the large cell
    skin(f, [oval(0.58, 0.70, 0.54, 0.56), sh.tube(sh.spline([(0.88, 1.08), (1.22, 1.13), (1.48, 1.00)], 8), 0.17), sh.tube(sh.spline([(0.88, 0.32), (1.22, 0.27), (1.48, 0.42)], 8), 0.17)])
    f.polygon(sh.place(sh.spline([(-0.20, 0.10), (0, 0.17), (0.20, 0.10), (0.18, -0.10), (0, -0.02), (-0.18, -0.10)], 8, closed=True), (0.42, 0.72), 70), fill=NUCLEUS, color="dna", width=0.8)
    f.polygon(sh.place(sh.blob(0.19, 0.18, rough=0.16, rs=sh.rng("shrunk"), n=40), (1.30, 0.70)), fill=tint("ink", 0.72), color="ink", width=0.9)
    for p in ((1.25, 0.76), (1.36, 0.73), (1.29, 0.62)):
        f.circle(p, 0.045, fill=tint("dna", 0.15), color=None, n=16)
