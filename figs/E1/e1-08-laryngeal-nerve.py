"""E1, Chapter 8, fig:e1-08-laryngeal-nerve (02-rival-explanations.md). The recurrent laryngeal nerve in an early
embryo, a person and a giraffe: in each it passes behind the same artery. The path follows Wedel 2012, ref wedel2012.
Our own drawing, not to scale."""

import numpy as np

from _e1_08 import CODE, at, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
SKIN = tint("membrane", 0.86)


def tube(pts, wide):
    """A tube through a few points with a width at each of them."""
    p = np.array(pts, float)
    n = 10
    wd = np.interp(np.linspace(0, len(p) - 1, (len(p) - 1) * n + 1), np.arange(len(p)), np.asarray(wide, float))
    return sh.tube(sh.spline(p, n=n), wd)


def body(c, parts, grain=0.012, blend=2.0, foot=0.0):
    """The outline round the parts, cut off flat at the height foot."""
    line = sh.union(parts, grain, blend, step=0.03)
    line[:, 1] = np.maximum(line[:, 1], foot)
    c.polygon(line, fill=SKIN, color="ink", width=0.9)


def brain(c, x, y, a, b):
    u = np.linspace(0, 2 * np.pi, 30, endpoint=False)
    c.polygon(np.stack([x + a * np.cos(u), y + b * np.sin(u)], axis=1), fill=tint("ink", 0.65), color="ink", width=0.8)


def heart(c, x, y, s):
    c.spline(at([(-0.5, 0.35), (-0.1, 0.5), (0.35, 0.4), (0.5, 0.05), (0.25, -0.4), (0.05, -0.55), (-0.35, -0.2)], x, y, s),
             closed=True, fill=tint("ink", 0.45), color="ink", width=0.8)


def nerve(c, pts):
    c.spline(pts, color="accent", width=1.6)


def artery(c, pts):
    """An artery, drawn after the nerve that passes behind it."""
    c.spline(pts, color="ink", width=4.6)
    c.spline(pts, color="white", width=2.8)


def voice(c, x, y, a=0.09, b=0.11):
    c.rounded_rect(x - a, y - b, x + a, y + b, 0.03, fill="white", color="ink", width=1.0)


def embryo(c):
    body(c, [tube([(0.62, 2.52), (0.95, 2.62), (1.2, 2.35), (1.22, 1.9), (1.08, 1.4), (0.85, 1.05), (0.6, 0.92)],
                  [0.52, 0.66, 0.68, 0.62, 0.46, 0.28, 0.1]),
             sh.place(sh.blob(0.27, 0.27, 0.0), (0.88, 1.83))])
    brain(c, 0.9, 2.68, 0.22, 0.15)
    heart(c, 0.86, 1.72, 0.27)
    nerve(c, [(1.08, 2.62), (1.34, 2.48), (1.44, 2.2), (1.4, 1.93), (1.26, 1.8), (1.12, 1.85), (1.08, 2.03)])
    artery(c, [(0.87, 1.86), (0.9, 2.25), (1.05, 2.42), (1.27, 2.43)])
    artery(c, [(0.9, 1.86), (0.96, 2.12), (1.1, 2.24), (1.32, 2.25)])
    artery(c, [(0.92, 1.84), (1.0, 1.92), (1.14, 1.96), (1.32, 1.96)])
    voice(c, 1.09, 2.1, 0.05, 0.05)


def person(c):
    x = 2.45
    body(c, [sh.place(sh.blob(0.3, 0.36, 0.0), (x, 2.72)), tube([(x - 0.04, 2.6), (x - 0.06, 2.0)], [0.32, 0.36]),
             tube([(x + 0.27, 2.75), (x + 0.36, 2.66), (x + 0.28, 2.62)], [0.06, 0.09, 0.06]),
             tube([(x + 0.12, 2.46), (x + 0.24, 2.44)], [0.18, 0.12]),
             tube([(x - 0.06, 1.92), (x - 0.02, 1.4), (x - 0.04, 0.95)], [0.62, 1.02, 0.92])], foot=0.72)
    brain(c, x - 0.03, 2.82, 0.2, 0.15)
    heart(c, x + 0.05, 1.23, 0.4)
    nerve(c, [(x - 0.09, 2.7), (x - 0.13, 2.4), (x - 0.13, 1.9), (x - 0.08, 1.58), (x + 0.02, 1.49), (x + 0.07, 1.62),
              (x + 0.04, 1.9), (x + 0.03, 2.12)])
    artery(c, [(x - 0.02, 1.4), (x - 0.03, 1.56), (x + 0.05, 1.67), (x + 0.2, 1.62), (x + 0.24, 1.5)])
    voice(c, x + 0.03, 2.2, 0.065, 0.085)


