"""F12, Chapter 13, fig:f12-13-to-scale (section 3). A bacterium and a cold virus at one scale: one inch is one thousandth of a millimetre."""

import numpy as np

from _f12_13 import GREY, SHADE, germ, say, w
from bhb.figlib import figure

W, H = w(1), 2.55
LONG, WIDE = 3.0, 1.0
VIRUS = 0.030
CX, CY = 1.58, 1.42
VX, VY = 2.86, 0.62
BX, BY, BR = 4.42, 1.42, 0.78


def rod(d, n=40):
    """The outline of the rod, d inside its edge."""
    r = WIDE / 2 - d
    s = LONG / 2 - WIDE / 2
    a = np.radians(np.linspace(-90, 90, n))
    right = np.stack([CX + s + r * np.cos(a), CY + r * np.sin(a)], axis=1)
    left = np.stack([CX - s - r * np.cos(a), CY - r * np.sin(a)], axis=1)
    return np.vstack([right, left])


@figure("f12-13-to-scale", size=(W, H), aspect="equal",
        alt="A large rod-shaped bacterium, cut open, with a wall, a tangle of its instructions and many small dots that are its protein machines. Beside its lower edge is a tiny dot, "
            "which is a cold virus at the same scale. A circle shows the virus enlarged: a coat of many small pieces round a coiled strand, and nothing else. A bar gives the length "
            "of one thousandth of a millimetre.")
def scale(c):
    c.view(0, W, 0, H)
    rng = np.random.default_rng(13)
    c.polygon(rod(0), fill=GREY, color="ink", width=1.0)
    c.polygon(rod(0.05), fill="white", color="ink", width=0.7)
    # the tangle of the instructions
    t = np.linspace(0, 2 * np.pi, 900)
    x = CX + 0.78 * np.sin(3 * t) * (0.72 + 0.28 * np.sin(17 * t)) + 0.09 * np.sin(29 * t)
    y = CY + 0.19 * np.sin(8 * t + 0.6) * (0.75 + 0.25 * np.cos(13 * t)) + 0.06 * np.cos(31 * t)
    c.path(np.stack([x, y], axis=1), color="ink", width=0.7)
    # the protein machines keep out of the tangle and off each other
    dots = []
    while len(dots) < 130:
        p = np.array([rng.uniform(CX - 1.42, CX + 1.42), rng.uniform(CY - 0.42, CY + 0.42)])
        s = np.array([np.clip(p[0], CX - 1.0, CX + 1.0), CY])
        if np.hypot(*(p - s)) > 0.40 or np.hypot((p[0] - CX) / 0.92, (p[1] - CY) / 0.29) < 1:
            continue
        if all(np.hypot(*(p - d)) > 0.052 for d in dots):
            dots.append(p)
    for p in dots:
        c.circle(tuple(p), 0.0125, fill="ink", color=None)
    # the virus at the same scale, and its enlargement
    a = np.array([VX, VY])
    b = np.array([BX, BY])
    d = b - a
    e = np.arccos((BR - 0.06) / np.hypot(*d))
    ang = np.arctan2(d[1], d[0]) + np.pi
    for m in (1, -1):
        u = ang + m * e
        n = np.array([np.cos(u), np.sin(u)])
        c.path([a + 0.06 * n, b + BR * n], color="muted", width=0.8)
    c.circle((VX, VY), 0.06, fill="white", color="muted", width=0.8)
    c.circle((VX, VY), VIRUS / 2, fill="accent", color=None)
    c.circle((BX, BY), BR, fill=SHADE, color="muted", width=1.0)
    germ(c, BX, BY, 0.52)
    # names
    say(c, CX, 2.36, r"\textbf{a bacterium}")
    say(c, BX, 2.36, r"\textbf{the virus, enlarged}")
    c.path([(0.42, 0.72), (0.36, 1.02)], color="ink", width=0.7)
    say(c, 0.06, 0.62, "its wall", pos="right")
    c.path([(1.30, 0.72), (1.36, 1.28)], color="ink", width=0.7)
    say(c, 0.92, 0.62, "instructions", pos="right")
    c.path([(2.22, 0.72), (2.32, 1.14)], color="ink", width=0.7)
    say(c, 1.86, 0.62, "machines", pos="right")
    say(c, VX, 0.40, "cold virus")
    say(c, BX, 0.40, "a coat and a message")
    c.segment((0.08, 0.20), (1.08, 0.20), color="ink", width=2.0)
    say(c, 1.16, 0.20, "0.001 mm", pos="right")
