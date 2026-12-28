"""L5, Chapter 3, fig:l5-03-insect-views (04-views-that-decide.md). Four views of a bumblebee."""

import numpy as np

from _l5_03 import CODE, DARK, FAINT, GREY, SHADE, closed, frame, line, oval, put, say, w  # noqa: F401
from _l5_05 import bumblebee, face, fur
from bhb.figlib import figure, tint

W, H = w(1), 1.62
CLEAR = tint("muted", 0.93)


def side(c, q):
    """A bumblebee from the side, its head to the left, the wings laid back and pollen on the hind leg."""
    for pts in ([(-0.16, -0.10), (-0.24, -0.26), (-0.32, -0.36), (-0.39, -0.38)], [(-0.06, -0.13), (-0.08, -0.28), (-0.14, -0.38), (-0.20, -0.40)]):
        line(c, *q(pts), width=1.6)
    rear = closed((0.02, 0.10), (0.16, 0.18), (0.34, 0.13), (0.47, -0.02), (0.48, -0.12), (0.38, -0.18), (0.16, -0.17), (0.02, -0.08), n=8)
    fur(c, q, rear, 0.05, 1)
    c.polygon(q(rear), fill=DARK, color="ink", width=0.8)
    c.polygon(q(closed((0.12, 0.165), (0.20, 0.17), (0.215, -0.165), (0.13, -0.165), n=5)), fill=SHADE, color=None)
    c.polygon(q(closed((0.395, 0.075), (0.46, 0.0), (0.475, -0.10), (0.40, -0.165), (0.37, -0.05), n=5)), fill="white", color=None)
    c.polygon(q(closed((0.03, -0.12), (0.10, -0.24), (0.17, -0.30), (0.20, -0.28), (0.14, -0.17), (0.09, -0.10), n=6)), fill=GREY, color="ink", width=0.9)
    c.polygon(q(closed((0.16, -0.27), (0.24, -0.30), (0.33, -0.40), (0.30, -0.45), (0.21, -0.39), n=6)), fill=tint("accent", 0.45), color="ink", width=1.0)
    line(c, *q([(0.30, -0.43), (0.36, -0.47), (0.42, -0.47)]), width=1.5)
    top = closed((-0.24, 0.02), (-0.20, 0.18), (-0.08, 0.24), (0.04, 0.17), (0.07, 0.02), (0.0, -0.12), (-0.14, -0.13), n=8)
    fur(c, q, top, 0.05, 1)
    c.polygon(q(top), fill=DARK, color="ink", width=0.8)
    c.polygon(q(closed((-0.225, 0.06), (-0.17, 0.195), (-0.09, 0.225), (-0.12, 0.08), n=6)), fill=SHADE, color=None)
    c.polygon(q(closed((-0.05, 0.16), (0.14, 0.34), (0.42, 0.40), (0.54, 0.31), (0.36, 0.20), (0.10, 0.12), n=8)), fill=CLEAR, color="ink", width=0.9)
    line(c, *q([(-0.03, 0.17), (0.18, 0.29), (0.42, 0.34)]), width=0.6)
    line(c, *q([(0.0, 0.15), (0.20, 0.21), (0.40, 0.27)]), width=0.6)
    c.polygon(q(closed((-0.23, 0.09), (-0.33, 0.09), (-0.41, -0.02), (-0.42, -0.16), (-0.36, -0.19), (-0.26, -0.10), (-0.22, -0.02), n=8)), fill=GREY, color="ink", width=0.9)
    c.polygon(q(oval(-0.315, -0.01, 0.035, 0.075, n=24)), fill="ink", color=None)
    c.path(q([(-0.36, 0.05), (-0.45, 0.17), (-0.56, 0.12)]), color="ink", width=1.6)


def wing(c, q):
    """A fore wing with the marks of a bee: a thick front edge, one long cell near it and three small cells behind a dark spot."""
    p = closed((0.0, 0.0), (0.25, 0.10), (0.60, 0.17), (0.86, 0.15), (1.0, 0.02), (0.92, -0.14), (0.66, -0.22), (0.38, -0.17), (0.12, -0.07), n=8)
    c.polygon(q(p), fill=CLEAR, color="ink", width=1.0)
    line(c, *q([(0.0, 0.0), (0.25, 0.09), (0.56, 0.155)]), width=2.0)
    c.polygon(q(closed((0.54, 0.155), (0.60, 0.165), (0.60, 0.135), (0.55, 0.13), n=4)), fill="ink", color="ink", width=0.8)
    v = [[(0.02, -0.01), (0.26, 0.045), (0.50, 0.075), (0.56, 0.14)], [(0.60, 0.145), (0.74, 0.10), (0.86, 0.13)], [(0.50, 0.075), (0.62, 0.05), (0.74, 0.045), (0.80, 0.075), (0.84, 0.13)],
         [(0.04, -0.02), (0.28, -0.03), (0.48, -0.02)], [(0.34, 0.055), (0.36, -0.025)], [(0.48, -0.02), (0.50, 0.075)], [(0.48, -0.02), (0.64, -0.03), (0.74, -0.02), (0.90, -0.04)],
         [(0.60, 0.055), (0.60, -0.03)], [(0.70, 0.045), (0.71, -0.025)], [(0.36, -0.025), (0.42, -0.12), (0.60, -0.13), (0.68, -0.03)], [(0.08, -0.04), (0.26, -0.09), (0.42, -0.12)],
         [(0.60, -0.13), (0.66, -0.20)]]
    for pts in v:
        line(c, *q(pts), width=0.9)


@figure("l5-03-insect-views", size=(W, H), aspect="equal",
        alt="Four frames with a bumblebee. From above: the furry back with its bands and two pairs of wings. From the side: the hind leg and the side of the body. The face: the "
            "head from the front with two long bent feelers and an eye at each side. The wing: one wing spread, with its veins.")
def insect_views(c):
    c.view(0, W, 0, H)
    wide, gap = 1.24, (W - 4 * 1.24 - 0.04) / 3
    y0, y1 = 0.28, H - 0.02
    y = (y0 + y1) / 2
    for i, name in enumerate(("from above", "from the side", "the face", "a wing")):
        x0 = 0.02 + i * (wide + gap)
        frame(c, x0, y0, x0 + wide, y1)
        x = x0 + wide / 2
        say(c, x, 0.12, name)
        if i == 0:
            bumblebee(c, put(x, y, 0.60), "terrestris", 0.8)
        elif i == 1:
            side(c, put(x + 0.03, y + 0.02, 1.02))
        elif i == 2:
            face(c, put(x, y - 0.10, 0.78), "bee", 1.0)
        else:
            wing(c, put(x - 0.52, y - 0.12, 1.05, 12))
