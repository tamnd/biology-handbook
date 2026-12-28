"""L5, Chapter 16, fig:l5-16-stone (03-the-ground-beside-the-path.md). A stone lifted, looked under and put back, and the same
stone left on its back. A cut through the ground, our own drawing, not to scale."""

import numpy as np

from _l5_16 import GREY, SKIN, SOFT, WOOD, cross, lines, tint, tuft, w, woodlouse
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.0
P = W / 4
S = 0.86
STONE = S * sh.spline([(-0.36, 0.02), (-0.30, 0.17), (-0.05, 0.24), (0.22, 0.19), (0.36, 0.04), (0.28, -0.07), (0.0, -0.10), (-0.27, -0.06)], 8, closed=True)
HOLLOW = S * sh.spline([(-0.37, 0.0), (-0.27, -0.065), (0.0, -0.105), (0.28, -0.075), (0.37, 0.0)], 8)


def ground(c, x, g, dx=0.0):
    x0, x1 = x - P / 2 + 0.05, x + P / 2 - 0.05
    c.polygon(np.vstack([[(x0, g - 0.42), (x0, g)], HOLLOW + (x + dx, g), [(x1, g), (x1, g - 0.42)]]), fill=tint(WOOD, 0.62), color=None)
    c.path(np.vstack([[(x0, g)], HOLLOW + (x + dx, g), [(x1, g)]]), color="ink", width=0.9)
    tuft(c, x0 + 0.09, g, 0.2, n=5, key=f"s{x:.1f}")
    if not dx:
        tuft(c, x1 - 0.07, g, 0.17, n=5, key=f"r{x:.1f}")


def stone(c, x, g, angle=0.0, pivot=None, flip=False):
    s = STONE * (1, -1) if flip else STONE
    if pivot is not None:
        s = sh.place(s - pivot, np.array(pivot) + (x, g), angle)
    else:
        s = s + (x, g)
    c.polygon(s, fill=tint("ink", 0.70), color="ink", width=0.9)
    return s


@figure("l5-16-stone", size=(W, H), aspect="equal",
        alt="Four drawings of a stone on the ground, cut from the side. 1, it lies in its own hollow, with two woodlice below. 2,"
            " a hand lifts the far edge, and the woodlice below are free to walk away from the person. 3, the stone lies in its"
            " hollow again as before. 4, crossed out in red: the stone lies on its back beside the hollow, and the hollow is dry"
            " and empty.")
def strip(c):
    c.view(0, W, 0, H)
    g = 1.0
    xs = [P * (k + 0.5) for k in range(4)]
    for k, x in enumerate(xs):
        ground(c, x, g, dx=-0.24 if k == 3 else 0.0)
    lice = [(-0.12, -0.055, 8), (0.10, -0.06, -4)]
    # 1
    stone(c, xs[0], g)
    for a, b, t in lice:
        woodlouse(c, xs[0] + a, g + b - 0.0, 0.11, t, fill="white")
    # 2
    s = stone(c, xs[1], g, angle=38, pivot=(-0.34 * S, 0.0))
    for a, b, t in lice:
        woodlouse(c, xs[1] + a + 0.04, g + b, 0.13, t)
    tip = s[np.argmax(s[:, 0])]
    arm = sh.spline([(xs[1] - 0.52, g + 0.86), (xs[1] - 0.2, g + 0.80), (tip[0] - 0.02, tip[1] + 0.09)], 8)
    c.polygon(sh.tube(arm, np.interp(np.linspace(0, 1, len(arm)), [0, 0.6, 1], [0.13, 0.11, 0.09])), fill=SKIN, color="ink", width=0.7)
    for dx in (0.0, 0.05):
        c.polygon(sh.tube([(tip[0] - 0.06 + dx, tip[1] + 0.09), (tip[0] + 0.02 + dx, tip[1] + 0.05), (tip[0] + 0.015 + dx * 0.6, tip[1] - 0.04)], [0.045, 0.045, 0.035]), fill=SKIN, color="ink", width=0.5)
    # 3
    stone(c, xs[2], g)
    c.path(sh.spline([(xs[2] + 0.30, g + 0.62), (xs[2] + 0.42, g + 0.45), (xs[2] + 0.38, g + 0.22)], 8), color="ink", width=1.0, arrow="->")
    # 4
    s4 = sh.place(STONE * (1, -1), (xs[3] + 0.30, g + 0.205), -3)
    c.polygon(s4, fill=tint("ink", 0.70), color="ink", width=0.9)
    cross(c, xs[3] + 0.28, g + 0.2, 0.33)
    for k, words in enumerate((["1~~The stone in", "its hollow"], ["2~~Lift the far", "edge, ten seconds"], ["3~~Back into the", "same hollow"], ["4~~Not like this:", "on its back"])):
        lines(c, xs[k], 0.40, words, color="accent" if k == 3 else "ink")
