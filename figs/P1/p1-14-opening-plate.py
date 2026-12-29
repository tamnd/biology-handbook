"""P1, Chapter 14, fig:p1-14-opening-plate. A corner of a garden, cut open: a hen with a chilli, a bean with a caterpillar and a wasp, lumps and threads on the root."""

import numpy as np

from _p1_14 import LANCE, LEAF, OVATE, ROOT, STEM, THREAD, blade, caterpillar, hen, line, lumps_on, pod, ray, sh, soil, spore, taper, thread, three, w, wasp
from bhb.figlib import figure

W, H = w(1), 3.55
Y = 1.42      # the soil line


def bush(c, x, y):
    """A chilli bush: a stem that forks, pointed leaves on stalks, and four hanging fruits."""
    joints = {"a": (x, y), "b": (x + 0.03, y + 0.50), "l": (x - 0.30, y + 0.95), "r": (x + 0.34, y + 0.92), "ll": (x - 0.42, y + 1.36), "lr": (x - 0.08, y + 1.42), "rl": (x + 0.20, y + 1.34), "rr": (x + 0.60, y + 1.26)}
    for m, d in ((-1, 0.36), (1, 0.42), (1, 0.18), (-1, 0.16)):
        taper(c, [(x, y + 0.02), (x + m * 0.4 * d, y - 0.55 * d), (x + m * d, y - 1.25 * d)], 0.035)
    taper(c, [(x, y + 0.02), (x - 0.02, y - 0.30), (x + 0.02, y - 0.62)], 0.06)
    for a, b, k in (("a", "b", 0.075), ("b", "l", 0.05), ("b", "r", 0.05), ("l", "ll", 0.035), ("l", "lr", 0.035), ("r", "rl", 0.035), ("r", "rr", 0.035)):
        c.polygon(sh.tube(np.array([joints[a], joints[b]]), k), fill=STEM, color=None)
    for j, d, s in (("b", 205, 0.42), ("b", -12, 0.38), ("l", 172, 0.42), ("ll", 140, 0.42), ("ll", 75, 0.36), ("lr", 100, 0.40), ("lr", 30, 0.30), ("rl", 95, 0.40), ("rr", 62, 0.40), ("rr", 8, 0.40), ("r", -18, 0.40)):
        p = ray(joints[j], d, 0.09)
        line(c, joints[j], p, color=STEM, width=1.1)
        blade(c, OVATE, p, d, s)
    for j, dx, d in (("l", -0.05, -98), ("lr", 0.05, -90), ("r", -0.02, -96), ("rr", 0.04, -84)):
        p = np.array(joints[j]) + (dx, -0.11)
        line(c, joints[j], np.array(joints[j]) + (0.8 * dx, -0.04), p + (0, -0.02), color=STEM, width=1.8)
        pod(c, p, d, 0.42)


def bean(c, x, y):
    """A bean plant: leaves of three leaflets on alternate sides, the roots with seven lumps, and threads of a fungus."""
    main = [(x, y), (x + 0.04, y - 0.38), (x - 0.03, y - 0.80), (x + 0.03, y - 1.22)]
    roots = [[(x + 0.02, y - 0.12), (x - 0.34, y - 0.27), (x - 0.78, y - 0.62)], [(x + 0.03, y - 0.20), (x + 0.36, y - 0.34), (x + 0.76, y - 0.70)], [(x + 0.03, y - 0.42), (x - 0.26, y - 0.66), (x - 0.55, y - 1.08)],
             [(x, y - 0.56), (x + 0.28, y - 0.76), (x + 0.52, y - 1.14)]]
    for k, (a, b, d) in enumerate((((-0.70, -0.55), (-1.05, -0.60), (-1.32, -0.92)), ((-0.50, -0.95), (-0.85, -1.05), (-1.08, -1.24)), ((-0.45, -0.34), (-0.80, -0.34), (-1.22, -0.44)), ((0.66, -0.60), (0.86, -0.92), (0.80, -1.28)),
                                   ((0.55, -0.48), (0.92, -0.42), (1.22, -0.62)), ((0.45, -1.02), (0.30, -1.20), (0.36, -1.33)), ((-0.40, -0.86), (-0.30, -1.10), (-0.36, -1.32)))):
        thread(c, [(x + p, y + q) for p, q in (a, b, d)], key=f"o{k}", sides=3, width=1.0)
    for r in roots:
        taper(c, r, 0.045, tip=0.4)
    taper(c, main, 0.075, tip=0.3)
    for r, spots in zip(roots, (((0.35, 1, 0.062), (0.66, -1, 0.05)), ((0.30, 1, 0.06), (0.66, -1, 0.052)), ((0.45, -1, 0.055),), ((0.55, 1, 0.052),))):
        lumps_on(c, r, spots, 0.035)
    lumps_on(c, main, ((0.72, 1, 0.055),), 0.05)
    spore(c, x - 1.33, y - 0.95, 0.03)
    spore(c, x + 1.23, y - 0.63, 0.03)
    up = sh.spline([(x, y - 0.02), (x + 0.03, y + 0.5), (x - 0.03, y + 1.0), (x + 0.02, y + 1.55)], 20)
    at = lambda t: up[int(t * (len(up) - 1))]
    for t, d, s, st in ((0.30, 150, 0.36, 0.36), (0.48, 32, 0.40, 0.34), (0.66, 146, 0.36, 0.30)):
        three(c, at(t), d, s, st)
    c.polygon(sh.tube(up, 0.065 * np.linspace(1, 0.5, len(up))), fill=STEM, color=None)
    q = three(c, at(0.97), 24, 0.62, 0.14, bites=((0.36, 0.31, 0.10), (0.54, 0.23, 0.10)))
    return q


@figure("p1-14-opening-plate", size=(W, H), aspect="equal",
        alt="A corner of a vegetable garden, cut open like a cake. Above the soil a brown hen holds a red chilli in its beak and stands beside a chilli bush with four red fruits. "
            "To the right a bean plant with leaves of three leaflets has a leaf with bite marks. A green caterpillar sits on that leaf and a small wasp flies above it. Below the "
            "soil the roots of the bean carry round lumps, and thin threads run from the roots into the soil.")
def plate(c):
    c.view(0, W, 0, H)
    soil(c, 0.02, W - 0.02, 0.02, Y, dots=110)
    bush(c, 1.95, Y)
    hen(c, 0.12, Y + 0.02, 1.02)
    q = bean(c, 3.85, Y)
    m = q([(0.99, 0.03), (0.88, 0.10), (0.75, 0.14), (0.66, 0.21)])
    caterpillar(c, m, 0.075, n=8)
    wasp(c, (5.02, 3.32), 0.26, deg=-20, mirror=True)
