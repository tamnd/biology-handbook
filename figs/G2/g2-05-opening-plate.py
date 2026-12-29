"""G2, Chapter 5, fig:g2-05-opening-plate. An infected cell, its old ribosomes, and a new message. Not to scale."""

import numpy as np
from _g2_05 import CODE, DNA1, DNA2, RNA, SHADE, inch, pol, ribosome, thread  # noqa: F401
from bhb.figlib import BACK, figure, tint
from bhb.figlib.bio import shape as sh


def phage(c, x, y):
    """A phage of the kind T4 on the wall: head, tail, legs."""
    head = [(x - 0.13, y + 0.62), (x - 0.13, y + 0.42), (x, y + 0.33), (x + 0.13, y + 0.42), (x + 0.13, y + 0.62), (x, y + 0.72)]
    c.path(head, closed=True, fill="white", color="ink", width=1.0)
    c.path([(x - 0.035, y + 0.34), (x - 0.035, y + 0.06), (x + 0.035, y + 0.06), (x + 0.035, y + 0.34)], fill=SHADE, color="ink", width=0.8, closed=True)
    for m in (-1, 1):
        for a in (0.2, 0.12):
            c.path([(x + m * 0.035, y + 0.09), (x + m * a, y + 0.21), (x + m * (a + 0.08), y + 0.0)], color="ink", width=0.7)


@figure(
    "g2-05-opening-plate",
    size=(5.29, 3.3),
    alt=(
        "A long rounded bacterium in pale yellow fills the frame. A phage with a six-sided head, a tail and thin legs stands on its upper wall, and "
        "a double blue thread, the DNA of the phage, runs from its tail into the cell. Eleven grey ribosomes lie in the cell, each made of a large and "
        "a small part. An orange thread, the message, leaves the blue one at a plum body and passes through four of the ribosomes."
    ))
def opening_plate(c):
    inch(c)
    c.rounded_rect(0, 0, 5.25, 3.25, 0.12, fill=tint("muted", 0.93), color="muted", width=0.8, layer=BACK)
    turn = np.linspace(0, 2 * np.pi, 121)
    wall = [(2.625 + 2.375 * np.sign(np.cos(a)) * abs(np.cos(a)) ** 0.42, 1.3 + 1.05 * np.sign(np.sin(a)) * abs(np.sin(a)) ** 0.62) for a in turn[:-1]]
    c.path(wall, closed=True, fill=tint("wall", 0.86), color=tint("wall", 0.2), width=2.4, layer=BACK)
    phage(c, 1.25, 2.35)
    way = sh.resample(sh.spline([(1.25, 2.41), (1.27, 2.2), (1.2, 1.95), (1.42, 1.7), (1.6, 1.5), (1.9, 1.52), (2.2, 1.5), (2.4, 1.3), (2.65, 1.2)]), n=60)
    d = np.gradient(way, axis=0)
    n = np.stack([-d[:, 1], d[:, 0]], axis=1) / np.linalg.norm(d, axis=1)[:, None]
    for s, col in ((0.025, DNA1), (-0.025, DNA2)):
        c.path(list(way + s * n), color=col, width=1.4)
    p = way[39]
    pol(c, p[0], p[1], 0.55)
    line = [p + (0.02, -0.02), p + (0.1, -0.3), (2.1, 0.9), (2.3, 0.82), (2.75, 0.8), (3.2, 0.82), (3.65, 0.8), (4.0, 0.88), (4.15, 0.95)]
    thread(c, line, 2.0)
    for x in (2.32, 2.77, 3.22, 3.67):
        ribosome(c, x, 0.81, 0.95)
    for x, y in ((0.75, 1.35), (1.05, 0.75), (0.8, 1.85), (2.65, 1.85), (3.35, 1.95), (4.15, 1.75), (4.55, 1.25)):
        ribosome(c, x, y, 0.9)
    c.text((1.55, 2.87), "phage", pos="right", gap=0)
    c.text((1.62, 1.86), "its DNA", pos="right", gap=0)
    c.text((3.0, 0.48), "the message", pos="center")
    c.text((3.75, 1.5), "old ribosomes", pos="center")
    c.text((3.3, 2.62), "the bacterium", pos="center")
