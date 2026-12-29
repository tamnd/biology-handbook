"""E4, Chapter 2, fig:e4-02-seal-falls-apart (01-a-seal-on-the-tide-line.md). Four stages of a seal that drifts in the sea,
after the account of W. Schaefer (schafer1972) as told in snyder2026. The dashed bones have no source for their place."""

import numpy as np

from _e4_02 import CLAY, LAST, SEA, SKIN, bone, box, curve, jaw, layers, put, say, seal, skull, w
from bhb.figlib import figure

W, H = w(1), 3.5
PW, PH = 2.55, 1.3


def scene(c, x, y):
    box(c, x, y, x + PW, y + 1.0, SEA)
    layers(c, x, x + PW, [y + 0.13], [CLAY], y, wave=0.01)
    xs = np.linspace(x, x + PW, 80)
    c.path(np.stack([xs, y + 1.0 + 0.012 * np.sin(9 * (xs - x))], 1), color="water", width=1.1)


def sack(c, x, y, s, open_ends=False):
    """The loose skin of the seal; with open ends the bones inside show."""
    q = lambda pts: put(pts, x, y, s)  # noqa: E731
    if not open_ends:
        c.polygon(q(curve([(0.0, 0.0), (0.04, 0.07), (0.12, 0.05), (0.2, 0.09), (0.32, 0.12), (0.45, 0.09), (0.6, 0.12), (0.75, 0.06), (0.9, 0.05), (1.0, 0.03), (0.98, -0.04), (0.88, -0.08), (0.78, -0.16), (0.62, -0.13),
                           (0.5, -0.2), (0.36, -0.15), (0.24, -0.17), (0.14, -0.08), (0.05, -0.06)], closed=True)), fill=SKIN, color="ink", width=0.9)
        for a in ([(0.2, 0.03), (0.3, -0.04), (0.28, -0.1)], [(0.45, 0.05), (0.52, -0.05), (0.5, -0.13)], [(0.7, 0.04), (0.74, -0.04), (0.72, -0.1)]):
            c.spline(q(a), color="ink", width=0.5)
        return
    c.polygon(q([(0.14, 0.1), (0.22, 0.13), (0.4, 0.12), (0.6, 0.13), (0.78, 0.1), (0.88, 0.09), (0.84, 0.04), (0.9, 0.0), (0.83, -0.05), (0.88, -0.1), (0.74, -0.15), (0.55, -0.18), (0.36, -0.17), (0.2, -0.13), (0.13, -0.1),
                 (0.18, -0.05), (0.11, 0.0), (0.18, 0.05)]), fill=SKIN, color="ink", width=0.9)
    for k in range(13):
        u = 0.2 + 0.05 * k
        c.polygon(q(sh_box(u, 0.055 + 0.008 * np.sin(k), 0.02, 0.018)), fill=LAST, color="ink", width=0.4)
    for k in range(8):
        u = 0.27 + 0.04 * k
        c.spline(q([(u, 0.04), (u + 0.035, -0.03), (u + 0.015, -0.1)]), color="accent", width=1.1)
    c.polygon(q([(0.2, 0.03), (0.27, 0.0), (0.24, -0.1), (0.18, -0.06)]), fill=LAST, color="ink", width=0.5)
    c.polygon(q(curve([(0.72, 0.03), (0.8, 0.02), (0.82, -0.03), (0.74, -0.03)], closed=True)), fill=LAST, color="ink", width=0.5)
    bone(c, q([(0.75, -0.03)])[0], q([(0.7, -0.11)])[0], 0.035 * s, width=0.5)


def sh_box(u, v, a, b):
    return [(u - a, v - b), (u + a, v - b), (u + a, v + b), (u - a, v + b)]


@figure("e4-02-seal-falls-apart", size=(W, H), aspect="equal",
        alt="Four pictures of a dead seal that floats above the sea floor. Picture a: the whole seal. "
            "Picture b, day 36: its lower jaw lies on the sea floor. Picture c, day 41: the body is a "
            "loose, wrinkled sack. Picture d, day 48: the sack is open at both ends and shows bones; "
            "on the sea floor lie the jaw and, with dashed lines, a skull.")
def falls(c):
    c.view(0, W, 0, H)
    X = (0.05, 2.7)
    Y = (2.02, 0.28)
    for k, t in enumerate(("(a)~at the start: whole", "(b)~day 36: the jaw has gone", "(c)~day 41: a loose sack", "(d)~day 48: open at both ends")):
        x, y = X[k % 2], Y[k // 2]
        scene(c, x, y)
        say(c, x + PW / 2, y - 0.14, t)
        if k == 0:
            seal(c, x + 0.45, y + 0.94, 1.6)
        elif k == 1:
            seal(c, x + 0.45, y + 0.94, 1.6, jawless=True)
        elif k == 2:
            sack(c, x + 0.5, y + 0.95, 1.5)
        else:
            sack(c, x + 0.4, y + 0.95, 1.65, open_ends=True)
        if k:
            jaw(c, x + 0.3 + (0.0, 0.0, 0.12, 0.2)[k], y + 0.145, 0.32, 3)
        if k == 3:
            skull(c, x + 1.55, y + 0.16, 0.34, -6, dash="dashed", fill=None)
    c.arrow((X[1] + 0.52, Y[0] + 0.78), (X[1] + 0.45, Y[0] + 0.3), color="ink", width=0.9)
