"""Helpers of the figures of F3, Chapter 5, "Left hand, right hand"."""

import math

import numpy as np
from _f3_kit import Mol


def hand(c, at, s=1.0, side=1, color="ink", width=1.3, fill="white"):
    """A hand with the fingers up. The thumb is at the right for side=1 and at the left for side=-1."""
    fingers = [
        ((-0.27, -0.02), (-0.40, 0.33), 0.065),
        ((-0.11, 0.05), (-0.17, 0.52), 0.07),
        ((0.05, 0.05), (0.06, 0.57), 0.072),
        ((0.20, 0.0), (0.28, 0.47), 0.068),
        ((0.24, -0.33), (0.56, 0.02), 0.075),
    ]
    pts = [np.array([-0.21, -0.72]), np.array([-0.3, -0.4])]
    for base, tip, h in fingers:
        base, tip = np.array(base), np.array(tip)
        a = math.atan2(*(tip - base)[::-1])
        n = np.array([-math.sin(a), math.cos(a)])
        pts += [
            base + h * n,
            *[tip + h * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(a + math.pi / 2, a - math.pi / 2, 9)],
            base - h * n,
        ]
    pts += [np.array([0.2, -0.5]), np.array([0.17, -0.72])]
    c.path([np.asarray(at) + s * p * (side, 1) for p in pts], color=color, width=width, fill=fill)


def carvone(c, at, flip=False, b=0.4, **kw):
    """Carvone: the R form, which smells of spearmint, or its mirror image."""
    return Mol(
        c,
        at,
        "C1 0,1; O C1 90 =; C2 C1 -30; C7 C2 30; C3 C2 -90 =; C4 C3 -150; C5 C4 150; C6 C5 90; C8 C5 -150 >;"
        "C9 C8 -90 =; C10 C8 150",
        "C6-C1",
        b=b,
        flip=flip,
        **kw,
    )


def mirror(c, x, y0, y1, words=True):
    """The dashed line of a mirror, with its name on top."""
    c.segment((x, y0), (x, y1), color="muted", width=1.2, dash="dashed")
    if words:
        c.text((x, y1 + 0.02), "mirror", pos="above", color="muted")


def centre(m, *names, r=2.8):
    """A red dot on each stereocentre."""
    for n in names:
        m.c.point(m[n], color="accent", r=r)