def giraffe(c):
    x = 3.95
    body(c, [tube([(x - 0.62, 1.02), (x - 0.25, 1.12), (x + 0.12, 1.2)], [0.5, 0.6, 0.62]),
             tube([(x + 0.1, 1.2), (x + 0.33, 1.75), (x + 0.5, 2.4), (x + 0.58, 2.9)], [0.56, 0.36, 0.24, 0.2]),
             tube([(x + 0.55, 2.95), (x + 0.75, 2.9), (x + 0.98, 2.76)], [0.27, 0.23, 0.13]),
             tube([(x + 0.56, 3.0), (x + 0.54, 3.15)], [0.07, 0.06]), tube([(x + 0.48, 2.98), (x + 0.34, 3.02)], [0.09, 0.03]),
             tube([(x - 0.72, 1.0), (x - 0.76, 0.6), (x - 0.72, 0.22)], [0.26, 0.12, 0.09]),
             tube([(x - 0.52, 0.95), (x - 0.54, 0.6), (x - 0.5, 0.22)], [0.24, 0.12, 0.09]),
             tube([(x + 0.02, 1.05), (x + 0.02, 0.6), (x + 0.0, 0.22)], [0.26, 0.12, 0.09]),
             tube([(x + 0.23, 1.1), (x + 0.24, 0.6), (x + 0.23, 0.22)], [0.22, 0.12, 0.09]),
             tube([(x - 0.84, 1.1), (x - 0.98, 0.85), (x - 0.98, 0.62)], [0.08, 0.04, 0.08])], blend=1.6)
    brain(c, x + 0.6, 3.0, 0.09, 0.065)
    heart(c, x + 0.17, 1.03, 0.24)
    nerve(c, [(x + 0.57, 2.96), (x + 0.5, 2.7), (x + 0.4, 2.2), (x + 0.24, 1.7), (x + 0.12, 1.36), (x + 0.16, 1.23),
              (x + 0.26, 1.33), (x + 0.36, 1.68), (x + 0.5, 2.2), (x + 0.61, 2.74)])
    artery(c, [(x + 0.12, 1.13), (x + 0.12, 1.24), (x + 0.2, 1.31), (x + 0.3, 1.27)])
    voice(c, x + 0.63, 2.77, 0.045, 0.055)


def pointer(c, p, q):
    c.segment(p, q, color="muted", width=0.7)


@figure("e1-08-laryngeal-nerve", size=(W, H), aspect="equal",
        alt="An embryo, a person and a giraffe. In each a nerve leaves the brain, passes behind the same artery near the"
            " heart, and reaches the voice box. The way is short in the embryo and runs the whole neck down and up again"
            " in the giraffe.")
def laryngeal_nerve(c):
    c.view(0, W, -0.2, H - 0.2)
    embryo(c)
    person(c)
    giraffe(c)
    for x, word in ((0.9, "early embryo"), (2.42, "person"), (3.72, "giraffe")):
        c.text((x, -0.16), "\\strut " + word, pos="above", gap=0)
    # each part has its name once, where there is room
    for p, q, word, pos in (((2.6, 2.86), (3.0, 3.2), "brain", "right"), ((2.55, 2.2), (2.98, 2.3), "voice box", "right"),
                            ((2.68, 1.6), (3.0, 1.85), "artery", "right"), ((2.35, 1.2), (1.9, 1.0), "heart", "left"),
                            ((4.42, 2.6), (4.02, 2.74), "nerve", "left")):
        pointer(c, p, q)
        c.text(q, word, pos=pos)
    not_to_scale(c, (4.85, 0.95))
