"""B1, Chapter 1, fig:b1-01-six-ways (section 5). One rod-shaped cell that is about to divide, as six ways of making contrast show it. A drawing at one scale:
the cell is 3.6 by 1.1 um. The ribosomes of the last field are drawn 1.6 times too large and far too few."""

import math

import numpy as np

from _b1_01 import GREY, PALE, bar, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6
L, D, G, P = 3.6, 1.1, 24, 0.20
R = 2.15


def ring(c, fill):
    c.circle((0, 0), R, fill=fill, color="ink", width=0.9)


@figure("b1-01-six-ways", size=(W, H), aspect="equal", panels=6, cols=3,
        alt="Six round fields with the same rod-shaped cell, which has a slight waist. Field a: a hardly visible outline on white. Field b: a dark cell with a pale rim on "
            "grey. Field c: a solid red cell on white. Field d: a white cell on a dark ground. Field e: a black ground, a faint outline of the cell and one bright "
            "band across its waist. Field f: the cell cut open, with a double line round it, many dots and a pale patch with threads on each side of the waist.")
def six(*panels):
    names = ("no dye", "phase contrast", "simple stain", "negative stain", "fluorescence", "electrons, thin section")
    cell = rod(0, 0, L, D, G, P)
    for c, words in zip(panels, names, strict=True):
        c.view(-2.75, 2.75, -2.2, 2.2)
        c.caption = words
    a, b, s, n, f, e = panels
    ring(a, "white")
    a.polygon(cell, fill="white", color=tint("ink", 0.72), width=0.7)
    ring(b, tint("ink", 0.62))
    b.polygon(rod(0, 0, L + 0.30, D + 0.30, G, P * 0.7), fill=tint("ink", 0.84), color=None)
    b.polygon(cell, fill=tint("ink", 0.12), color=None)
    ring(s, "white")
    s.polygon(cell, fill="accent", color="accent", width=0.5)
    ring(n, tint("ink", 0.25))
    n.polygon(cell, fill="white", color=None)
    ring(f, "ink")
    f.polygon(cell, fill="ink", color=tint("ink", 0.45), width=0.7)
    for wide, tone in ((0.34, 0.45), (0.17, 0.80)):
        f.polygon(rod(0, 0, 0.84 + wide, wide, G + 90), fill=tint("accent", tone), color=None)
    ring(e, "white")
    e.polygon(cell, fill=PALE, color="ink", width=0.9)
    e.polygon(rod(0, 0, L - 0.14, D - 0.14, G, P), fill=tint("ink", 0.80), color="ink", width=0.6)
    rs = np.random.RandomState(7)
    blobs = [(-0.82, 0.0), (0.82, 0.0)]
    pts = []
    while len(pts) < 230:
        u, v = rs.uniform(-1.68, 1.68), rs.uniform(-0.44, 0.44)
        if abs(u) > 1.24 and math.hypot(abs(u) - 1.24, v) > 0.42:
            continue
        if abs(u) < 0.25 and abs(v) > 0.32:
            continue
        if any(((u - x) / 0.52) ** 2 + ((v - y) / 0.27) ** 2 < 1 for x, y in blobs):
            continue
        if any(math.hypot(u - x, v - y) < 0.062 for x, y in pts):
            if rs.uniform() > 0.02:
                continue
        pts.append((u, v))
    for x, y in blobs:
        e.polygon(sh.place(sh.blob(0.52, 0.27, 0.14, rs, n=48), sh.place([(x, y)], (0, 0), G)[0], G), fill="white", color=None)
        t = np.linspace(0, 1, 26)
        th = np.stack([x + 0.40 * np.cos(9 * t * 2 * math.pi / 3) * (0.35 + 0.6 * t), y + 0.20 * np.sin(13 * t * 2 * math.pi / 3 + 0.4) * (0.4 + 0.6 * t)], axis=1)
        e.spline(sh.place(th, (0, 0), G), color="ink", width=0.4)
    e.stipple(sh.place(pts, (0, 0), G), 0.042, color="ink", layer=2)
    bar(a, 0.15, -1.52, 1.0, "1~µm", gap=0.05)
