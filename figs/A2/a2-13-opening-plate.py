"""A2, Chapter 13, fig:a2-13-opening-plate (index.md). The work table of Beaumont in March 1831, drawn from the words of the book. No picture was used."""

import numpy as np

from _a2_13 import GREY, JUICE, MEAT, PALE, line, oval, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4
WALL = tint("membrane", 0.90)
FLOOR = tint("membrane", 0.50)
WOOD = tint("membrane", 0.62)
DARK = tint("membrane", 0.30)
SKY = tint("water", 0.84)
ICE = tint("water", 0.94)
SHORE = tint("ink", 0.70)
FOOT = 0.46


def tree(c, x, y, angle, long, rs, depth=0):
    a = np.radians(angle)
    q = (x + long * np.cos(a), y + long * np.sin(a))
    c.path([(x, y), q], color=tint("ink", 0.25), width=max(0.5, 1.7 - 0.5 * depth))
    if depth < 3:
        for d in (-1, 1):
            tree(c, q[0], q[1], angle + d * rs.uniform(14, 32), long * rs.uniform(0.60, 0.76), rs, depth + 1)


def meat(c, x, y, s=1.0):
    p = np.array([(-0.10, -0.05), (-0.11, 0.05), (-0.02, 0.09), (0.09, 0.06), (0.12, -0.02), (0.04, -0.08)]) * s
    c.polygon(sh.spline(p + [x, y], 8, closed=True), fill=MEAT, color="ink", width=0.8)
    line(c, (x - 0.05 * s, y + 0.03 * s), (x + 0.02 * s, y + 0.015 * s), (x + 0.07 * s, y + 0.03 * s), color="white", width=0.8)


@figure("a2-13-opening-plate", size=(W, H), aspect="equal",
        alt="A room in winter with a wooden table below a window. Through the window lie a frozen river and bare trees. On the table stand a corked vial with a "
            "dark piece of meat in clear fluid, a thermometer in a glass, an open notebook with a pen, and a small piece of meat on a string. To the right of the "
            "table stands an empty chair with a folded blanket over its back.")
