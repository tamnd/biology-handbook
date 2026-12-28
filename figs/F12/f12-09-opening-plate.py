"""F12, Chapter 9, fig:f12-09-opening-plate (index.md). A street with three dogs, and a wolf on the hill behind it."""

import numpy as np

from _f12_09 import DARK, FAINT, GREY, MID, PALE, RED, SHADE, closed, dog, limb, line, oval, put, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
STREET = 0.95


def lying(c, q, fill=RED):
    """A dog that lies on its belly with the front legs out and the head up, 1.3 long, on y = 0."""
    c.polygon(q(limb([(-0.62, 0.10), (-0.82, 0.06), (-0.98, 0.10), (-1.06, 0.20)], (0.11, 0.09, 0.07, 0.03))), fill=fill, color="ink", width=0.8)
    trunk = closed((-0.62, 0.02), (-0.70, 0.22), (-0.52, 0.42), (-0.10, 0.44), (0.22, 0.52), (0.40, 0.40), (0.42, 0.16), (0.34, 0.02))
    neck = limb([(0.22, 0.32), (0.34, 0.55), (0.44, 0.72)], (0.34, 0.28, 0.24))
    skull = oval(0.47, 0.76, 0.155, 0.145)
    snout = limb([(0.54, 0.72), (0.68, 0.69), (0.80, 0.66)], (0.20, 0.15, 0.115))
    leg = limb([(0.26, 0.10), (0.50, 0.055), (0.80, 0.05)], (0.16, 0.10, 0.085))
    c.polygon(q(leg + (0.09, 0.035)), fill=DARK, color="ink", width=0.6)
    near = np.array([(0.36, 0.86), (0.36, 1.08), (0.50, 0.89)])
    c.polygon(q(near + (0.08, 0.01)), fill=DARK, color="ink", width=0.6)
    c.polygon(q(sh.union([trunk, neck, skull, snout, leg], 0.01, 1.4)), fill=fill, color="ink", width=0.8)
    c.polygon(q(near), fill=fill, color="ink", width=0.7)
    line(c, *q([(-0.22, 0.30), (-0.16, 0.14), (-0.36, 0.05), (-0.10, 0.035), (0.02, 0.05)]), width=0.6)
    c.polygon(q(oval(0.54, 0.79, 0.02, n=16)), fill="ink", color=None)
    c.polygon(q(oval(0.82, 0.685, 0.03, 0.025, n=16)), fill="ink", color=None)
    line(c, *q([(0.82, 0.64), (0.70, 0.64), (0.62, 0.67)]), width=0.5)


def person(c, q):
    """A person with a conical hat, seen from the side, looking to the left, 1 high, with a hand in front."""
    for d, f in ((0.03, DARK), (-0.02, GREY)):
        c.polygon(q(limb([(0.02 + d, 0.48), (0.02 + d * 2.0, 0.25), (0.02 + d * 2.8, 0.04)], (0.15, 0.115, 0.09))), fill=f, color="ink", width=0.7)
        c.polygon(q(limb([(0.03 + d * 2.8, 0.02), (-0.06 + d * 2.8, 0.018)], (0.04, 0.035))), fill="ink", color=None)
    c.polygon(q(closed((-0.05, 0.42), (-0.08, 0.60), (-0.05, 0.76), (0.03, 0.80), (0.10, 0.74), (0.13, 0.58), (0.12, 0.40), (0.03, 0.39))), fill="white", color="ink", width=0.9)
    c.polygon(q(limb([(0.02, 0.80), (0.015, 0.86)], (0.06, 0.055))), fill="white", color="ink", width=0.7)
    c.polygon(q(oval(0.0, 0.885, 0.058, 0.068)), fill="white", color="ink", width=0.8)
    c.polygon(q([(-0.052, 0.89), (-0.075, 0.868), (-0.05, 0.865)]), fill="white", color="ink", width=0.7)
    c.polygon(q(oval(-0.03, 0.884, 0.006, n=10)), fill="ink", color=None)
    c.polygon(q([(-0.17, 0.895), (0.15, 0.925), (0.0, 1.03)]), fill=SHADE, color="ink", width=0.9)
    c.polygon(q(limb([(0.05, 0.72), (0.0, 0.58), (-0.15, 0.52)], (0.085, 0.07, 0.045))), fill="white", color="ink", width=0.9)
    c.polygon(q(oval(-0.165, 0.515, 0.022, 0.02, n=20)), fill="white", color="ink", width=0.6)


