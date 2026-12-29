"""B1, Chapter 1, fig:b1-01-powers-of-ten (section 2). Six fields, each ten times narrower than the one before. Each thing is drawn at its true size
for the scale bar of its field. Sizes: salt 0.2 to 0.6 mm, Paramecium caudatum 200 by 40 um, yeast 4 to 6 um, Escherichia coli 3.0 by 1.3 um,
tobacco mosaic virus 300 by 18 nm, ribosome 25 nm."""

import numpy as np

from _b1_01 import FAINT, GREY, PALE, SHADE, bar, hairs, oval, ribosome, rod, salt, say, slipper, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
X, Y = 5.0, 4.15           # the field in units of its scale bar


def frame(c):
    c.path([(0, 0), (X, 0), (X, Y), (0, Y)], closed=True, color="ink", width=0.9)


def zoom(c, x, y):
    """The place of the next field, true to scale."""
    c.path([(x, y), (x + X / 10, y), (x + X / 10, y + Y / 10), (x, y + Y / 10)], closed=True, color="accent", width=1.1)


@figure("b1-01-powers-of-ten", size=(W, H), aspect="equal", panels=6, cols=3,
        alt="Six square fields, each ten times narrower than the last, with a scale bar in each. Field a, bar one millimetre: twelve grains of salt lie "
            "scattered. Field b, bar one hundred micrometres: one grain of salt and a slipper-shaped Paramecium two thirds as long. Field c, bar ten micrometres: the end of the "
            "Paramecium, round yeast cells and small rods. Field d, bar one micrometre: the edge of a yeast cell and one rod of E. coli. Field e, bar one hundred nanometres: the "
            "edge of the E. coli cell, thin rods of the tobacco mosaic virus and small dots, the ribosomes. Field f, bar ten nanometres: an upright piece of a virus rod and "
            "one ribosome. A small red frame in each field marks the size of the next.")
