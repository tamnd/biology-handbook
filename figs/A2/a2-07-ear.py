"""A2, Chapter 7, fig:a2-07-ear (03-sound-that-becomes-a-wave-in-fluid.md). A cut through an ear, drawn as a scheme. The three bones and the inner ear are about twice too large beside the outer ear."""

import numpy as np

from _a2_07 import BONE, FLUID, NERVE, SKIN, arc, lead, say, spiral, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
PANELS = 5           # the numbers 1 to 5 in the drawing are the five steps


def closed(pts, k=8):
    return sh.spline(np.array(pts, float), k, closed=True)


def tube(c, p, v, both=True):
    c.polygon(sh.tube(p, v), fill=FLUID, color=FLUID, width=0.2)
    n = sh.normals(p)
    v = np.broadcast_to(v, (len(p),))
    for m in (1, -1):
        c.path(p + m * (v / 2)[:, None] * n, color="ink", width=0.8)


@figure("a2-07-ear", size=(W, H), aspect="equal",
        alt="A cut through an ear from the outside at the left to the inside at the right. A canal leads from the outer ear to the eardrum, a thin slanted line. "
            "Behind it three small bones form a chain across a space with air. The last one, the stirrup, stands in a small window of the inner ear. The inner ear "
            "has a rolled tube like a snail, the cochlea, and three rings, the canals of balance. A nerve leaves to the right. Sound waves come from the left.")
