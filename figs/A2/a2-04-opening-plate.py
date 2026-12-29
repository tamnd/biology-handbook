"""A2, Chapter 4, fig:a2-04-opening-plate. One thigh bone, dry on a shelf and alive in a leg. The outlines of the bone and of the skin are those of the shared body of the volume."""

import numpy as np

from _a2_04 import BLOOD, BONE, MARROW, PALE, SHADE, lead, oval, say, w
from _a2_body import TONE, outlines
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

W, H = w(1), 3.55
S = 3.0 / 466
V0 = 446.0


def at(p, x):
    """Points of the body in mm on the page, with the middle of the bone at x."""
    return (np.asarray(p, float) - [91.0, V0]) * S + [x, 0.32]


def sides(ring, v):
    """The left and the right edge of the bone at the height v."""
    a, b = ring, np.roll(ring, -1, axis=0)
    hit = (a[:, 1] > v) != (b[:, 1] > v)
    a, b = a[hit], b[hit]
    u = a[:, 0] + (v - a[:, 1]) / (b[:, 1] - a[:, 1]) * (b[:, 0] - a[:, 0])
    return u.min(), u.max()


def window(ring, lo, hi, inset):
    vs = np.linspace(lo, hi, 12)
    e = np.array([sides(ring, v) for v in vs])
    return np.vstack([np.stack([e[:, 0] + inset, vs], axis=1), np.stack([e[:, 1] - inset, vs], axis=1)[::-1]])


@figure("a2-04-opening-plate", size=(W, H), aspect="equal",
        alt="Two pictures side by side. On the left a dry thigh bone stands on a museum shelf: pale, with a round head at the top and two knobs at the bottom, and "
            "nothing around it. On the right the same bone in a living leg: a pink skin around the shaft, vessels that enter it, smooth white cartilage on both "
            "ends, and yellow marrow in a window cut into the shaft.")
def plate(c):
    c.view(0, 5.29, 0, 3.5)
    femur = outlines("skeleton/femur", "front", "left")[0][0]
    # the shelf
    x = 1.12
    c.polygon([(0.12, 0.16), (2.12, 0.16), (2.12, 0.28), (0.12, 0.28)], fill=tint("ink", 0.72), color="ink", width=0.8)
    for u in (0.42, 1.82):
        c.polygon([(u - 0.05, 0.16), (u + 0.05, 0.16), (u + 0.05, 0.02), (u - 0.05, 0.02)], fill=tint("ink", 0.72), color="ink", width=0.8)
    c.polygon([(x - 0.42, 0.28), (x + 0.42, 0.28), (x + 0.36, 0.34), (x - 0.36, 0.34)], fill=PALE, color="ink", width=0.7)
    c.shapes([at(femur, x)], fill=tint("membrane", 0.86), color="ink", width=1.0)
    # the leg
    x = 3.36
    lo, hi = at((0, 432), x)[1], at((0, 918), x)[1]
    box = np.array([(x - 0.54, lo), (x + 0.66, lo), (x + 0.66, hi), (x - 0.54, hi)])
    for shape in outlines("surface/skin", "front"):
        c.shapes([at(r, x) for r in shape], fill=TONE["skin"], color="ink", width=0.7, clip=box)
    bone = at(femur, x)
    c.shapes([bone], fill=SHADE, color=None, layer=MAIN)
    white = tint("water", 0.93)
    head = at(oval(88, 888, 27, 27), x)
    c.shapes([bone], fill=white, color=None, layer=MAIN, clip=head)
    foot = at([(20, 440), (120, 440), (120, 468), (76, 476), (20, 468)], x)
    c.shapes([bone], fill=white, color=None, layer=MAIN, clip=foot)
    c.shapes([bone], fill=None, color="ink", width=1.0, layer=MAIN)
    c.polygon(at(window(femur, 610, 740, 3.0), x), fill=BONE, color="ink", width=0.7)
    c.polygon(at(window(femur, 616, 734, 9.0), x), fill=MARROW, color="ink", width=0.5)
    trunk = at([(48, 905), (52, 840), (56, 760), (50, 680), (40, 600), (28, 540)], x)
    c.spline(trunk, color=BLOOD, width=2.6)
    for q in ([(54, 800), (70, 790), (88, 772), (100, 758)], [(47, 655), (56, 620), (64, 590), (78, 572)], [(33, 562), (38, 530), (44, 512), (58, 500)], [(52, 850), (66, 848), (92, 842), (108, 852)]):
        c.spline(at(q, x), color=BLOOD, width=1.6)
        c.circle(at(q[-1], x), 0.022, fill="ink", color=None)
    tx = 4.24
    for y, words, q in ((at((0, 888), x)[1], "cartilage", (108, 893)), (at((0, 800), x)[1], "skin of the bone", (121, 800)), (at((0, 675), x)[1], "marrow", (100, 675)), (at((0, 460), x)[1], "cartilage", (102, 460))):
        lead(c, (tx - 0.04, y), at(q, x))
        say(c, tx, y, words, pos="right")
    y = at((0, 590), x)[1]
    lead(c, (2.70, y), at((43, 612), x))
    say(c, 2.68, y, "vessel", pos="left")
