"""E4, Chapter 11, fig:e4-11-jaw-ear (07-jaw-bones-that-hear.md). Four stages of the back of the jaw, with one colour for one bone.

The set of bones and their names: Maier and Ruf (2016) and Anthwal and co-workers (2020). Picture b after the scans of Thrinaxodon in Wilken
and co-workers (2025), redrawn as a sketch. The pictures have no common scale; the ear in picture d is drawn larger than it is."""

import numpy as np

from _e4_11 import ANGULAR, ARTICULAR, BONE, CODE, QUADRATE, STAPES, curve, lead, oval, put, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6
PANELS = 4           # one panel for each step of mech:e4-11-jaw-ear
S = 2.2
GHOST = tint("muted", 0.94)


def teeth(c, q, us, y, t=0.05, half=0.013, up=False):
    for u in us:
        s = -1 if up else 1
        c.polygon(q([(u - half, y), (u + half, y), (u, y + s * t)]), fill="white", color="ink", width=0.45)


def bone(c, q, pts, fill, width=0.8, spline=True):
    c.polygon(q(curve(pts, closed=True) if spline else pts), fill=fill, color="ink", width=width)


def head(c, q, pts, eye, hole=None):
    """The skull behind it all, pale and with a grey edge."""
    c.polygon(q(curve(pts, closed=True)), fill=GHOST, color="muted", width=0.7)
    c.polygon(q(oval(*eye)), fill="white", color="muted", width=0.7)
    if hole:
        c.polygon(q(oval(*hole)), fill="white", color="muted", width=0.7)


def early(c, q):
    head(c, q, [(0.0, 0.21), (0.03, 0.32), (0.2, 0.42), (0.45, 0.5), (0.62, 0.55), (0.8, 0.52), (0.95, 0.42), (1.0, 0.27), (0.95, 0.2), (0.85, 0.22), (0.7, 0.19), (0.5, 0.2), (0.3, 0.17), (0.15, 0.19)],
         (0.62, 0.41, 0.06, 0.06), (0.79, 0.35, 0.05, 0.07))
    teeth(c, q, np.linspace(0.05, 0.55, 9), 0.19)
    c.polygon(q(sh.tube(np.array([(0.9, 0.2), (1.0, 0.17), (1.07, 0.18)]), np.array([0.06, 0.045, 0.07]))), fill=STAPES, color="ink", width=0.8)
    bone(c, q, [(0.52, 0.02), (0.6, 0.12), (0.72, 0.17), (0.82, 0.14), (0.88, 0.08), (0.85, -0.03), (0.78, -0.06), (0.73, 0.0), (0.7, -0.06), (0.6, -0.04)], ANGULAR)
    bone(c, q, [(0.8, 0.06), (0.84, 0.11), (0.93, 0.105), (0.99, 0.09), (0.99, 0.03), (0.92, 0.0), (0.84, 0.01)], ARTICULAR)
    bone(c, q, [(0.86, 0.13), (0.88, 0.3), (0.93, 0.32), (0.96, 0.24), (0.97, 0.13), (0.91, 0.115)], QUADRATE)
    bone(c, q, [(0.02, 0.06), (0.03, 0.12), (0.2, 0.11), (0.45, 0.12), (0.6, 0.16), (0.68, 0.17), (0.64, 0.1), (0.54, 0.02), (0.3, 0.0), (0.1, 0.0)], BONE)


