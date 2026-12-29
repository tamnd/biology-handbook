"""A2, Chapter 4, fig:a2-04-hales (section 5). The two marks of Stephen Hales on the leg bone of a chick. One unit of the drawing is one inch of the bone."""

import numpy as np

from _a2_04 import BONE, SHADE, long_bone, say, w
from bhb.figlib import figure

W, H = w(1), 3.2




def clip(p, y, m):
    out = []
    for a, b in zip(p, np.roll(p, -1, axis=0), strict=True):
        ia, ib = m * (a[1] - y) >= 0, m * (b[1] - y) >= 0
        if ia:
            out.append(a)
        if ia != ib:
            out.append(a + (b - a) * (y - a[1]) / (b[1] - a[1]))
    return np.array(out)


def bone(c, long, holes, new=None):
    p = long_bone(0, 0, long, 0.13, 0.30)
    c.polygon(p, fill=BONE, color=None)
    if new:
        c.polygon(clip(p, new[0], -1), fill=SHADE, color=None)
        c.polygon(clip(p, long - new[1], 1), fill=SHADE, color=None)
    c.polygon(p, color="ink", width=1.0)
    for y in holes:
        c.circle((0, y), 0.045, fill="ink", color=None)


def gap(c, y0, y1, words):
    x = 0.34
    c.path([(x, y0), (x + 0.10, y0), (x + 0.10, y1), (x, y1)], color="ink", width=0.7)
    say(c, x + 0.12, (y0 + y1) / 2, words, pos="right")


@figure("a2-04-hales", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three drawings of a leg bone of a chick, side by side above a scale in inches. Panel a: the bone at the start, two inches long, with two holes in the "
            "middle half an inch apart. Panel b: what stretching would give, a bone of three inches with the holes three quarters of an inch apart. Panel c: what "
            "was found, a bone of three inches with the holes half an inch apart, and with more of the new bone, in colour, at the upper end than at the lower end.")
def hales(a, b, d):
    for c in (a, b, d):
        c.view(-0.86, 1.16, 0, 3.0)
        c.segment((-0.62, 0), (-0.62, 3.0), width=0.6)
        for y in np.arange(0, 3.01, 0.5):
            c.segment((-0.62, y), (-0.68 if y % 1 else -0.74, y), width=0.6)
    for y in range(4):
        say(a, -0.76, max(0.06, min(2.94, y)), str(y), pos="left")
    bone(a, 2.0, (0.75, 1.25))
    gap(a, 0.75, 1.25, "0.5 inch")
    a.caption = "at the start"
    bone(b, 3.0, (1.125, 1.875))
    gap(b, 1.125, 1.875, "0.75 inch")
    b.caption = "if it stretched"
    bone(d, 3.0, (1.12, 1.62), new=(0.37, 0.63))
    gap(d, 1.12, 1.62, "0.5 inch")
    say(d, 0.36, 2.72, "new", pos="right")
    say(d, 0.36, 0.20, "new", pos="right")
    d.caption = "what Hales found"