def plate(c):
    c.view(0, W, 0, H)
    rs = sh.rng("a2-13", "tree", 3)
    a, b = 0.02, W - 0.02
    c.polygon([(a, FOOT), (b, FOOT), (b, H - 0.02), (a, H - 0.02)], fill=WALL, color=None)
    for y in np.arange(FOOT + 0.42, H, 0.42):
        c.segment((a, y), (b, y), color=tint("membrane", 0.72), width=0.6)
    c.polygon([(a, 0.02), (b, 0.02), (b, FOOT), (a, FOOT)], fill=FLOOR, color=None)
    for x0, x1 in ((0.7, 0.4), (1.9, 1.75), (3.1, 3.12), (4.3, 4.5)):
        c.segment((x0, FOOT), (x1, 0.02), color=DARK, width=0.6)
    c.segment((a, FOOT), (b, FOOT), color="ink", width=1.0)
    # the window
    x0, x1, y0, y1 = 0.72, 3.18, 1.86, 3.22
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=SKY, color=None)
    hill = sh.spline([(x0, 2.52), (1.3, 2.66), (1.9, 2.55), (2.5, 2.70), (x1, 2.58)], 10)
    c.polygon(np.vstack([[(x0, y0)], hill, [(x1, y0)]]), fill=SHORE, color=None)
    river = np.vstack([sh.spline([(x0, 2.36), (1.4, 2.45), (2.2, 2.41), (x1, 2.47)], 10), sh.spline([(x1, 2.16), (2.3, 2.08), (1.5, 2.14), (x0, 2.06)], 10)])
    c.polygon(river, fill=ICE, color=tint("ink", 0.45), width=0.7)
    for p in ([(1.0, 2.24), (1.35, 2.29), (1.6, 2.22), (1.9, 2.30)], [(1.6, 2.22), (1.72, 2.13)], [(2.3, 2.31), (2.62, 2.24), (2.95, 2.33)]):
        c.path(p, color=tint("ink", 0.55), width=0.6)
    c.polygon(np.vstack([[(x0, y0)], sh.spline([(x0, 2.04), (1.4, 2.10), (2.3, 2.03), (x1, 2.12)], 10), [(x1, y0)]]), fill="white", color=None)
    for x, s in ((0.98, 0.36), (2.36, 0.40), (2.84, 0.32)):
        tree(c, x, 2.04, 90 + rs.uniform(-5, 5), s, rs)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=2.6, closed=True)
    m = (x0 + x1) / 2
    c.segment((m, y0), (m, y1), color="ink", width=1.8)
    c.segment((x0, 2.56), (x1, 2.56), color="ink", width=1.8)
    c.polygon([(x0 - 0.10, y0 - 0.08), (x1 + 0.10, y0 - 0.08), (x1 + 0.10, y0), (x0 - 0.10, y0)], fill=WOOD, color="ink", width=0.9)
    # the table
    t = 1.06
    for x in (0.34, 3.44):
        c.polygon([(x, 0.22), (x + 0.10, 0.22), (x + 0.12, t), (x - 0.02, t)], fill=WOOD, color="ink", width=0.9)
    c.polygon([(0.36, t - 0.20), (3.50, t - 0.20), (3.50, t), (0.36, t)], fill=WOOD, color="ink", width=0.9)
    c.polygon([(0.18, t), (3.70, t), (3.70, t + 0.09), (0.18, t + 0.09)], fill=WOOD, color="ink", width=1.0)
    s = t + 0.09
    # the vial
    x = 0.62
    c.polygon([(x - 0.13, s + 0.02), (x + 0.13, s + 0.02), (x + 0.13, s + 0.36), (x - 0.13, s + 0.36)], fill=JUICE, color=None)
    meat(c, x, s + 0.10, 0.95)
    c.path([(x - 0.15, s), (x + 0.15, s), (x + 0.15, s + 0.44), (x + 0.07, s + 0.52), (x + 0.07, s + 0.60), (x - 0.07, s + 0.60), (x - 0.07, s + 0.52), (x - 0.15, s + 0.44)], color="ink", width=1.2, closed=True)
    c.segment((x - 0.14, s + 0.36), (x + 0.14, s + 0.36), color="ink", width=0.6)
    c.polygon([(x - 0.06, s + 0.55), (x + 0.06, s + 0.55), (x + 0.08, s + 0.69), (x - 0.08, s + 0.69)], fill=DARK, color="ink", width=0.8)
    # the thermometer in a glass
    x = 1.18
    c.segment((x - 0.05, s + 0.06), (x + 0.12, s + 0.80), color="ink", width=4.2)
    c.segment((x - 0.045, s + 0.08), (x + 0.115, s + 0.785), color="white", width=2.6)
    c.segment((x - 0.045, s + 0.08), (x + 0.04, s + 0.46), color="accent", width=1.3)
    c.circle((x - 0.052, s + 0.065), 0.04, fill="accent", color="ink", width=0.7)
    c.path([(x - 0.17, s + 0.44), (x - 0.13, s), (x + 0.13, s), (x + 0.17, s + 0.44)], color="ink", width=1.2)
    c.path(oval(x, s + 0.44, 0.17, 0.028), color="ink", width=0.8, closed=True)
    # the notebook with the pen
    x = 2.02
    for q in (-1, 1):
        c.polygon(np.vstack([[(x, s + 0.03)], sh.spline([(x, s + 0.13), (x + q * 0.18, s + 0.17), (x + q * 0.46, s + 0.10)], 8), [(x + q * 0.50, s + 0.0)]]), fill="white", color="ink", width=0.9)
        for k in (0.055, 0.09):
            line(c, (x + q * 0.07, s + k + 0.03), (x + q * 0.2, s + k + 0.045), (x + q * 0.40, s + k + 0.005), color=GREY, width=0.6)
    c.polygon([(2.26, s + 0.15), (2.29, s + 0.17), (2.53, s + 0.44), (2.50, s + 0.45)], fill="white", color="ink", width=0.7)
    c.polygon(sh.spline([(2.40, s + 0.31), (2.50, s + 0.52), (2.68, s + 0.68), (2.66, s + 0.50), (2.52, s + 0.36)], 8, closed=True), fill="white", color="ink", width=0.8)
    # the meat on a string
    meat(c, 2.98, s + 0.09, 1.0)
    line(c, (3.00, s + 0.17), (3.10, s + 0.30), (3.24, s + 0.20), (3.34, s + 0.04), (3.52, s + 0.05), (3.60, s - 0.10), (3.57, s - 0.40), width=1.0)
    # the chair
    x0, x1, seat = 4.02, 4.86, 0.98
    c.segment((x1, 0.20), (x1 + 0.06, 2.10), color=DARK, width=4.4)
    c.segment((x0 + 0.10, 0.34), (x0 + 0.10, seat), color=DARK, width=3.4)
    c.segment((x0 - 0.02, 0.18), (x0 + 0.0, seat), color=DARK, width=4.4)
    c.segment((x0 + 0.02, 0.52), (x1, 0.52), color=DARK, width=2.4)
    c.polygon([(x0 - 0.10, seat), (x1 + 0.08, seat), (x1 + 0.08, seat + 0.10), (x0 - 0.10, seat + 0.10)], fill=WOOD, color="ink", width=1.0)
    for y in (1.30, 1.66, 2.02):
        c.segment((x1 - 0.05, y), (x1 + 0.10, y), color=DARK, width=2.4)
    c.circle((x1 + 0.065, 2.15), 0.06, fill=DARK, color="ink", width=0.7)
    cloth = [(x1 - 0.13, 1.96), (x1 + 0.05, 2.04), (x1 + 0.22, 1.95), (x1 + 0.24, 1.40), (x1 + 0.05, 1.36), (x1 - 0.17, 1.40)]
    c.polygon(cloth, fill=PALE, color="ink", width=1.0)
    c.path([(x1 - 0.17, 1.40), (x1 + 0.05, 1.36), (x1 + 0.05, 2.04)], color="ink", width=0.7)
    for y in (1.50, 1.60):
        c.path([(x1 - 0.165, y), (x1 + 0.05, y - 0.035), (x1 + 0.235, y)], color="accent", width=1.6)
    for q in (0.0, 0.25, 0.5, 0.75, 1.0):
        x = x1 - 0.17 + 0.41 * q
        c.segment((x, 1.40 - 0.04 * (1 - abs(2 * q - 1))), (x, 1.33 - 0.04 * (1 - abs(2 * q - 1))), color="ink", width=0.7)
