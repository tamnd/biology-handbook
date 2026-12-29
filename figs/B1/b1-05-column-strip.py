"""B1, Chapter 5, fig:b1-05-column-strip (section 1). One jar at four times: oxygen retreats, sulfide rises, the bands appear."""

import numpy as np

from _b1_05 import BLACK, CLEAR, GREEN, MUD, PURPLE, RUST, TOP, WATER, dot, jar, tri, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1) - 0.16, 2.42
PANELS = 4
R = 0.46


PAPER = ((-0.24, 0.22, 20), (0.16, 0.42, -16), (0.24, 0.12, 35), (-0.12, 0.62, -30))


def clear(p):
    """True when the point keeps away from every strip of paper."""
    for u, v, t in PAPER:
        e = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
        d = p - np.array([u, v])
        if np.hypot(*(d - np.clip(d @ e, -0.11, 0.11) * e)) < 0.075:
            return False
    return True


def cloud(rng, n, y0, y1, gap=0.12):
    """n points in the jar between two heights that keep a distance."""
    out = []
    for _ in range(8000):
        p = rng.uniform((-R + 0.09, y0 + 0.05), (R - 0.09, y1 - 0.05))
        if clear(p) and all(np.hypot(*(p - q)) > gap for q in out):
            out.append(p)
        if len(out) == n:
            break
    return out


def paper(c, dark=False):
    for u, v, t in PAPER:
        c.polygon(sh.place([(-0.11, -0.018), (0.11, -0.018), (0.11, 0.018), (-0.11, 0.018)], (u, v), t), fill=tint("ink", 0.72) if dark else "white", color=None)


@figure("b1-05-column-strip", size=(W, H), aspect="equal", panels=PANELS,
        alt="Four small jars in a row. Panel a: brown mud with strips of paper and dots of oxygen all through it. Panel b: oxygen only in the water and the top "
            "layer of the mud. Panel c: the lower half is black, and triangles of sulfide drift up. Panel d: above the black lie a green, a purple and a rust band, "
            "under green water.")
def strip(a, b, d, e):
    rng = np.random.default_rng(3)
    for c in (a, b, d, e):
        c.view(-0.60, 0.60, -0.03, 1.82)
    size = (2 * R, 1.70)
    brown = [(1.36, MUD), (0.17, CLEAR)]
    ys = jar(a, 0, 0, *size, brown)
    paper(a)
    for p in cloud(rng, 24, 0.02, ys[1], 0.155):
        dot(a, *p)
    for x in (-0.28, 0.0, 0.28):
        dot(a, x, (ys[1] + ys[2]) / 2)
    a.caption = "air is stirred in"
    ys = jar(b, 0, 0, *size, brown)
    paper(b)
    for x, y in ((-0.30, -0.10), (-0.08, -0.07), (0.14, -0.12), (0.34, -0.08)):
        dot(b, x, ys[1] + y)
    for x in (-0.28, 0.0, 0.28):
        dot(b, x, (ys[1] + ys[2]) / 2)
    b.caption = "oxygen is used up"
    ys = jar(d, 0, 0, *size, [(0.72, BLACK), (0.64, MUD), (0.17, CLEAR)])
    paper(d, True)
    for p in cloud(rng, 9, 0.02, ys[1], 0.17):
        tri(d, *p, 0.042, fill="white", color=None)
    for x, y in ((-0.30, 0.12), (0.04, 0.10), (0.30, 0.16), (-0.12, 0.30), (0.20, 0.38)):
        tri(d, x, ys[1] + y, 0.042)
    for x, y in ((-0.26, -0.07), (0.06, -0.06), (0.32, -0.08)):
        dot(d, x, ys[2] + y)
    for x in (-0.28, 0.0, 0.28):
        dot(d, x, (ys[2] + ys[3]) / 2)
    d.caption = "sulfide rises"
    jar(e, 0, 0, *size, [(0.62, BLACK), (0.20, GREEN), (0.20, PURPLE), (0.20, RUST), (0.14, TOP), (0.17, WATER)])
    paper(e, True)
    e.caption = "each kind finds its place"