def duck(c, q):
    line(c, *q([(0.0, 0.10), (0.02, 0.0), (-0.05, 0.0)]), width=0.8)
    c.polygon(q(closed((0.32, 0.30), (0.12, 0.30), (-0.10, 0.28), (-0.20, 0.38), (-0.30, 0.36), (-0.24, 0.20), (-0.06, 0.08), (0.16, 0.12))), fill="white", color="ink", width=0.7)
    c.polygon(q(oval(-0.24, 0.50, 0.085, 0.08, n=24)), fill="white", color="ink", width=0.7)
    c.polygon(q([(-0.31, 0.53), (-0.44, 0.47), (-0.31, 0.46)]), fill=GREY, color="ink", width=0.5)
    c.polygon(q(limb([(-0.24, 0.47), (-0.22, 0.38), (-0.12, 0.26)], (0.09, 0.09, 0.12))), fill="white", color=None)


@figure("f12-09-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a village street in the morning. In front of a house with a tiled roof lies a brown dog with upright ears. On the right a person with a conical "
            "hat holds a lead with a small fluffy dog on it. In the middle walks a black and white dog with half folded ears, and behind it stand two ducks. Behind the "
            "street stands a hill, and on its ridge, small and pale, stands a wolf.")
def plate(c):
    c.view(0, W, 0, H)
    hill = sh.spline([(1.2, 1.35), (2.0, 1.95), (2.8, 2.42), (3.35, 2.55), (3.9, 2.46), (4.6, 1.98), (W, 1.72)], 12)
    c.polygon(np.vstack([hill, [(W, STREET), (1.2, STREET)]]), fill=FAINT, color=None)
    c.path(hill, color="muted", width=0.8)
    near = sh.spline([(1.9, 1.10), (2.6, 1.38), (3.4, 1.30), (4.3, 1.48), (W, 1.30)], 12)
    c.polygon(np.vstack([near, [(W, STREET), (1.9, STREET)]]), fill=PALE, color=None)
    dog(c, put(3.36, 2.53, 0.30), "wolf", fill=PALE, k=0.55, far=MID)
    c.circle((4.62, 2.96), 0.20, fill="white", color="muted", width=0.9)
    # the house
    c.polygon([(0.10, STREET), (1.86, STREET), (1.86, 2.20), (0.10, 2.20)], fill="white", color="ink", width=1.0)
    c.polygon([(0.0, 2.10), (2.06, 2.10), (1.74, 2.86), (0.0, 2.86)], fill=SHADE, color="ink", width=1.0)
    for i in range(1, 5):
        y = 2.10 + 0.152 * i
        c.segment((0.0, y), (2.06 - 0.32 * (y - 2.10) / 0.76, y), width=0.4)
        for j in range(15):
            x = 0.07 + 0.14 * j + (0.07 if i % 2 else 0)
            if x < 2.0 - 0.32 * (y - 2.10) / 0.76:
                c.segment((x, y - 0.152), (x, y), width=0.4)
    c.polygon([(0.96, STREET), (1.60, STREET), (1.60, 1.92), (0.96, 1.92)], fill=MID, color="ink", width=0.9)
    c.polygon([(0.96, 1.92), (1.60, 1.92), (1.60, 1.70), (0.96, 1.70)], fill="white", color="ink", width=0.7)
    for x in (1.12, 1.28, 1.44):
        c.segment((x, 1.70), (x, 1.92), width=0.6)
    # the pot of the noodle shop on a table
    c.polygon([(0.16, 1.36), (0.86, 1.36), (0.86, 1.42), (0.16, 1.42)], fill=GREY, color="ink", width=0.8)
    for x in (0.22, 0.80):
        c.segment((x, STREET), (x, 1.36), width=1.6)
    c.polygon(closed((0.32, 1.43), (0.30, 1.66), (0.72, 1.66), (0.70, 1.43), n=3), fill=GREY, color="ink", width=0.9)
    for x in (0.42, 0.56):
        line(c, (x, 1.74), (x + 0.05, 1.80), (x - 0.02, 1.88), (x + 0.04, 1.95), color="muted", width=0.9)
    # the street
    c.segment((0.0, STREET), (W, STREET), width=0.9)
    lying(c, put(1.06, 0.28, 0.66))
    for x, y, s in ((3.72, 1.00, 0.36), (4.02, 1.05, 0.34)):
        duck(c, put(x, y, s))
    dog(c, put(2.72, 0.30, 0.70), "collie", fill=DARK, k=0.8, far="ink", white=True)
    person(c, put(4.88, 0.36, 1.92))
    dog(c, put(4.02, 0.30, 0.28), "pom", fill=RED, k=0.65)
    line(c, (4.56, 1.345), (4.40, 0.90), (4.16, 0.58), width=0.9)
