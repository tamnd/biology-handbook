"""F12, Chapter 7, fig:f12-07-bee-homes (03-what-a-bee-takes.md). Four homes of bees, cut open."""

import numpy as np

from _f12_07 import FAINT, GREY, LIGHT, PALE, RED, SOFT, WATER, bee, closed, line, oval, put, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = 2.55, 1.42
SOIL = tint("ink", 0.80)


def frame(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.01, 0.01, W - 0.01, H - 0.01, 0.06, color="muted", width=0.6, fill="white")


def six(x, y, r):
    a = np.radians(np.arange(6) * 60 + 30)
    return np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1)


def soil(c, top):
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, top), (0.03, top)], fill=SOIL, color=None)
    c.path([(0.02, top), (W - 0.02, top)], color="ink", width=1.2)
    rs = sh.rng("f12-07", "soil", str(top))
    for _ in range(46):
        x, y = rs.uniform(0.08, W - 0.08), rs.uniform(0.07, top - 0.07)
        c.polygon(oval(x, y, rs.uniform(0.008, 0.018), rs.uniform(0.006, 0.012)), fill=SOFT, color=None)


def store(c, x, y, r):
    c.polygon(oval(x, y, r, r * 0.86), fill=RED, color="ink", width=0.7)
    c.polygon(oval(x + 0.01, y + r * 0.98, r * 0.72, r * 0.24, 8), fill="white", color="ink", width=0.7)


@figure("f12-07-bee-homes", size=(w(1), 3.55), panels=4, cols=2, aspect="equal",
        alt="Four panels. a, honey bee: a wax comb with six-sided cells and many bees. b, bumblebee: round pots in an old mouse hole, with five bees. "
            "c, a bee in the ground: a thin tunnel with four side rooms, a ball of pollen and an egg in each, and one bee. d, a bee in a stem: four "
            "rooms in a row, each with pollen and an egg, and one bee.")
