"""A2, Chapter 7, fig:a2-07-eye-section (02-an-eye-as-a-camera-and-not.md). A cut through an eye from top to bottom, twice the real size, with measures of the schematic eye: length 25 mm, radius of the cornea 7.8 mm, lens 4 mm thick, image rays through a nodal point 17 mm in front of the retina."""

import math

import numpy as np

from _a2_07 import FLUID, GREY, NERVE, arc, lead, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
PANELS = 5           # the numbers 1 to 5 in the drawing are the five steps
K = 2 / 25.4                    # one millimetre of the eye, drawn at twice its size
CX, CY = 3.05, 1.20
CONE = tint("protein", 0.60)


def e(x, y):
    """A point of the eye in millimetres from the middle of the ball."""
    return (CX + K * x, CY + K * y)


def tree(c, x, y, h, up=1, wide=1.0):
    """A tree with its foot at (x, y). up=-1 turns it upside down."""
    t = lambda p: [(x + h * wide * a, y + up * h * b) for a, b in p]
    c.polygon(t([(-0.045, 0), (0.045, 0), (0.03, 0.42), (-0.03, 0.42)]), fill=GREY, color="ink", width=0.5)
    c.polygon(sh.spline(np.array(t([(0.0, 0.27), (-0.17, 0.29), (-0.25, 0.42), (-0.20, 0.55), (-0.22, 0.68), (-0.13, 0.80), (-0.10, 0.93), (0.0, 1.0), (0.10, 0.93), (0.13, 0.80), (0.22, 0.68), (0.20, 0.55), (0.25, 0.42), (0.17, 0.29)])), 6, closed=True), fill=tint("wall", 0.42), color="ink", width=0.7)


@figure("a2-07-eye-section", size=(W, H), aspect="equal",
        alt="A cut through an eye from top to bottom, with a tree far away at the left. Two rays from the top of the tree and one from its foot enter through "
            "the cornea and cross inside the eye. On the retina lies a small tree upside down. Labels name the cornea, the pupil, the lens, the retina, the centre "
            "of sharp sight, and the optic nerve. The optic nerve leaves a little below the centre.")
def eye_section(c):
    c.view(0, W, 0, H)
    # the nerve, behind the ball
    a = math.radians(-17)
    n0 = np.array([11.6 * math.cos(a), 11.6 * math.sin(a)])
    p = sh.spline([n0, n0 + [3.0, -0.7], n0 + [6.4, -1.5], n0 + [10.5, -2.2]], 10)
    c.polygon([e(*q) for q in sh.tube(p, np.full(len(p), 3.0))], fill=NERVE, color="ink", width=0.8)
    # the ball with its white wall, open at the front
    out = arc(CX, CY, 12 * K, 152, -152, 90)
    c.polygon([*out, *arc(CX, CY, 11.1 * K, -152, 152, 90)], fill="white", color="ink", width=0.8)
    inside = [*arc(CX, CY, 11.1 * K, 152, -152, 90), *arc(CX - 5.2 * K, CY, 7.3 * K, 227, 133, 40)]
    c.polygon(inside, fill=tint("water", 0.88), color="none", width=0.0)
    c.polygon([*arc(CX, CY, 11.1 * K, 118, -118, 90), *arc(CX, CY, 10.4 * K, -118, 118, 90)], fill=CONE, color="ink", width=0.5)
    c.polygon([*arc(CX - 5.2 * K, CY, 7.8 * K, 134, 226, 40), *arc(CX - 5.2 * K, CY, 7.15 * K, 226, 134, 40)], fill=FLUID, color="ink", width=0.8)
    # the light
    nod = np.array([-5.0, 0.0])
    top, foot = np.array([0.36, 1.92]), np.array([0.36, 0.66])
    mm = lambda q: (np.array(q) - [CX, CY]) / K
    def hit(q):
        d = nod - mm(q)
        d = d / np.hypot(*d)
        b = float(nod @ d)
        return nod + d * (-b + math.sqrt(b * b - float(nod @ nod) + 10.4 ** 2))
    it, jf = hit(top), hit(foot)
    def front(y):
        return np.array([-5.2 - math.sqrt(7.8 ** 2 - y * y), y])
    def ray(q, y, end):
        a1 = front(y)
        l1 = np.array([-7.4, 0.50 * y + 0.12 * (nod[1] + mm(q)[1]) * 0.18])
        c.path([tuple(q), e(*a1), e(*l1), e(*end)], color="accent", width=1.1)
    ray(top, 3.1, it)
    ray(top, -1.2, it)
    c.path([tuple(foot), e(*jf)], color="accent", width=1.1, dash="dashed")
    # lens, iris, muscle ring
    u = np.radians(np.linspace(0, 360, 60))
    lens = np.stack([-7.3 + np.where(np.cos(u) < 0, 1.8, 2.3) * np.cos(u), 4.5 * np.sin(u)], axis=1)
    c.polygon([e(*q) for q in lens], fill=FLUID, color="ink", width=0.9, opacity=0.75)
    for m in (1, -1):
        c.polygon([e(-9.5, m * 1.9), e(-9.1, m * 1.9), e(-9.0, m * 5.6), e(-9.9, m * 5.6)], fill=GREY, color="ink", width=0.6)
        c.spline([e(-9.0, m * 6.4), e(-6.2, m * 8.2), e(-7.0, m * 5.5), e(-8.7, m * 5.4)], fill=tint("energy", 0.70), color="ink", width=0.6)
    # the picture on the retina
    size = (jf[1] - it[1]) * K
    x = CX + 9.6 * K - 0.02
    tree(c, x - 0.05, CY + jf[1] * K, size, up=-1, wide=0.62)
    tree(c, 0.36, foot[1], top[1] - foot[1])
    # labels
    say(c, 1.52, 2.30, "1  cornea")
    lead(c, (1.68, 2.20), e(-12.2, 3.2))
    say(c, 1.62, 0.12, "2  pupil")
    lead(c, (1.76, 0.22), e(-9.35, -0.6))
    say(c, 2.42, 2.36, "3  lens")
    lead(c, (2.44, 2.26), e(-7.2, 3.2))
    say(c, 4.20, 2.20, "4  retina", pos="right")
    lead(c, (4.18, 2.18), e(7.4, 7.7))
    say(c, 4.26, 1.44, "centre of", pos="right")
    say(c, 4.26, 1.27, "sharp sight", pos="right")
    lead(c, (4.24, 1.36), e(10.9, 0.05))
    say(c, 4.62, 0.44, "5  optic nerve")
    c.circle(e(10.75, 0.0), 0.030, fill="ink", color="ink")