def later(c, q):
    head(c, q, [(0.0, 0.21), (0.03, 0.33), (0.2, 0.42), (0.45, 0.47), (0.65, 0.52), (0.85, 0.5), (0.97, 0.38), (0.98, 0.26), (0.9, 0.22), (0.75, 0.25), (0.55, 0.21), (0.3, 0.18), (0.15, 0.19)],
         (0.45, 0.35, 0.065, 0.06), (0.71, 0.38, 0.12, 0.075))
    teeth(c, q, np.linspace(0.05, 0.5, 9), 0.19)
    c.polygon(q(sh.tube(np.array([(0.92, 0.17), (1.0, 0.155), (1.06, 0.165)]), np.array([0.04, 0.028, 0.045]))), fill=STAPES, color="ink", width=0.8)
    bone(c, q, [(0.62, 0.05), (0.7, 0.1), (0.82, 0.11), (0.86, 0.085), (0.82, 0.055), (0.79, -0.02), (0.755, -0.045), (0.745, 0.0), (0.76, 0.045), (0.68, 0.03)], ANGULAR)
    bone(c, q, [(0.82, 0.07), (0.85, 0.11), (0.92, 0.115), (0.95, 0.085), (0.92, 0.055), (0.86, 0.05)], ARTICULAR)
    bone(c, q, [(0.875, 0.13), (0.87, 0.2), (0.9, 0.235), (0.945, 0.2), (0.945, 0.13), (0.91, 0.12)], QUADRATE)
    bone(c, q, [(0.02, 0.06), (0.03, 0.12), (0.2, 0.11), (0.45, 0.12), (0.56, 0.17), (0.62, 0.33), (0.69, 0.4), (0.75, 0.34), (0.74, 0.18), (0.7, 0.07), (0.6, -0.01), (0.5, 0.01), (0.3, 0.0), (0.1, 0.0)], BONE)


def double(c, q):
    head(c, q, [(0.0, 0.2), (0.03, 0.3), (0.2, 0.38), (0.45, 0.45), (0.68, 0.5), (0.9, 0.46), (1.0, 0.33), (0.99, 0.17), (0.93, 0.175), (0.88, 0.225), (0.75, 0.25), (0.55, 0.21), (0.3, 0.18), (0.15, 0.19)],
         (0.45, 0.34, 0.065, 0.055), (0.7, 0.37, 0.12, 0.065))
    teeth(c, q, np.linspace(0.05, 0.56, 10), 0.19)
    c.polygon(q(sh.tube(np.array([(0.95, 0.12), (1.02, 0.11), (1.07, 0.12)]), np.array([0.026, 0.018, 0.035]))), fill=STAPES, color="ink", width=0.8)
    bone(c, q, [(0.02, 0.06), (0.03, 0.12), (0.2, 0.11), (0.45, 0.12), (0.55, 0.17), (0.6, 0.31), (0.66, 0.38), (0.71, 0.33), (0.74, 0.21), (0.82, 0.195), (0.87, 0.215), (0.9, 0.19), (0.86, 0.15), (0.76, 0.1), (0.68, 0.0), (0.62, 0.0), (0.5, 0.01), (0.3, 0.0), (0.1, 0.0)], BONE)
    bone(c, q, [(0.7, 0.055), (0.78, 0.085), (0.87, 0.09), (0.88, 0.07), (0.83, 0.05), (0.81, -0.01), (0.785, -0.02), (0.785, 0.045)], ANGULAR)
    bone(c, q, [(0.86, 0.06), (0.88, 0.095), (0.93, 0.095), (0.95, 0.075), (0.92, 0.05)], ARTICULAR)
    bone(c, q, [(0.92, 0.11), (0.91, 0.16), (0.94, 0.185), (0.97, 0.155), (0.965, 0.115)], QUADRATE)


