"""L5, Chapter 9, fig:l5-09-opening-plate (index.md). A pavement in the morning, from above, with the marks of the night."""

import numpy as np

from _l5_09 import MUD, STONE, cat_print, feather, leaf, nut, pigeon_print, press, put, small_mine, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.25
SOIL = 0.98               # the edge of the soil
JOINT = tint("ink", 0.55)


@figure("l5-09-opening-plate", size=(W, H), aspect="equal",
        alt="A pavement and a strip of bare wet soil from above. On a pale square of concrete runs a row of bird prints with three toes in front and one behind. On the "
            "soil runs a row of small round prints with four toes. On the pavement lie a leaf with a winding pale line, a nutshell with a round hole and a grey feather.")
def opening_plate(c):
    c.view(0, W, 0, H)
    rs = sh.rng("l5-09-plate")
    c.polygon([(0, SOIL), (W, SOIL), (W, H), (0, H)], fill=tint("ink", 0.80), color=None)
    c.polygon([(0, 0), (W, 0), (W, SOIL), (0, SOIL)], fill=MUD, color=None)
    a, b = 1.22, 4.02                               # the pale square of new concrete
    c.polygon([(a, SOIL + 0.12), (b, SOIL + 0.12), (b, H), (a, H)], fill=STONE, color=None)
    for x in (a, b):
        c.segment((x, SOIL + 0.12), (x, H), color=JOINT, width=1.6)
    c.polygon([(0, SOIL), (W, SOIL), (W, SOIL + 0.12), (0, SOIL + 0.12)], fill=tint("ink", 0.70), color=JOINT, width=1.0)
    for _ in range(90):                             # grit in the old slabs and crumbs in the soil
        x, y = rs.uniform(0.05, W - 0.05), rs.uniform(SOIL + 0.2, H - 0.05)
        if not a - 0.05 < x < b + 0.05:
            c.circle((x, y), rs.uniform(0.006, 0.013), color=None, fill=tint("ink", 0.60), n=8)
    for _ in range(80):
        c.polygon(sh.blob(rs.uniform(0.010, 0.028), 0, 0.12, rs, n=10) + np.array([rs.uniform(0.05, W - 0.05), rs.uniform(0.04, SOIL - 0.05)]), fill=tint("membrane", 0.62), color=None)
    # the pigeon walks over the concrete, left and right in turn, toes a little inwards
    p0, p1 = np.array([1.52, 1.44]), np.array([3.62, 2.86])
    way = (p1 - p0) / np.linalg.norm(p1 - p0)
    ang = np.degrees(np.arctan2(way[1], way[0]))
    side = np.array([-way[1], way[0]])
    for k in range(6):
        m = 1 if k % 2 == 0 else -1
        x, y = p0 + (p1 - p0) * k / 5 + side * 0.10 * m
        press(c, pigeon_print(), put(x, y, 0.082, ang - 90 - 12 * m), fill=tint("ink", 0.55), edge=tint("ink", 0.30), light=0.010, width=0.4)
    # the cat goes along the soil, hind foot nearly on front foot
    for k in range(9):
        m = 1 if k % 2 else -1
        press(c, cat_print(), put(0.35 + 0.57 * k, 0.50 + 0.085 * m, 0.082, -90), light=0.010, width=0.4)
    q = put(0.16, 2.62, 0.92, 14)
    leaf(c, q, width=0.9)
    small_mine(c, q)
    nut(c, put(0.58, 1.70, 0.36, 12))
    feather(c, put(4.22, 1.72, 0.98, 62), fill=tint("ink", 0.60))
