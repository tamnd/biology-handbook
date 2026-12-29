"""P1, Chapter 2, fig:p1-02-summary (summary.md). The wall, the vacuole and the plastids. Not to scale."""

import numpy as np

from _p1_02 import EDGE, RED, cell, chloro, oval, w
from bhb.figlib import figure, tint

W, H = w(1), 2.35
PW, PH = 1.62, 1.75
M = PW / 2


@figure("p1-02-summary", size=(W, H), panels=3, cols=3, aspect="equal",
        alt="Three panels. The wall: a long cell with hoops of threads round it. The vacuole: a plump cell with arrows that press on the wall, above a slack cell with a "
            "wavy wall and no arrows. The plastids: a pale proplastid with arrows to a green, a red and a white plastid.")
def summary(a, b, d):
    for c in (a, b, d):
        c.view(0, PW, 0, PH)
    x0, x1, y0, y1 = M - 0.29, M + 0.29, 0.06, 1.69
    a.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint("wall", 0.82), color=EDGE, width=1.8)
    for y in np.linspace(y0 + 0.13, y1 - 0.12, 18):
        a.spline([(x0 + 0.01, y), (M, y - 0.035), (x1 - 0.01, y)], color=EDGE, width=1.4)
    a.caption = "the wall"
    cell(b, 0.26, 0.96, 1.36, 1.68, wall=2.6, coat=0.06, r=0.1)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        b.arrow((M + 0.13 * dx, 1.32 + 0.10 * dy), (M + 0.47 * dx, 1.32 + 0.28 * dy), color="ink", width=1.5)
    cell(b, 0.28, 0.12, 1.34, 0.72, wall=2.6, slack=0.035, coat=0.06, r=0.1)
    b.caption = "the vacuole"
    d.polygon(oval(M, 0.98, 0.17, 0.11), fill="#F6F3E4", color="ink", width=0.9)
    chloro(d, 0.36, 1.46, 0.29, 0, fill=tint("plastid", 0.62), stacks=3)
    d.polygon(oval(1.26, 1.46, 0.29, 0.155), fill="#E98A6C", color="ink", width=0.9)
    for u, v in ((-0.14, 0.03), (-0.04, -0.06), (0.05, 0.06), (0.15, -0.02)):
        d.circle((1.26 + u, 1.46 + v), 0.026, fill=RED, color=None)
    d.polygon(oval(M, 0.34, 0.31, 0.18), fill="white", color="ink", width=0.9)
    for u, v, s, t in ((-0.13, 0.01, 0.10, 60), (0.05, 0.05, 0.09, 10), (0.17, -0.03, 0.07, 70), (0.02, -0.09, 0.06, 0)):
        d.polygon(oval(M + u, 0.34 + v, s, 0.72 * s, t), fill=tint("ink", 0.86), color="ink", width=0.7)
    d.arrow((M - 0.14, 1.09), (0.50, 1.29), color="ink", width=1.2)
    d.arrow((M + 0.14, 1.09), (1.12, 1.29), color="ink", width=1.2)
    d.arrow((M, 0.85), (M, 0.55), color="ink", width=1.2)
    d.caption = "the plastids"
