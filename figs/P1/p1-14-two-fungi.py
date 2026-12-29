"""P1, Chapter 14, fig:p1-14-two-fungi (section 5). A fungus inside the cells of a root, and a fungus round the tip of a tree root."""

import math

import numpy as np

from _p1_14 import PHLOEM, SOIL, THREAD, XYLEM, cells, lead, net, ray, say, sh, spore, thread, w
from bhb.figlib import figure, tint

PANELS = 2
W, H = w(1), 2.85


def inside(c):
    c.polygon([(0.03, 1.66), (2.57, 1.66), (2.57, 2.16), (0.03, 2.16)], fill=SOIL, color=None)
    cells(c, [0.03, 0.44, 0.87, 1.27, 1.70, 2.13, 2.57], 1.46, 1.67, fill=tint("membrane", 0.72), gap=0.035, r=0.04)
    cells(c, [0.03, 0.40, 1.08, 1.78, 2.57], 1.09, 1.46)
    row = [0.03, 0.70, 1.42, 2.14, 2.57]
    cells(c, row, 0.68, 1.09)
    c.polygon([(0.03, 0.40), (2.57, 0.40), (2.57, 0.67), (0.03, 0.67)], fill="white", color="ink", width=0.8)
    for y, f, k in ((0.620, PHLOEM, 0.6), (0.535, XYLEM, 1.6), (0.450, XYLEM, 1.6)):
        c.polygon([(0.04, y - 0.030), (2.56, y - 0.030), (2.56, y + 0.030), (0.04, y + 0.030)], fill=f, color="ink", width=k)
    thread(c, [(0.20, 1.86), (0.62, 1.98), (0.92, 1.80), (1.06, 1.64), (1.08, 1.46), (1.08, 1.28), (1.08, 1.10)], "in", width=1.6, wander=0.004)
    thread(c, [(1.06, 1.09), (1.42, 1.09), (1.80, 1.09)], "along", width=1.4, wander=0.002)
    thread(c, [(0.90, 1.82), (1.40, 1.94), (1.90, 1.84), (2.40, 1.98)], "soil", width=1.2, sides=4, long=0.17)
    for x, y in ((0.18, 1.86), (2.42, 1.98), (1.62, 1.79)):
        spore(c, x, y, 0.055)
    for k, x in enumerate((1.06, 1.78)):
        room = np.array([(x - 0.32, 0.73), (x + 0.32, 0.73), (x + 0.32, 1.08), (x - 0.32, 1.08)])
        c.path([(x, 1.09), (x, 1.02)], color=THREAD, width=1.5)
        net(c, x, 1.02, 0.085, f"in{k}", depth=6, deg=-90, spread=34, width=1.4, inside=room)
    say(c, 0.42, 2.32, "spore")
    lead(c, (0.36, 2.21), (0.21, 1.93))
    say(c, 1.90, 2.32, "thread in the soil")
    lead(c, (1.90, 2.21), (1.88, 1.87))
    say(c, 0.62, 0.17, "bundle")
    lead(c, (0.50, 0.28), (0.40, 0.45))
    say(c, 1.72, 0.17, "bush in a cell")
    lead(c, (1.78, 0.28), (1.78, 0.80))


def ring(c, x, y, r0, r1, n, fill, turn=0.0, gap=0.10):
    for k in range(n):
        a0, a1 = 360 * k / n + turn, 360 * (k + 1) / n + turn
        g = gap * (a1 - a0)
        a = np.linspace(a0 + g, a1 - g, 5)
        p = [ray((x, y), d, r1) for d in a] + [ray((x, y), d, r0) for d in a[::-1]]
        c.polygon(sh.round_corners(p, 0.02) if hasattr(sh, "round_corners") else p, fill=fill, color="ink", width=0.7)


def outside(c):
    x, y, R, S = 1.30, 1.27, 0.63, 0.80
    c.rounded_rect(0.03, 0.36, 2.57, 2.16, 0.02, fill=SOIL, color=None)
    for k, d in enumerate((20, 62, 128, 165, 205, 250, 300, 338)):
        long = 0.17 if 40 < d < 140 or 220 < d < 320 else 0.44
        a = ray((x, y), d, S - 0.03)
        b = ray(a, d + (12 if k % 2 else -12), long)
        thread(c, [a, (a + b) / 2 + (0.02, 0.02), b], f"out{k}", width=1.1, sides=2, long=0.13 if long > 0.3 else 0.08)
    c.circle((x, y), S, fill=tint("protein", 0.72), color=THREAD, width=1.0)
    rs = sh.rng("p1-14-sheath")
    for k in range(150):
        d, r = rs.uniform(0, 360), rs.uniform(R + 0.03, S - 0.03)
        a = np.linspace(d, d + rs.uniform(10, 24), 6)
        c.spline([ray((x, y), t, r + 0.012 * math.sin(3 * i)) for i, t in enumerate(a)], color=THREAD, width=0.7)
    c.circle((x, y), R, fill=tint("protein", 0.72), color=None)
    n = 20
    for k in range(n):
        d = 360 * k / n
        c.path([ray((x, y), d, R + 0.03), ray((x, y), d + 0.6, 0.53), ray((x, y), d - 0.4, 0.43)], color=THREAD, width=1.3)
    ring(c, x, y, 0.445, 0.615, n, "white")
    c.circle((x, y), 0.435, fill="white", color="ink", width=0.7)
    ring(c, x, y, 0.315, 0.425, 14, "white", 6, 0.05)
    ring(c, x, y, 0.215, 0.305, 10, "white", 12, 0.05)
    c.circle((x, y), 0.205, fill="white", color="ink", width=0.8)
    for u, v in ((0.0, 0.0), (0.075, 0.03), (-0.075, -0.03), (0.02, 0.08), (-0.02, -0.08)):
        c.circle((x + u, y + v), 0.034, fill=XYLEM, color="ink", width=1.3)
    for d in (110, 150, 290, 330):
        c.circle(ray((x, y), d, 0.150), 0.024, fill=PHLOEM, color="ink", width=0.6)
    say(c, 0.45, 2.32, "sheath")
    lead(c, (0.52, 2.21), ray((x, y), 140, 0.72))
    say(c, 1.90, 2.32, "outer root cell")
    lead(c, (1.90, 2.21), ray((x, y), 63, 0.54))
    say(c, 1.30, 0.17, "thread between the cells")
    lead(c, (1.30, 0.28), ray((x, y), 270, 0.54))


@figure("p1-14-two-fungi", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Two panels. Panel a: part of a root cut lengthwise with skin cells, two rows of inner cells and a bundle. A fungus thread enters through the skin, runs between the cells, "
            "and fills two inner cells with small bushes of fine branches. Threads and round spores lie in the soil. Panel b: a root tip of a tree cut across. A thick sheath of threads "
            "lies round it, threads go between the outermost root cells but not into them, and more threads run out into the soil.")
def fungi(a, b):
    for c in (a, b):
        c.view(0, 2.6, 0, 2.45)
    inside(a)
    a.caption = "a fungus inside the cells"
    outside(b)
    b.caption = "a fungus round the root tip"