def living(c, q):
    head(c, q, [(0.0, 0.2), (0.03, 0.29), (0.2, 0.35), (0.42, 0.45), (0.65, 0.55), (0.88, 0.53), (1.06, 0.4), (1.14, 0.16), (1.06, 0.04), (0.98, 0.1), (0.93, 0.24), (0.8, 0.27), (0.55, 0.21), (0.3, 0.18), (0.15, 0.19)],
         (0.42, 0.33, 0.06, 0.05))
    teeth(c, q, np.linspace(0.05, 0.56, 10), 0.19)
    bone(c, q, [(0.02, 0.06), (0.03, 0.12), (0.2, 0.11), (0.45, 0.12), (0.55, 0.17), (0.59, 0.31), (0.64, 0.37), (0.69, 0.3), (0.73, 0.24), (0.79, 0.25), (0.83, 0.28), (0.87, 0.25), (0.83, 0.17), (0.8, 0.06), (0.76, -0.03), (0.68, 0.0), (0.5, 0.0), (0.3, -0.01), (0.1, 0.0)], BONE)
    # the ear, larger than it is: ring, eardrum, hammer, anvil, stirrup
    c.polygon(q(oval(0.93, 0.075, 0.058, 0.08)), fill=tint("rna", 0.6), color="ink", width=0.6)
    ring = np.radians(np.linspace(70, 335, 30))
    c.polygon(q(sh.tube(np.stack([0.93 + 0.062 * np.cos(ring), 0.075 + 0.085 * np.sin(ring)], axis=1), 0.024)), fill=ANGULAR, color="ink", width=0.7)
    c.polygon(q(sh.union([sh.tube(np.array([(0.932, 0.075), (0.952, 0.13), (0.966, 0.185)]), np.array([0.016, 0.022, 0.03])), oval(0.968, 0.19, 0.027, 0.03)], grain=0.003)), fill=ARTICULAR, color="ink", width=0.7)
    c.polygon(q(sh.union([oval(1.012, 0.19, 0.028, 0.027), sh.tube(np.array([(1.02, 0.18), (1.03, 0.14), (1.03, 0.115)]), np.array([0.026, 0.018, 0.013]))], grain=0.003)), fill=QUADRATE, color="ink", width=0.7)
    c.spline(q([(1.04, 0.112), (1.06, 0.135), (1.09, 0.135)]), color=STAPES, width=1.8)
    c.spline(q([(1.04, 0.108), (1.06, 0.085), (1.09, 0.085)]), color=STAPES, width=1.8)
    c.segment(*q([(1.092, 0.07), (1.092, 0.15)]), color=STAPES, width=2.4)


@figure("e4-11-jaw-ear", size=(W, H), aspect="equal",
        alt="Four drawings of the lower jaw and the back of the skull from the side, all facing left, with the same colours for the same bones. Picture a: a long dentary in front, a large angular"
            " and articular behind, and the quadrate above the articular. Picture b: the dentary is larger with a high back part, and the coloured bones are small rods behind it. Picture c: the"
            " dentary touches the skull with a knob, and the small coloured bones form a second joint behind it. Picture d: the jaw is the dentary only, and the tiny coloured bones hang behind"
            " the joint with an eardrum in a ring.")
def jaw_ear(c):
    c.view(0, W, 0, H)
    xa, xb, up, low = 0.08, 2.76, 2.3, 0.86
    for x, y, draw, word in ((xa, up, early, "(a)~many bones"), (xb, up, later, "(b)~a shrinking back"), (xa, low, double, "(c)~two joints"), (xb, low, living, "(d)~an ear")):
        draw(c, lambda p, x=x, y=y: put(p, x, y, S))
        say(c, x, y - 0.17, word, pos="right")
    say(c, xa + 0.3 * S, up + 0.055 * S, "dentary")
    say(c, xb + 0.3 * S, low + 0.05 * S, "dentary")
    say(c, xb + 0.98 * S, low - 0.17, "eardrum")
    lead(c, (xb + 0.94 * S, low - 0.08), (xb + 0.925 * S, low + 0.035 * S))
    for (x, y), fill, word in (((0.12, 0.36), ANGULAR, "angular, ring of the eardrum"), ((0.12, 0.13), ARTICULAR, "articular, hammer"), ((2.9, 0.36), QUADRATE, "quadrate, anvil"), ((2.9, 0.13), STAPES, "stapes, stirrup")):
        c.polygon([(x, y - 0.055), (x + 0.2, y - 0.055), (x + 0.2, y + 0.055), (x, y + 0.055)], fill=fill, color="ink", width=0.6)
        say(c, x + 0.28, y, word, pos="right")