def powers(*panels):
    a, b, k, d, e, f = panels
    for c in panels:
        c.view(-0.06, X + 0.06, -0.06, Y + 0.06)
        frame(c)

    # (a) one unit is 1 mm
    rs = np.random.RandomState(4)
    spots = [(0.7, 3.4), (1.5, 2.9), (2.3, 3.5), (3.2, 3.1), (4.2, 3.5), (0.9, 2.1), (1.9, 2.0), (2.75, 2.35), (3.8, 2.25), (4.5, 2.7), (1.4, 1.35), (3.2, 1.45)]
    for (x, y), s in zip(spots, (0.3, 0.45, 0.35, 0.3, 0.5, 0.4, 0.55, 0.3, 0.4, 0.3, 0.35, 0.45), strict=True):
        salt(a, x, y, s, rs.uniform(-35, 35), width=0.7)
    zoom(a, 2.52, 2.13)
    bar(a, 3.0, 0.42, 1.0, r"1~mm", gap=0.05)
    a.caption = "salt"

    # (b) one unit is 100 um
    salt(b, 1.68, 2.42, 2.9, width=1.0)
    out, groove = slipper(4.2, 2.75, 2.0, 0.40, 78)
    hairs(b, out, 0.09, 3)
    b.polygon(out, fill=SHADE, color="ink", width=0.9)
    b.spline(groove, color="ink", width=0.7)
    zoom(b, 3.83, 1.72)
    bar(b, 3.65, 0.32, 1.0, r"100~µm", gap=0.05)
    b.caption = r"salt, \textit{Paramecium}"

    # (c) one unit is 10 um: the rear end of the Paramecium comes in from above
    t = np.linspace(0, 1, 30)
    edge = np.vstack([np.stack([0.9 - 1.05 * t ** 0.55, 2.35 + 1.8 * t], axis=1)[::-1], np.stack([0.9 + 1.5 * t ** 0.6, 2.35 + 1.8 * t], axis=1)[1:]])
    clip = [(0, 0), (X, 0), (X, Y), (0, Y)]
    end = np.array([(max(0.0, x), min(Y, y)) for x, y in edge])
    k.polygon(np.vstack([end, [(0, Y)]]), fill=SHADE, color=None)
    keep = [p for p in edge if p[0] > 0 and p[1] < Y]
    k.path(keep, color="ink", width=0.9)
    nr = sh.normals(np.array(keep))
    for p, q in list(zip(keep, nr, strict=True))[2:-1:2]:
        k.spline([p, p + 0.45 * q + (0.08, 0), p + 0.95 * q + (0.02, 0.1)], color="ink", width=0.5, clip=clip)
    for x, y, r in ((3.2, 3.05, 0.25), (4.1, 3.35, 0.2), (3.75, 2.35, 0.3), (2.62, 1.86, 0.22), (4.45, 1.75, 0.2), (0.75, 0.85, 0.28)):
        k.polygon(oval(x, y, r, r * 0.92), fill=PALE, color="ink", width=0.9)
    k.polygon(oval(3.75 + 0.38, 2.35 + 0.19, 0.15), fill=PALE, color="ink", width=0.9)
    for x, y, g in ((1.6, 1.5, 20), (1.95, 0.75, -50), (3.05, 1.72, 35), (4.6, 2.75, 10), (0.6, 1.75, -20), (2.3, 0.95, 35)):
        k.polygon(rod(x, y, 0.30, 0.13, g), fill=GREY, color="ink", width=0.5)
    zoom(k, 2.72, 1.52)
    bar(k, 3.0, 0.42, 1.0, r"10~µm", gap=0.05)
    k.caption = "yeast, and small rods"

    # (d) one unit is 1 um
    g = np.radians(np.linspace(-60, 62, 50))
    big = np.stack([-1.65 + 2.5 * np.cos(g), 2.4 + 2.3 * np.sin(g)], axis=1)
    big = big[(big[:, 0] > 0) & (big[:, 1] < Y) & (big[:, 1] > 0)]
    d.polygon(np.vstack([[(0, big[0, 1])], big, [(0, big[-1, 1])]]), fill=PALE, color=None)
    d.path(big, color="ink", width=0.9)
    d.polygon(rod(2.95, 2.35, 3.0, 1.3, 28), fill=tint("ink", 0.62), color="ink", width=1.0)
    for x, y, g0 in ((1.6, 3.55, 30), (2.2, 0.55, -10), (4.45, 1.55, 70), (1.25, 0.95, 60)):
        d.path(sh.place([(-0.15, 0), (0.15, 0)], (x, y), g0), color="ink", width=0.7)
    zoom(d, 4.02, 2.55)
    bar(d, 3.2, 0.42, 1.0, r"1~µm", gap=0.05)
    d.caption = r"\textit{E. coli}"

    # (e) one unit is 100 nm: the edge of the cell is a circle of 650 nm radius
    g = np.radians(np.linspace(-40, 40, 60))
    big = np.stack([-5.4 + 6.5 * np.cos(g), 2.3 + 6.5 * np.sin(g)], axis=1)
    big = big[(big[:, 0] > 0) & (big[:, 1] < Y) & (big[:, 1] > 0)]
    e.polygon(np.vstack([[(0, 0)], [(big[0, 0], 0)], big, [(big[-1, 0], Y)], [(0, Y)]]), fill=tint("ink", 0.62), color=None)
    e.path(np.vstack([[(big[0, 0], 0)], big, [(big[-1, 0], Y)]]), color="ink", width=0.9)
    for x, y in ((0.35, 0.7), (0.55, 1.5), (0.3, 2.2), (0.7, 2.55), (0.4, 3.1), (0.45, 3.75), (0.2, 1.1)):
        ribosome(e, x, y, 0.25, 30 * x * 10, fill="white", width=0.5)
    for x, y, g0 in ((3.0, 3.55, 8), (2.05, 1.85, 80), (3.45, 2.2, 38)):
        e.polygon(sh.place([(-1.5, -0.09), (1.5, -0.09), (1.5, 0.09), (-1.5, 0.09)], (x, y), g0),
                  fill=SHADE, color="ink", width=0.7)
    ribosome(e, 2.36, 3.06, 0.25, 8, fill=GREY, width=0.5)
    zoom(e, 1.98, 2.9)
    bar(e, 3.35, 0.42, 1.0, r"100~nm", gap=0.05)
    e.caption = "a virus of tobacco"

    # (f) one unit is 10 nm
    x0, x1 = 0.32, 2.12
    f.polygon([(x0, 0), (x1, 0), (x1, Y), (x0, Y)], fill=SHADE, color=None)
    for i in range(18):          # one turn of the row of proteins every 2.3 nm
        u = 0.10 + 0.23 * i
        f.spline([(x0, u), ((x0 + x1) / 2, u - 0.09), (x1, u + 0.06)], color="ink", width=0.5)
    for u in (x0, x1):
        f.path([(u, 0), (u, Y)], color="ink", width=0.9)
    ribosome(f, 3.62, 2.68, 2.5, 8, fill=GREY, width=1.0)
    bar(f, 3.5, 0.42, 1.0, r"10~nm", gap=0.05)
    f.caption = "a virus, a ribosome"
