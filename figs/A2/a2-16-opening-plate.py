"""A2, Chapter 16, fig:a2-16-opening-plate. Three rooms at eight in the morning: before a run, with a fever, and with an empty plate."""

import numpy as np

from _a2_16 import GREY, closed, limb, line, oval, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.55
SKIN = tint("rna", 0.62)
HAIR = tint("ink", 0.30)
WOOD = tint("membrane", 0.55)
SHIRT = tint("accent", 0.55)
WARM = tint("dna", 0.55)
WARM2 = tint("dna", 0.72)
GREEN = tint("wall", 0.50)


def clock(c, x, y, r=0.17):
    c.circle((x, y), r, fill="white", color="ink", width=1.0)
    for k in range(12):
        a = np.radians(30 * k)
        d = np.array([np.sin(a), np.cos(a)])
        q = 0.74 if k % 3 == 0 else 0.84
        c.segment(tuple(np.array([x, y]) + d * r * q), tuple(np.array([x, y]) + d * r * 0.93), width=0.6)
    a = np.radians(240)
    c.segment((x, y), (x + 0.52 * r * np.sin(a), y + 0.52 * r * np.cos(a)), width=1.6)
    c.segment((x, y), (x, y + 0.72 * r), width=1.0)


def glass(c, x, y, h=0.20, a=0.055):
    c.polygon([(x - a * 0.8, y), (x + a * 0.8, y), (x + a, y + h), (x - a, y + h)], fill="white", color="ink", width=0.8)
    c.polygon([(x - a * 0.76, y + 0.012), (x + a * 0.76, y + 0.012), (x + a * 0.88, y + h * 0.68), (x - a * 0.88, y + h * 0.68)], fill=tint("water", 0.55), color=None)


@figure("a2-16-opening-plate", size=(W, H), aspect="equal",
        alt="Three rooms side by side, each with a clock on the wall that shows eight. Left: a person in shorts and a shirt sits on a bench and ties a shoe. Middle: a "
            "person lies in bed under two blankets that reach to the chin, with a thermometer and a glass of water on a small table. Right: a person sits at a table "
            "with an empty plate, a knife and a fork and a glass of water.")
