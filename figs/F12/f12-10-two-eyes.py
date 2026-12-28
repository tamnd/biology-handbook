"""F12, Chapter 10, fig:f12-10-two-eyes (01-two-lamps-in-the-doorway.md). The eye of a cat and of a person in section, and their pupils."""

import numpy as np

from _f12_10 import DARK, MID, SEA, closed, head, lead, line, oval, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.45
R = 0.74


def arc(x, y, r, a, b, n=40):
    return [(x + r * np.cos(t), y + r * np.sin(t)) for t in np.radians(np.linspace(a, b, n))]


def eye(c, x, y, front, bulge, hole, lens, mirror):
    """An eye that looks to the left. front: half the height of the clear window; bulge: how far it stands out; hole: half of the pupil."""
    a0 = 180 - np.degrees(np.arcsin(front / R))
    xf = x + R * np.cos(np.radians(a0))
    wall = arc(x, y, R, a0, -a0, 80)
    window = [(xf - bulge * np.cos(t), y + front * np.sin(t)) for t in np.linspace(-np.pi / 2, np.pi / 2, 30)]
    c.polygon(wall + window, fill=SEA, color="ink", width=1.4)
    # the layers at the back
    c.path(arc(x, y, R - 0.055, 112, -112, 70), color=MID, width=3.4)
    c.path(arc(x, y, R - 0.005, 112, -112, 70), color="accent" if mirror else DARK, width=4.6)
    # the iris and the lens
    for m in (1, -1):
        c.path([(xf - 0.01, y + m * front), (xf + 0.03, y + m * hole)], color="ink", width=4.0)
    c.polygon(oval(xf + 0.06 + lens[0], y, *lens), fill="white", color="ink", width=1.0)
    return xf


@figure("f12-10-two-eyes", size=(W, H), aspect="equal",
        alt="Two eyes cut from front to back, side by side. Left, the eye of a cat: a large curved window at the front, a wide pupil, a large round lens, and behind the retina a coloured layer, the "
            "mirror. A ray goes in, meets the mirror and comes back out. Right, the eye of a person: a smaller window, a small pupil, a flat lens, and no mirror; the ray ends in a dark layer. Below, "
            "two pupils of a cat, a slit and a wide circle, and two pupils of a person, a small and a middle-sized circle.")
def two_eyes(c):
    c.view(0, W, 0, H)
    y = 2.22
    for x, name in ((1.42, "a cat"), (4.08, "a person")):
        head(c, x, H - 0.13, name)
    x = 1.42
    eye(c, x, y, 0.56, 0.36, 0.36, (0.23, 0.33), True)
    c.arrow((0.12, y + 0.20), (0.62, y + 0.17), color="ink", width=1.5)
    c.path([(0.62, y + 0.17), (x + R - 0.05, y + 0.03)], color="ink", width=1.5)
    c.path([(x + R - 0.05, y + 0.01), (0.62, y - 0.17)], color="accent", width=1.5, dash="dashed")
    c.arrow((0.62, y - 0.17), (0.12, y - 0.20), color="accent", width=1.5)
    x2 = 4.08
    eye(c, x2, y, 0.36, 0.20, 0.13, (0.12, 0.26), False)
    c.arrow((2.86, y + 0.10), (3.38, y + 0.085), color="ink", width=1.5)
    c.path([(3.38, y + 0.085), (x2 + R - 0.05, y + 0.01)], color="ink", width=1.5)
    # the labels
    say(c, 0.42, 1.36, "pupil")
    lead(c, (0.60, 1.46), (0.90, y - 0.22))
    say(c, 1.30, 1.28, "lens")
    lead(c, (1.30, 1.38), (1.24, y - 0.24))
    say(c, 2.42, 1.36, "mirror")
    lead(c, (2.36, 1.47), (x + R * np.cos(np.radians(-38)), y + R * np.sin(np.radians(-38))))
    say(c, 2.62, 2.98, "retina")
    lead(c, (2.32, 2.94), (x + (R - 0.055) * np.cos(np.radians(42)), y + (R - 0.055) * np.sin(np.radians(42))))
    lead(c, (2.95, 2.94), (x2 + (R - 0.055) * np.cos(np.radians(84)), y + (R - 0.055) * np.sin(np.radians(84))))
    say(c, 4.62, 1.28, "a dark layer")
    lead(c, (4.62, 1.38), (x2 + R * np.cos(np.radians(-55)), y + R * np.sin(np.radians(-55))))
    # the pupils
    yp = 0.66
    for x0, slit, dim in ((0.80, (0.035, 0.27), (0.27, 0.27)), (3.46, (0.07, 0.07), (0.15, 0.15))):
        cat = x0 < 2
        for x, half, name in ((x0, slit, "bright"), (x0 + 1.24, dim, "dim")):
            r = 0.33 if cat else 0.20
            if not cat:
                c.polygon(closed((x - 0.40, yp), (x - 0.18, yp + 0.20), (x + 0.12, yp + 0.21), (x + 0.40, yp), (x + 0.12, yp - 0.19), (x - 0.18, yp - 0.18)), fill="white", color="ink", width=0.9)
            else:
                c.polygon(closed((x - 0.42, yp - 0.06), (x - 0.24, yp + 0.27), (x + 0.12, yp + 0.35), (x + 0.42, yp + 0.08), (x + 0.24, yp - 0.27), (x - 0.12, yp - 0.34)), fill="white", color="ink", width=0.9)
            c.polygon(oval(x, yp, r), fill=tint("#8FA83A", 0.35) if cat else tint("#8A6A48", 0.35), color="ink", width=0.9)
            c.polygon(oval(x, yp, *half), fill="ink", color=None)
            say(c, x, 0.13, name)
