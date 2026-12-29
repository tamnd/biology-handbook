"""B1, Chapter 11, fig:b1-11-chapter-map (index.md). Nine branches of the bacteria on two sides of a root that is open, with the number of the section that visits each."""

import math

import numpy as np

from _b1_11 import GREEN, GREY, PALE, comma, number, oval, rod, say, screw_line, w, wavy
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.66


def coli(c, x, y):
    for a in (165, 185, 200):
        c.path(wavy((x - 0.10, y), a, 0.17, 0.018, 1.5), color="ink", width=0.6)
    rod(c, x + 0.03, y, 0.28, 0.13, 8)


def cyano(c, x, y):
    for k in range(5):
        pale = k == 2
        c.circle((x - 0.18 + 0.09 * k, y + 0.03 * math.sin(k)), 0.058 if pale else 0.044, fill="white" if pale else GREEN, color="ink", width=0.8)


def strepto(c, x, y):
    c.spline([(x - 0.20, y - 0.13), (x - 0.10, y - 0.05), (x - 0.02, y - 0.06), (x + 0.04, y + 0.02)], color="ink", width=1.6)
    c.spline([(x - 0.10, y - 0.05), (x - 0.12, y + 0.05), (x - 0.20, y + 0.09)], color="ink", width=1.6)
    for k in range(4):
        c.circle((x + 0.07 + 0.045 * k, y + 0.05 + 0.03 * k), 0.028, fill=PALE, color="ink", width=0.7)


def bacillus(c, x, y):
    rod(c, x, y, 0.40, 0.15, 6)
    c.polygon(sh.place(sh.capsule(0.13, 0.095, 30), (x + 0.10, y + 0.01), 6), fill="white", color="ink", width=1.4)


def packet(c, x, y):
    for dx, dy in ((-0.065, -0.065), (0.065, -0.065), (-0.065, 0.065), (0.065, 0.065)):
        c.circle((x + dx, y + dy), 0.066, fill=GREY, color="ink", width=1.1)


def mound(c, x, y):
    t = np.linspace(0, math.pi, 20)
    c.polygon(np.stack([x + 0.15 * np.cos(t), y - 0.12 + 0.24 * np.sin(t)], axis=1), fill=GREY, color="ink", width=0.8)
    c.segment((x - 0.23, y - 0.12), (x + 0.23, y - 0.12), color="ink", width=0.8)
    for dx, dy in ((-0.07, -0.06), (0.02, -0.05), (0.08, -0.07), (-0.03, 0.02), (0.05, 0.03)):
        c.circle((x + dx, y + dy), 0.024, fill="white", color="ink", width=0.5)


def hunter(c, x, y):
    comma(c, x + 0.08, y, 0.17, 0.065, 15, tail=0.24)


def spiral(c, x, y):
    c.path(screw_line((x - 0.22, y - 0.06), (x + 0.22, y + 0.06), 0.062, 0.022), color="ink", width=1.4)


def gemmata(c, x, y):
    c.circle((x, y), 0.14, fill=PALE, color="ink", width=0.9)
    t = np.linspace(math.radians(130), math.radians(410), 40)
    c.path(np.stack([x + 0.075 * np.cos(t), y + 0.075 * np.sin(t)], axis=1), color="ink", width=1.6)


LEFT = [("Cyanobacteriota", 3, cyano, False), ("Actinomycetota", 4, strepto, False), ("Bacillota", 5, bacillus, False), ("Deinococcota", 7, packet, True)]
RIGHT = [("Pseudomonadota", 2, coli, False), ("Myxococcota", 6, mound, False), ("Bdellovibrionota", 6, hunter, False), ("Spirochaetota", 6, spiral, False), ("Planctomycetota", 7, gemmata, False)]


@figure("b1-11-chapter-map", size=(W, H), aspect="equal",
        alt="A tree that lies on its side. In the middle a short dashed line marked root with a question mark. To the left four branches: Cyanobacteriota 3, Actinomycetota 4, Bacillota 5, and with a dashed stalk Deinococcota 7. "
            "To the right five branches: Pseudomonadota 2, Myxococcota 6, Bdellovibrionota 6, Spirochaetota 6, Planctomycetota 7. At each end stands a small picture of one member and a number in a circle.")
def chapter_map(c):
    c.view(0, W, 0, H)
    m = W / 2
    xl, xr = m - 0.27, m + 0.27
    yl = [2.40 - 0.68 * k for k in range(4)]
    yr = [2.52 - 0.56 * k for k in range(5)]
    mid = 1.38
    c.path([(xl, mid), (xr, mid)], color="ink", width=1.4, dash="dashed")
    say(c, m, mid + 0.17, "root?")
    c.path([(xl, yl[0]), (xl, yl[2])], color="ink", width=1.4)
    c.path([(xl, yl[2]), (xl, yl[3])], color="ink", width=1.4, dash="dashed")
    c.path([(xr, yr[0]), (xr, yr[-1])], color="ink", width=1.4)
    for rows, ys, x0, s in ((LEFT, yl, xl, -1), (RIGHT, yr, xr, 1)):
        for (name, n, icon, dashed), y in zip(rows, ys):
            c.path([(x0, y), (x0 + s * 0.25, y)], color="ink", width=1.4, **({"dash": "dashed"} if dashed else {}))
            number(c, x0 + s * 0.36, y, n)
            say(c, x0 + s * 0.51, y, name, pos="right" if s > 0 else "left")
            icon(c, m + s * (W / 2 - 0.27), y)