def ear(c):
    c.view(0, W, 0, H)
    # the bone of the skull
    c.polygon(closed([(1.52, 2.52), (2.2, 2.66), (3.2, 2.72), (4.2, 2.66), (4.55, 2.2), (4.52, 1.5), (4.55, 0.8), (4.1, 0.40), (3.2, 0.34), (2.3, 0.40), (1.55, 0.52), (1.34, 0.95), (1.40, 1.5), (1.36, 2.1)]), fill=BONE, color="ink", width=0.8)
    # the outer ear: the folds of the skin, cut
    c.polygon(closed([(1.44, 1.72), (1.30, 1.90), (1.22, 2.25), (1.02, 2.62), (0.74, 2.74), (0.56, 2.58), (0.60, 2.36), (0.76, 2.42), (0.92, 2.28), (0.98, 2.05), (1.06, 1.80), (1.24, 1.64)]), fill=SKIN, color="ink", width=0.9)
    c.polygon(closed([(1.44, 1.30), (1.28, 1.20), (1.16, 0.95), (1.05, 0.66), (0.86, 0.46), (0.70, 0.56), (0.74, 0.84), (0.86, 1.10), (0.96, 1.26), (1.20, 1.37)]), fill=SKIN, color="ink", width=0.9)
    # the canal and the room behind the eardrum, both with air
    canal = [(1.16, 1.68), (1.45, 1.68), (1.75, 1.72), (2.06, 1.70), (2.22, 1.26), (1.80, 1.30), (1.45, 1.32), (1.16, 1.34)]
    c.polygon(canal, fill="white", color="none", width=0)
    line_top = sh.spline(np.array([(1.13, 1.69), (1.45, 1.68), (1.75, 1.72), (2.06, 1.71)]), 8)
    line_low = sh.spline(np.array([(1.12, 1.34), (1.45, 1.32), (1.80, 1.29), (2.22, 1.25)]), 8)
    c.path(line_top, color="ink", width=0.8)
    c.path(line_low, color="ink", width=0.8)
    room = closed([(2.05, 1.76), (2.10, 2.06), (2.32, 2.20), (2.62, 2.14), (2.82, 1.92), (2.88, 1.62), (2.86, 1.32), (2.70, 1.10), (2.44, 1.02), (2.24, 1.14), (2.16, 1.40)])
    c.polygon(room, fill="white", color="ink", width=0.8)
    c.path([(2.04, 1.74), (2.12, 1.47), (2.23, 1.21)], color="accent", width=2.4)
    # inner ear: hall, canals, cochlea
    for a, b, r, q, t in ((3.02, 2.05, 0.21, 0.17, 0.9), (3.34, 2.13, 0.26, 0.24, 0.0), (3.55, 1.93, 0.22, 0.13, -0.5)):
        e = np.linspace(0, 2 * np.pi, 80)
        u, z = r * np.cos(e), q * np.sin(e)
        tube(c, np.stack([a + u * np.cos(t) - z * np.sin(t), b + u * np.sin(t) + z * np.cos(t)], axis=1), 0.062)
    hall = closed([(2.93, 1.44), (2.94, 1.68), (3.03, 1.90), (3.26, 1.97), (3.46, 1.84), (3.50, 1.56), (3.40, 1.36), (3.14, 1.30)])
    c.polygon(hall, fill=FLUID, color="ink", width=0.8)
    p = spiral(3.76, 1.12, 0.40, turns=2.6, start=100)
    p = np.concatenate([sh.spline(np.array([(3.20, 1.46), (3.44, 1.48), tuple(p[0])]), 6)[:-1], p])
    v = 0.17 * np.linspace(1.0, 0.5, len(p))
    for k in range(len(p) - 12, -1, -11):
        q = p[max(k, 0):k + 13]
        c.polygon(sh.tube(q, v[max(k, 0):k + 13]), fill=FLUID, color=FLUID, width=0.2)
    n = sh.normals(p)
    for m in (1, -1):
        c.path((p + m * (v / 2)[:, None] * n)[5:], color="ink", width=0.8)
    c.path(p[4:], color="accent", width=0.9)
    # nerve
    q = sh.spline(np.array([(3.98, 1.10), (4.30, 1.26), (4.62, 1.36), (5.02, 1.40)]), 8)
    c.polygon(sh.tube(q, np.linspace(0.10, 0.17, len(q))), fill=NERVE, color="ink", width=0.8)
    q = sh.spline(np.array([(3.47, 1.68), (3.90, 1.66), (4.40, 1.52), (5.02, 1.49)]), 8)
    c.polygon(sh.tube(q, np.full(len(q), 0.09)), fill=NERVE, color="ink", width=0.8)
    # the three bones
    ham = closed([(2.15, 1.44), (2.18, 1.46), (2.27, 1.70), (2.36, 1.82), (2.36, 1.95), (2.26, 1.99), (2.17, 1.92), (2.19, 1.78), (2.18, 1.66)])
    anv = closed([(2.36, 1.93), (2.44, 1.99), (2.55, 1.93), (2.53, 1.80), (2.55, 1.60), (2.61, 1.52), (2.57, 1.48), (2.48, 1.58), (2.45, 1.76), (2.37, 1.80)])
    c.polygon(anv, fill="white", color="ink", width=1.1)
    c.polygon(ham, fill="white", color="ink", width=1.1)
    c.spline([(2.60, 1.52), (2.70, 1.59), (2.80, 1.61), (2.89, 1.62)], color="ink", width=1.6)
    c.spline([(2.60, 1.51), (2.70, 1.46), (2.80, 1.45), (2.89, 1.45)], color="ink", width=1.6)
    c.circle((2.60, 1.515), 0.030, fill="white", color="ink")
    c.segment((2.905, 1.42), (2.905, 1.65), color="ink", width=3.0)
    # sound
    for r in (0.22, 0.38, 0.54):
        c.path(arc(-0.02, 1.52, r, -32, 32, 20), color="accent", width=1.5)
    # labels
    say(c, 0.02, 1.02, "sound", pos="right", color="accent")
    say(c, 0.52, 0.18, "1  outer ear")
    lead(c, (0.72, 0.28), (0.86, 0.50))
    say(c, 1.66, 0.18, "2  eardrum")
    lead(c, (1.74, 0.29), (2.19, 1.27))
    say(c, 2.62, 2.84, "3  three bones")
    lead(c, (2.56, 2.74), (2.46, 2.00))
    say(c, 2.76, 0.18, "4  oval window")
    lead(c, (2.76, 0.29), (2.90, 1.40))
    say(c, 3.86, 0.18, "5  cochlea")
    lead(c, (3.84, 0.29), (3.80, 0.66))
    say(c, 4.28, 2.84, "canals of balance")
    lead(c, (3.98, 2.74), (3.58, 2.24))
    say(c, 4.94, 1.20, "nerve")