def rooms(c):
    c.view(0, W, 0, H)
    R = 1.69
    X = [0.01, 0.01 + R + 0.10, 0.01 + 2 * (R + 0.10)]
    for x, wall in zip(X, (tint("accent", 0.93), tint("dna", 0.93), tint("wall", 0.90))):
        c.polygon([(x, 0.06), (x + R, 0.06), (x + R, H - 0.04), (x, H - 0.04)], fill=wall, color=None)
        c.polygon([(x, 0.06), (x + R, 0.06), (x + R, 0.24), (x, 0.24)], fill=tint("membrane", 0.78), color=None)
        c.segment((x, 0.24), (x + R, 0.24), width=0.7)
        clock(c, x + 1.36, 2.16)

    # 1. The bench, the shoe and the run to come
    o = X[0]
    P = lambda x, y: (o + x, y)
    for x in (0.22, 0.80):
        c.polygon([P(x, 0.20), P(x + 0.07, 0.20), P(x + 0.07, 0.66), P(x, 0.66)], fill=WOOD, color="ink", width=0.8)
    c.polygon([P(0.10, 0.66), P(0.98, 0.66), P(0.98, 0.75), P(0.10, 0.75)], fill=WOOD, color="ink", width=0.8)
    shoe = lambda x, y: c.polygon(closed(P(x - 0.07, y), P(x - 0.08, y + 0.13), P(x + 0.05, y + 0.14), P(x + 0.14, y + 0.075), P(x + 0.23, y + 0.045), P(x + 0.23, y)), fill="accent", color="ink", width=0.8)
    limb(c, [P(0.99, 0.82), P(0.95, 0.58), P(0.90, 0.28)], 0.15, 0.09, tint("rna", 0.50))
    shoe(0.90, 0.19)
    limb(c, [P(0.86, 1.30), P(1.12, 1.10), P(1.24, 0.80), P(1.26, 0.40)], 0.10, 0.07, tint("rna", 0.50))
    limb(c, [P(1.05, 0.88), P(1.10, 0.62), P(1.15, 0.28)], 0.16, 0.09, SKIN)
    limb(c, [P(0.60, 0.88), P(0.84, 0.90), P(1.05, 0.90)], 0.20, 0.17, SKIN)
    limb(c, [P(0.48, 0.87), P(0.86, 0.92)], 0.25, 0.23, tint("ink", 0.45))
    shoe(1.15, 0.17)
    limb(c, [P(0.46, 0.86), P(0.52, 1.14), P(0.72, 1.32), P(0.90, 1.38)], 0.27, 0.25, SHIRT)
    limb(c, [P(0.94, 1.38), P(1.05, 1.42)], 0.11, 0.11, SKIN)
    limb(c, [P(0.86, 1.32), P(1.02, 1.02), P(1.14, 0.74), P(1.24, 0.38)], 0.11, 0.07, SKIN)
    limb(c, [P(0.86, 1.33), P(0.97, 1.11)], 0.15, 0.14, SHIRT)
    c.circle(P(1.16, 1.46), 0.145, fill=SKIN, color="ink", width=0.8)
    c.polygon(closed(P(1.05, 1.38), P(1.02, 1.50), P(1.08, 1.60), P(1.19, 1.625), P(1.28, 1.56), P(1.18, 1.53), P(1.11, 1.47)), fill=HAIR, color="ink", width=0.7)
    line(c, P(1.24, 0.36), P(1.31, 0.38), P(1.29, 0.30), P(1.22, 0.28), width=0.9)
    line(c, P(1.22, 0.33), P(1.15, 0.38), P(1.13, 0.32), P(1.20, 0.28), width=0.9)

    # 2. The bed, two blankets and the small table
    o = X[1]
    c.polygon([P(0.04, 0.17), P(0.10, 0.17), P(0.10, 0.88), P(0.04, 0.88)], fill=WOOD, color="ink", width=0.8)
    c.polygon([P(1.16, 0.17), P(1.22, 0.17), P(1.22, 1.22), P(1.16, 1.22)], fill=WOOD, color="ink", width=0.8)
    c.polygon([P(0.10, 0.36), P(1.16, 0.36), P(1.16, 0.46), P(0.10, 0.46)], fill=WOOD, color="ink", width=0.8)
    c.polygon([P(0.10, 0.46), P(1.16, 0.46), P(1.16, 0.64), P(0.10, 0.64)], fill="white", color="ink", width=0.8)
    c.polygon(closed(P(0.84, 0.65), P(0.86, 0.80), P(1.00, 0.86), P(1.14, 0.88), P(1.15, 0.66)), fill="white", color="ink", width=0.8)
    c.circle(P(0.98, 0.94), 0.14, fill=SKIN, color="ink", width=0.8)
    c.polygon(closed(P(0.96, 1.08), P(1.06, 1.09), P(1.13, 1.00), P(1.12, 0.87), P(1.06, 0.82), P(1.05, 0.95)), fill=HAIR, color="ink", width=0.7)
    line(c, P(0.91, 0.985), P(0.93, 0.97), P(0.95, 0.985), width=0.9)
    for foot, top, fill in ((0.52, [(0.10, 0.93), (0.18, 0.99), (0.30, 0.91), (0.50, 0.94), (0.72, 0.99), (0.86, 0.92), (0.90, 0.80), (0.90, 0.66)], WARM2),
                            (0.60, [(0.10, 0.99), (0.18, 1.06), (0.30, 0.97), (0.50, 1.00), (0.66, 1.04), (0.73, 0.94), (0.74, 0.82), (0.74, 0.72)], WARM)):
        edge = sh.spline(top, 8)
        c.polygon([P(0.10, foot), *[P(*q) for q in edge], P(top[-1][0], foot)], fill=fill, color="ink", width=0.8)
    for x in (0.24, 0.40, 0.56):
        c.segment(P(x, 0.66), P(x + 0.01, 0.86), color="white", width=1.4)
    c.polygon([P(1.29, 0.17), P(1.33, 0.17), P(1.33, 0.62), P(1.29, 0.62)], fill=WOOD, color="ink", width=0.8)
    c.polygon([P(1.57, 0.17), P(1.61, 0.17), P(1.61, 0.62), P(1.57, 0.62)], fill=WOOD, color="ink", width=0.8)
    c.polygon([P(1.25, 0.62), P(1.66, 0.62), P(1.66, 0.69), P(1.25, 0.69)], fill=WOOD, color="ink", width=0.8)
    glass(c, o + 1.55, 0.69, h=0.24)
    c.polygon([P(1.335, 0.72), P(1.385, 0.72), P(1.385, 1.04), P(1.335, 1.04)], fill="white", color="ink", width=0.8)
    c.segment(P(1.36, 0.76), P(1.36, 0.98), color="accent", width=1.8)
    c.circle(P(1.36, 0.73), 0.042, fill="accent", color="ink", width=0.7)

    # 3. The empty plate
    o = X[2]
    for x in (0.60, 0.84):
        limb(c, [P(x, 0.60), P(x, 0.20)], 0.15, 0.12, tint("ink", 0.45))
        c.polygon(oval(o + x + (0.02 if x > 0.7 else -0.02), 0.19, 0.095, 0.05), fill=HAIR, color="ink", width=0.8)
    c.polygon([*closed(P(0.44, 1.05), P(0.46, 1.24), P(0.62, 1.34), P(0.82, 1.34), P(0.98, 1.24), P(1.00, 1.05), P(0.98, 0.80), P(0.46, 0.80))], fill=GREEN, color="ink", width=0.8)
    limb(c, [P(0.72, 1.28), P(0.72, 1.44)], 0.12, 0.12, SKIN)
    c.circle(P(0.72, 1.55), 0.155, fill=SKIN, color="ink", width=0.8)
    c.polygon(closed(P(0.56, 1.52), P(0.57, 1.66), P(0.68, 1.74), P(0.82, 1.72), P(0.885, 1.62), P(0.88, 1.52), P(0.83, 1.62), P(0.70, 1.65), P(0.60, 1.61)), fill=HAIR, color="ink", width=0.7)
    for x in (0.665, 0.775):
        c.circle(P(x, 1.55), 0.012, fill="ink", color=None)
    line(c, P(0.68, 1.47), P(0.72, 1.462), P(0.76, 1.47), width=0.9)
    for x in (0.16, 1.44):
        c.polygon([P(x, 0.13), P(x + 0.07, 0.13), P(x + 0.07, 0.58), P(x, 0.58)], fill=WOOD, color="ink", width=0.8)
    c.polygon([P(0.26, 0.98), P(1.42, 0.98), P(1.62, 0.60), P(0.06, 0.60)], fill=tint("membrane", 0.68), color="ink", width=0.8)
    c.polygon([P(0.06, 0.60), P(1.62, 0.60), P(1.62, 0.52), P(0.06, 0.52)], fill=WOOD, color="ink", width=0.8)
    limb(c, [P(0.47, 1.20), P(0.34, 1.00), P(0.32, 0.88), P(0.42, 0.80)], 0.15, 0.09, GREEN)
    limb(c, [P(0.97, 1.20), P(1.10, 1.00), P(1.12, 0.88), P(1.02, 0.80)], 0.15, 0.09, GREEN)
    c.circle(P(0.435, 0.785), 0.05, fill=SKIN, color="ink", width=0.8)
    c.circle(P(1.005, 0.785), 0.05, fill=SKIN, color="ink", width=0.8)
    c.polygon(oval(o + 0.72, 0.76, 0.225, 0.095), fill="white", color="ink", width=0.9)
    c.polygon(oval(o + 0.72, 0.765, 0.145, 0.055), fill=None, color=GREY, width=0.7)
    c.segment(P(0.33, 0.66), P(0.38, 0.755), width=1.2)
    for d in (-0.02, 0.0, 0.02):
        c.segment(P(0.375 + d, 0.745), P(0.395 + d, 0.785), width=0.6)
    c.segment(P(1.12, 0.66), P(1.05, 0.77), width=1.8)
    glass(c, o + 1.31, 0.72, h=0.22)
