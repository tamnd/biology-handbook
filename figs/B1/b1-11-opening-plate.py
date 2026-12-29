"""B1, Chapter 11, fig:b1-11-opening-plate (index.md). A garden after rain, cut open at the front, with seven places for bacteria."""

import math

import numpy as np

from _b1_11 import BROWN, GREEN, GREY, PALE, SHADE, SOIL, WATER, number, oval, w
from bhb.figlib import figure, tint
from bhb.figlib import bio
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
G = 1.40                    # the line of the ground


@figure("b1-11-opening-plate", size=(W, H), aspect="equal",
        alt="A garden after rain, seen from the side and cut open at the front. Seven numbered places: 1 a flat stone with wrinkled jelly on it, 2 dark soil with fine white threads, 3 a pond with small floating ferns"
            ", 4 mud at the bottom of the pond, 5 a rotting log, 6 a table with a bowl of yoghurt, 7 a person who stands beside the table, with the number on the belly. Rain clouds move away at the top left.")
def plate(c):
    c.view(0, W, 0, H)
    rs = np.random.RandomState(4)
    # sky and cloud
    cloud = sh.spline([(0.10, 2.86), (0.24, 3.10), (0.52, 3.12), (0.72, 3.34), (1.08, 3.32), (1.26, 3.14), (1.56, 3.12), (1.68, 2.90), (1.40, 2.80), (0.90, 2.82), (0.40, 2.78)], 8, closed=True)
    c.polygon(cloud, fill=PALE, color=SHADE, width=0.8)
    for _ in range(26):
        x, y = rs.uniform(0.20, 1.50), rs.uniform(2.22, 2.70)
        c.path([(x, y), (x - 0.04, y - 0.12)], color=SHADE, width=0.6)
    # the soil with its cut face, and the pond
    soil = [(0, 0), (W, 0), (W, G), (3.74, G), (3.62, G - 0.10), (3.50, 0.72), (3.30, 0.44), (2.36, 0.44), (2.14, 0.72), (2.02, G - 0.10), (1.92, G), (0, G)]
    c.polygon(soil, fill=SOIL, color=None)
    pond = [(2.055, G - 0.16), (2.14, 0.72), (2.36, 0.44), (3.30, 0.44), (3.50, 0.72), (3.595, G - 0.16)]
    c.polygon(pond, fill=WATER, color=None)
    mud = [(2.17, 0.68), (2.36, 0.44), (3.30, 0.44), (3.47, 0.68), (3.10, 0.60), (2.80, 0.66), (2.50, 0.60)]
    c.polygon(mud, fill=BROWN, color=None)
    c.path([(0, G), (1.92, G), (2.02, G - 0.10), (2.14, 0.72), (2.36, 0.44), (3.30, 0.44), (3.50, 0.72), (3.62, G - 0.10), (3.74, G), (W, G)], color="ink", width=1.0)
    c.path([(2.055, G - 0.16), (3.595, G - 0.16)], color="ink", width=0.7)
    # crumbs in the soil
    for _ in range(70):
        x, y = rs.uniform(0.05, W - 0.05), rs.uniform(0.05, G - 0.10)
        if 1.95 < x < 3.68 and y > 0.34:
            continue
        c.polygon(oval(x, y, rs.uniform(0.012, 0.035), rs.uniform(0.010, 0.022), n=10), fill=tint("membrane", 0.35), color=None)
    # white threads
    for k in range(9):
        x, y = rs.uniform(0.35, 1.05), rs.uniform(0.55, 0.95)
        a = rs.uniform(0, 2 * math.pi)
        pts = [(x, y)]
        for _ in range(5):
            a += rs.uniform(-0.6, 0.6)
            pts.append((pts[-1][0] + 0.13 * math.cos(a), pts[-1][1] + 0.13 * math.sin(a)))
            if pts[-1][1] > G - 0.12:
                break
        c.spline(pts, color="white", width=1.0, cap="round")
    # the stone with jelly
    c.polygon(sh.spline([(0.12, G - 0.02), (0.16, G + 0.12), (0.45, G + 0.17), (0.85, G + 0.13), (0.92, G - 0.02)], 8, closed=True), fill=GREY, color="ink", width=0.9)
    jelly = sh.spline([(0.26, G + 0.13), (0.24, G + 0.24), (0.33, G + 0.28), (0.38, G + 0.23), (0.44, G + 0.32), (0.53, G + 0.31), (0.56, G + 0.23), (0.64, G + 0.29), (0.72, G + 0.24), (0.70, G + 0.13)], 8, closed=True)
    c.polygon(jelly, fill=tint("wall", 0.25), color="ink", width=0.8)
    # the log
    c.polygon([(1.14, G), (1.74, G), (1.74, G + 0.30), (1.14, G + 0.30)], fill=BROWN, color="ink", width=0.9)
    c.polygon(oval(1.74, G + 0.15, 0.075, 0.15), fill=PALE, color="ink", width=0.9)
    c.polygon(oval(1.74, G + 0.15, 0.04, 0.085), fill=None, color="ink", width=0.6)
    for y, a, b in ((G + 0.22, 1.18, 1.50), (G + 0.13, 1.28, 1.64), (G + 0.06, 1.16, 1.44)):
        c.path([(a, y), (b, y + 0.01)], color="ink", width=0.6)
    for x, y in ((1.22, G + 0.32), (1.31, G + 0.325), (1.44, G + 0.32), (1.52, G + 0.325)):
        c.polygon(oval(x, y, 0.026, 0.026, n=16), fill="accent", color="ink", width=0.5)
    # the ferns on the pond
    for x in (2.22, 2.42, 2.66, 2.98, 3.17, 3.42):
        for d in (-0.055, 0, 0.055):
            c.polygon(oval(x + d, G - 0.145 + 0.016 * (d == 0), 0.038, 0.024, n=16), fill=GREEN, color="ink", width=0.5)
        c.path([(x, G - 0.17), (x - 0.01, G - 0.27)], color="ink", width=0.5)
    # the table and the bowl
    c.polygon([(3.80, G + 0.66), (4.52, G + 0.66), (4.52, G + 0.72), (3.80, G + 0.72)], fill=SHADE, color="ink", width=0.8)
    for x in (3.87, 4.41):
        c.polygon([(x, G), (x + 0.045, G), (x + 0.045, G + 0.66), (x, G + 0.66)], fill=SHADE, color="ink", width=0.7)
    t = np.linspace(math.pi, 2 * math.pi, 24)
    bowl = np.stack([4.12 + 0.19 * np.cos(t), G + 0.90 + 0.17 * np.sin(t)], axis=1)
    c.polygon(bowl, fill="white", color="ink", width=0.9)
    c.polygon(oval(4.12, G + 0.90, 0.19, 0.045), fill=PALE, color="ink", width=0.8)
    c.path([(4.20, G + 0.91), (4.37, G + 1.08)], color="ink", width=1.3)
    # the person
    bio.person(c, (4.93, G), long=1.62)
    # grass
    for x in (0.98, 1.05, 1.86, 3.76, 5.24):
        for d in (-0.03, 0, 0.035):
            c.path([(x, G), (x + d, G + 0.12)], color="ink", width=0.7)
    for x, y, n in ((0.50, G + 0.46, 1), (0.22, 0.46, 2), (2.82, G + 0.10, 3), (2.82, 0.53, 4), (1.42, G + 0.50, 5), (3.84, G + 0.92, 6), (4.93, G + 0.93, 7)):
        number(c, x, y, n)
