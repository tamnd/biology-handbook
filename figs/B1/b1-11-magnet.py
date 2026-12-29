"""B1, Chapter 11, fig:b1-11-magnet (02-a-rod-from-the-gut.md). A cell with a row of magnetite grains, and the field of the Earth in the two halves."""

import math

import numpy as np

from _b1_11 import GREY, MID, SOIL, WATER, comma, head, say, w, wavy
from bhb.figlib import bio, figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
U = 0.50                    # inches for one micrometre in (a)


@figure("b1-11-magnet", size=(W, H), aspect="equal",
        alt="Two panels. Panel a: one spiral-shaped cell with a tail at each end. Inside it lies a row of eleven small dark blocks along its length, marked grains of magnetite. A bar shows one micrometre. "
            "Panel b: two cuts through water and mud side by side, one marked north and one marked south. Slanting field lines point down to the right in the north and up to the right in the south. "
            "In the north a cell swims along the lines and down, in the south a cell swims against the lines and also down.")
def magnet(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    x0, x1, y = 0.42, 1.92, 1.36
    s = np.linspace(0, 1, 60)
    line = np.stack([x0 + (x1 - x0) * s, y + 0.13 * np.sin(2 * math.pi * 1.25 * s)], axis=1)
    c.path(wavy(line[0], 200, 0.42, 0.045, 1.5), color="ink", width=0.9)
    c.path(wavy(line[-1], 25, 0.42, 0.045, 1.5), color="ink", width=0.9)
    c.polygon(sh.spline(sh.tube(line, 0.25, n=40), 6, closed=True), fill=GREY, color="ink", width=1.0)
    row = sh.resample(line, 60)
    for k in range(11):
        i = 15 + 3 * k
        d = row[i + 1] - row[i - 1]
        c.polygon(sh.place(np.array([(-0.030, -0.030), (0.030, -0.030), (0.030, 0.030), (-0.030, 0.030)]), row[i], math.degrees(math.atan2(d[1], d[0]))), fill="ink", color="ink", width=0.3)
    p = row[27]
    c.path([(1.17, 0.94), (p[0], p[1] - 0.06)], color="ink", width=0.6)
    say(c, 1.17, 0.83, "grains of magnetite")
    bio.scale_bar(c, (0.92, 0.42), U, pos="below", text=r"1 µm")
    say(c, 2.42, H - 0.12, "(b)", pos="right")
    for k, (name, sign) in enumerate((("north", -1), ("south", 1))):
        a = 2.66 + 1.36 * k
        b = a + 1.24
        c.polygon([(a, 0.50), (b, 0.50), (b, 2.05), (a, 2.05)], fill=WATER, color=None)
        c.polygon([(a, 0.14), (b, 0.14), (b, 0.50), (a, 0.50)], fill=SOIL, color=None)
        head(c, (a + b) / 2, H - 0.12, name)
        for j in range(3):
            if sign < 0:
                p, q = (a + 0.08 + 0.36 * j, 1.94), (a + 0.42 + 0.36 * j, 0.66)
            else:
                p, q = (a + 0.08 + 0.36 * j, 0.66), (a + 0.42 + 0.36 * j, 1.94)
            c.arrow(p, q, color=MID, width=0.8)
        mx = a + 0.62 - sign * (-0.06 if sign < 0 else 0.0)
        ang = math.degrees(math.atan2(-1.28, -sign * 0.34))
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        m = np.array([a + 0.61, 1.36]) + (0.0, 0.0)
        comma(c, m[0], m[1], 0.24, 0.10, ang, tail=0.26)
        c.arrow(m + 0.20 * u, m + 0.50 * u, color="accent", width=1.8)
        c.polygon([(a, 0.14), (b, 0.14), (b, 2.05), (a, 2.05)], fill=None, color="ink", width=0.8)
        say(c, (a + b) / 2, 0.31, "mud")