def homes(a, b, d, e):
    for c in (a, b, d, e):
        frame(c)
    # honey bee: a comb
    r = 0.105
    n = 0
    for j in range(8):
        for i in range(14):
            x, y = 0.135 + 0.182 * i + (0.091 if j % 2 else 0), 1.275 - 0.1575 * j
            if x > W - 0.11 or y < 0.13:
                continue
            a.polygon(six(x, y, r), fill="white", color="ink", width=0.7)
            if j < 3 and (i * 5 + j * 3) % 4 != 0:
                a.polygon(oval(x, y, 0.066), fill=RED, color="ink", width=0.5)
            elif j >= 3:
                a.polygon(oval(x, y, 0.070, 0.066), fill=FAINT, color="ink", width=0.4)
    for x, y, f in ((0.45, 0.82, 0), (0.98, 0.98, 1), (1.52, 0.80, 0), (2.10, 0.95, 1), (0.40, 0.34, 1), (0.98, 0.48, 0), (1.52, 0.30, 0), (2.08, 0.42, 1)):
        bee(a, put(x, y, 0.40, 0, bool(f)), 0.5, mark=None)
    a.caption = "honey bee"
    # bumblebee: pots in a mouse hole
    soil(b, 1.20)
    hole = closed((0.42, 0.62), (0.60, 0.92), (1.20, 1.03), (1.90, 0.96), (2.20, 0.62), (2.00, 0.26), (1.30, 0.14), (0.66, 0.24))
    b.polygon(hole, fill="white", color="ink", width=1.0)
    b.polygon(sh.tube(sh.spline([(1.98, 0.84), (2.18, 1.00), (2.26, 1.24)], 8), 0.19), fill="white", color=None)
    for m in (-1, 1):
        p = sh.offset(sh.spline([(2.03, 0.88), (2.18, 1.00), (2.255, 1.20)], 8), m * 0.095, closed=False)
        line(b, *p, width=1.0)
    for i, (x, y) in enumerate(((0.86, 0.32), (1.09, 0.27), (1.32, 0.26), (1.55, 0.28), (1.78, 0.34), (0.98, 0.47), (1.21, 0.46), (1.44, 0.47), (1.66, 0.49))):
        b.polygon(oval(x, y, 0.115, 0.108), fill=LIGHT, color="ink", width=0.8)
        if i % 2 == 0:
            b.polygon(oval(x, y + 0.035, 0.075, 0.055), fill=RED, color="ink", width=0.6)
        else:
            b.polygon(oval(x, y + 0.075, 0.070, 0.022), fill="white", color="ink", width=0.6)
    for x, y, s, f in ((0.74, 0.66, 0.44, 0), (1.20, 0.80, 0.52, 0), (1.72, 0.76, 0.44, 1), (2.00, 0.55, 0.36, 1), (1.92, 1.30, 0.01, 0)):
        if s > 0.1:
            bee(b, put(x, y, s, 0, bool(f)), 0.6, mark=None)
    bee(b, put(2.26, 1.17, 0.36, 60), 0.5, mark=None)
    b.caption = "bumblebee"
    # a bee in the ground
    soil(d, 1.10)
    main = sh.spline([(1.27, 1.10), (1.25, 0.80), (1.30, 0.50), (1.27, 0.20)], 8)
    rooms = [(0.82, 0.72, 1), (1.76, 0.66, -1), (0.80, 0.30, 1), (1.78, 0.24, -1)]
    for x, y, m in rooms:
        arm = sh.spline([(1.27, y + 0.10), (1.27 - m * 0.18, y + 0.05), (x + m * 0.06, y)], 8)
        d.polygon(sh.tube(arm, 0.085), fill="white", color="ink", width=1.4)
        d.polygon(oval(x, y, 0.20, 0.14), fill="white", color="ink", width=1.0)
    d.polygon(sh.tube(main, 0.13), fill="white", color="ink", width=1.4)
    for x, y, m in rooms:
        d.polygon(sh.tube(sh.spline([(1.27, y + 0.10), (1.27 - m * 0.18, y + 0.05), (x + m * 0.10, y)], 8), 0.07), fill="white", color=None)
        store(d, x - m * 0.03, y - 0.035, 0.085)
    d.polygon(sh.tube(sh.spline([(1.27, 1.16), (1.25, 0.80), (1.30, 0.50), (1.27, 0.20)], 8), 0.11), fill="white", color=None)
    for m in (-1, 1):
        d.polygon(closed((1.27 + m * 0.07, 1.10), (1.27 + m * 0.14, 1.19), (1.27 + m * 0.30, 1.16), (1.27 + m * 0.42, 1.10)), fill=SOIL, color="ink", width=0.9)
    bee(d, put(1.86, 1.24, 0.34, -8, True), 0.5, mark=True)
    d.caption = "a bee in the ground"
    # a bee in a stem
    y0, y1 = 0.42, 0.88
    e.polygon([(0.10, y0 - 0.07), (1.98, y0 - 0.07), (1.98, y1 + 0.07), (0.10, y1 + 0.07)], fill=LIGHT, color="ink", width=1.0)
    e.polygon([(0.22, y0), (1.98, y0), (1.98, y1), (0.22, y1)], fill="white", color="ink", width=0.9)
    for u in np.linspace(0.16, 1.94, 24):
        for yy in (y0 - 0.055, y1 + 0.02):
            e.path([(u, yy), (u + 0.03, yy + 0.035)], color="muted", width=0.4)
    for i in range(4):
        x = 0.22 + 0.38 * i
        e.polygon([(x + 0.34, y0), (x + 0.38, y0), (x + 0.38, y1), (x + 0.34, y1)], fill=SOFT, color="ink", width=0.7)
        store(e, x + 0.17, y0 + 0.13, 0.115)
    bee(e, put(2.16, 0.70, 0.52, 0, True), 0.65, mark=True)
    e.caption = "a bee in a stem"
