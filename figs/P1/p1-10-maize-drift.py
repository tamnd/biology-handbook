"""P1, Chapter 10, fig:p1-10-maize-drift (02-pollen-on-the-wind.md). The fall of a grain, and yellow grains on a white cob."""

import numpy as np

from _p1_10 import LEAF, PETAL, YOUNG, curve, grain, line, loop, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
A, B = 3.42, 1.67
G = 0.42      # the ground; one metre is one inch


def maize(c, x, silk=True, dust=False, full=True):
    """A maize plant 2 m high at the tassel, with the silks at 1 m."""
    y = G
    c.path([(x, y), (x, y + 1.92)], color="ink", width=4.2)
    c.path([(x, y), (x, y + 1.92)], color="plastid", width=3.0)
    for h, m, r in ((0.22, 1, 0.42), (0.48, -1, 0.50), (0.78, 1, 0.52), (1.12, -1, 0.50), (1.36, 1, 0.44), (1.58, -1, 0.34)):
        up = curve([(x, y + h), (x + 0.45 * r * m, y + h + 0.30), (x + r * m, y + h + 0.02)], 40)
        t = np.linspace(0, 1, 40)
        c.polygon(sh.tube(up, 0.075 * np.sin(np.pi * np.clip(0.10 + 0.90 * t, 0, 1)) + 0.004), fill=LEAF, color="ink", width=0.7)
    # the tassel
    for a in (-0.17, -0.10, 0.0, 0.10, 0.17):
        p = curve([(x, y + 1.78), (x + a * 0.5, y + 1.96), (x + a * 1.2, y + 2.10 - abs(a) * 0.5)], 12)
        c.path(p, color="series2", width=1.2)
        for q in p[4:]:
            c.circle(q, 0.017, fill=tint("series2", 0.35), color="series2", width=0.4)
    if dust:
        rs = sh.rng(3)
        for _ in range(16):
            grain(c, x + 0.12 + 0.34 * rs.random(), y + 1.98 - 0.22 * rs.random(), 0.013, width=0.2)
    if silk:
        c.polygon(loop([(x + 0.02, y + 0.66), (x + 0.12, y + 0.74), (x + 0.15, y + 0.92), (x + 0.07, y + 0.98), (x + 0.02, y + 0.84)]), fill=YOUNG, color="ink", width=0.8)
        for k in range(6):
            c.spline([(x + 0.11, y + 0.96), (x + 0.10 + 0.03 * k, y + 1.06), (x + 0.10 + 0.055 * k, y + 1.01)], color="series4", width=0.8)


@figure("p1-10-maize-drift", size=(W, H), aspect="equal", panels=2, ratios=(A, B),
        alt="Two parts. Left, a row of maize plants on the ground. The first plant has a dusty tassel at two metres. A dashed line leads from it down to the silks of a plant 15 "
            "metres away, at one metre. An arrow marks the wind of 3 metres in a second. Right, a white maize cob in its husk with silks at the tip. Most of its grains are white, "
            "and five single grains are yellow with a dot in each.")
def drift(a, b):
    a.view(0, A, 0.02, H - 0.26)
    b.view(0, B, 0.02, H - 0.26)
    c = a
    c.polygon([(0, 0.32), (A, 0.32), (A, G), (0, G)], fill=tint("membrane", 0.62), color=None)
    c.path([(0, G), (A, G)], color="ink", width=1.0)
    x0, x1 = 0.92, 2.84
    maize(c, x0, dust=True)
    maize(c, x1)
    c.path([(x0 + 0.14, G + 1.98), (x1 + 0.10, G + 1.06)], color="ink", width=1.1, dash="dashed")
    c.arrow((1.44, 2.76), (2.22, 2.76), color="muted", width=2.0)
    say(c, 2.28, 2.76, "3 m/s", pos="right")
    # heights at the left edge
    c.path([(0.32, G), (0.32, G + 2.0)], color="ink", width=0.7)
    for h, words in ((0, None), (1, "1 m"), (2, "2 m")):
        c.path([(0.27, G + h), (0.37, G + h)], color="ink", width=0.7)
        if words:
            say(c, 0.27, G + h, words, pos="left")
    c.arrow((1.58, 0.14), (x0, 0.14), color="ink", width=0.8)
    c.arrow((2.18, 0.14), (x1, 0.14), color="ink", width=0.8)
    say(c, 1.88, 0.14, "15 m")
    a.caption = "the fall of a grain"
    # the cob
    c = b
    cx, y0, y1 = 0.80, 0.52, 2.24
    for k in range(9):
        u = (k - 4) / 4
        c.spline([(cx + 0.05 * u, y1 + 0.02), (cx + 0.16 * u, y1 + 0.34), (cx + 0.40 * u, y1 + 0.42 - 0.16 * abs(u))], color="series4", width=0.8)
    line(c, (cx, 0.10), (cx, 0.40), color="ink", width=8.4)
    line(c, (cx, 0.10), (cx, 0.40), color="plastid", width=7.0)
    yellow = {(3, 2), (6, 4), (10, 1), (12, 3), (14, 5)}
    rows = 18
    c.polygon(loop([(cx - 0.33, 0.52), (cx - 0.35, 1.10), (cx - 0.28, 1.80), (cx - 0.10, 2.26), (cx + 0.10, 2.26), (cx + 0.28, 1.80), (cx + 0.35, 1.10), (cx + 0.33, 0.52), (cx, 0.40)]), fill=tint("muted", 0.75), color="ink", width=0.8)
    for r in range(rows):
        y = y0 + (y1 - y0) * (r + 0.5) / rows
        half = np.interp(y, [0.52, 1.10, 1.80, 2.26], [0.315, 0.335, 0.265, 0.10])
        n = 7
        e = half * np.sin(np.linspace(-np.pi / 2, np.pi / 2, n + 1))
        for k in range(n):
            u0, u1 = e[k], e[k + 1]
            if u1 - u0 < 0.02:
                continue
            m = (u0 + u1) / 2
            is_yellow = (r, k) in yellow
            c.polygon(sh.blob((u1 - u0) / 2 * 0.95, 0.046, 0, n=20, power=3) + (cx + m, y), fill=PETAL if is_yellow else "white", color="ink", width=0.45)
            if is_yellow:
                c.circle((cx + m, y), 0.014, fill="ink", color="ink", width=0.2)
    for m in (1, -1):
        c.polygon(np.vstack([curve([(cx + 0.06 * m, 0.30), (cx + 0.42 * m, 0.62), (cx + 0.52 * m, 1.20), (cx + 0.70 * m, 1.78)], 30), curve([(cx + 0.70 * m, 1.78), (cx + 0.36 * m, 1.10), (cx + 0.26 * m, 0.62), (cx + 0.02 * m, 0.34)], 30)]), fill=LEAF if m > 0 else YOUNG, color="ink", width=0.9)
    b.caption = "yellow on white"
