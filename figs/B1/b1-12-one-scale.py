"""B1, Chapter 12, fig:b1-12-one-scale (section 6). Three nested squares: 360 micrometres, 10 micrometres and 500 nanometres wide."""

import numpy as np

from _b1_12 import CODE, WATER, YEAST, bar, barrel, bean, giant_virus, lead, oval, phage, ring_rna, rod, round_diatom, say, slipper, square_cell, w, web, yeast  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.30
S = 1.68
X0 = (0.0, (W - S) / 2, W - S)
Y0 = 0.56
U1, U2, U3 = S / 360, S / 10, S / 500       # inches for a micrometre, a micrometre, a nanometre


def frame(c, x):
    c.polygon([(x, Y0), (x + S, Y0), (x + S, Y0 + S), (x, Y0 + S)], color="ink", width=1.0)


def window(c, x, y, s, x1):
    """The small square with its lower left corner at (x, y) and the lines to the next picture."""
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="accent", width=1.0)
    c.path([(x + s, y + s), (x1, Y0 + S)], color="accent", width=0.7)
    c.path([(x + s, y), (x1, Y0)], color="accent", width=0.7)


def corner(c, vx, vy, x0, y0):
    """The part of the giant virus with its middle at (vx, vy) that lies right of x0 and above y0."""
    um = 1000 * U3
    rs = sh.rng("corner")
    for a in np.radians(np.arange(0.4, 90, 0.85)):
        u = np.array([np.cos(a), np.sin(a)])
        lo = max(0.23 * um, (x0 - vx) / u[0], (y0 - vy) / u[1])
        hi = rs.uniform(0.355, 0.375) * um
        if hi > lo:
            c.path([(vx + lo * u[0], vy + lo * u[1]), (vx + hi * u[0], vy + hi * u[1])], color="accent", width=0.6)
    six = [np.array([vx + 0.25 * um * np.cos(t), vy + 0.25 * um * np.sin(t)]) for t in np.radians([30, 90])]
    p, q = six
    at_x = p + (q - p) * (x0 - p[0]) / (q[0] - p[0])          # where the edge of the coat meets the left side
    at_y = p + (q - p) * (y0 - p[1]) / (q[1] - p[1]) if p[1] < y0 else np.array([p[0], y0])
    pts = [(x0, y0), tuple(at_x), *([tuple(p)] if p[1] >= y0 else []), tuple(at_y)]
    c.polygon(pts, fill=tint("accent", 0.55), color="ink", width=1.0)


@figure("b1-12-one-scale", size=(W, H), aspect="equal",
        alt="Three square pictures from left to right. The first, with a bar of 100 micrometres, shows a slipper animalcule, a barrel-shaped hunter, a round diatom, "
            "a mould thread and some yeast dots. A tiny square in it is opened in the second picture, with a bar of 2 micrometres. It shows a yeast cell, a rod of "
            "Escherichia coli, a green alga of 1 micrometre, a square archaeon and a giant virus. A small square in it is opened in the third picture, with a bar of "
            "100 nanometres. It shows part of a giant virus, a phage T4, a ribosome and a viroid rod.")
def scales(c):
    c.view(0, W, 0, H)
    a, b, d = X0
    corner(c, d - 0.36, Y0 - 0.40, d, Y0)
    for x in (a, b):
        c.polygon([(x, Y0), (x + S, Y0), (x + S, Y0 + S), (x, Y0 + S)], fill=WATER, color=None)

    # the first picture
    slipper(c, a + 0.72, Y0 + 1.18, 250 * U1, angle=8, width=0.7, vacuoles=[((-0.18, -0.045), 0.026, tint("membrane", 0.4))])
    barrel(c, a + 0.34, Y0 + 0.72, 110 * U1, angle=20, width=0.6)
    round_diatom(c, a + 0.84, Y0 + 0.66, 30 * U1, width=0.6)
    web(c, [[(a + 0.10, Y0 + 0.12), (a + 0.35, Y0 + 0.26), (a + 0.62, Y0 + 0.24), (a + 0.88, Y0 + 0.40)], [(a + 0.42, Y0 + 0.27), (a + 0.60, Y0 + 0.12), (a + 0.82, Y0 + 0.10)]], 5 * U1, width=0.4, grain=0.004)
    s1 = 10 * U1
    wx, wy = a + 1.36, Y0 + 0.62
    for x, y in ((0.02, 0.022), (-0.10, 0.09), (0.06, 0.15), (0.10, -0.06), (-0.05, -0.08)):
        c.polygon(oval(wx + x, wy + y, 2.6 * U1), fill=YEAST, color="ink", width=0.4)
    window(c, wx, wy, s1, b)
    # the second picture
    yeast(c, b + 0.52, Y0 + 1.14, 5 * U2, 1, scar=200, width=1.0)
    square_cell(c, b + 1.30, Y0 + 1.19, 2.5 * U2, 10)
    rod(c, b + 0.40, Y0 + 0.36, 2.4 * U2, 0.9 * U2, 15, fill=tint("ink", 0.72), dna=True)
    bean(c, b + 0.88, Y0 + 0.44, 1.0 * U2, width=0.7)
    s2 = 500 / 1000 * U2
    gx, gy = b + 1.32, Y0 + 0.62
    giant_virus(c, gx, gy, U2, hairs=50, width=0.5)
    window(c, gx + 0.36 / U3 / 1000 * U2, gy + 0.40 / U3 / 1000 * U2, s2, d)
    # the third picture
    phage(c, d + 1.18, Y0 + 0.70, U3, 0, width=0.8, leg_width=1.0)
    rs = sh.rng("ribosome")
    c.polygon(sh.blob(14.5 * U3, 11 * U3, 0.08, rs) + (d + 0.38, Y0 + 1.30), fill=tint("rna", 0.45), color="ink", width=0.6)
    c.polygon(sh.blob(11 * U3, 6 * U3, 0.08, rs) + (d + 0.38, Y0 + 1.30 + 13 * U3), fill=tint("rna", 0.70), color="ink", width=0.6)
    ring_rna(c, d + 1.30, Y0 + 0.36, 50 * U3, 0.020, angle=12, width=0.9, rungs=0)
    for x in X0:
        frame(c, x)
    # words
    say(c, a + 0.06, Y0 + 1.52, "slipper", pos="right")
    say(c, a + 1.13, Y0 + 0.92, "yeast")
    say(c, a + 1.26, Y0 + 0.34, "mould")
    say(c, b + 1.64, Y0 + 1.56, "archaeon", pos="left")
    say(c, b + 0.06, Y0 + 0.62, r"\textit{E. coli}", pos="right")
    say(c, b + 0.88, Y0 + 0.22, "alga")
    say(c, b + 1.27, Y0 + 0.36, "virus")
    say(c, d + 0.06, Y0 + 1.52, "ribosome", pos="right")
    say(c, d + 1.64, Y0 + 1.56, "T4", pos="left")
    say(c, d + 1.64, Y0 + 0.16, "viroid", pos="left")
    bar(c, a + S / 2, 0.36, 100 * U1, "100 µm")
    bar(c, b + S / 2, 0.36, 2 * U2, "2 µm")
    bar(c, d + S / 2, 0.36, 100 * U3, "100 nm")
