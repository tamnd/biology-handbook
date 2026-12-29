"""P1, Chapter 2, fig:p1-02-plastid-family (05-plastids-one-family.md). One family of plastids. Not to scale. The arrows that carry a sun need light."""

import numpy as np

from _p1_02 import RED, chloro, leaf, line, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
YEL = "#F1E7B4"


def sun(c, x, y, r=0.065):
    for t in np.radians(np.arange(0, 360, 45)):
        c.segment((x + 1.35 * r * np.cos(t), y + 1.35 * r * np.sin(t)), (x + 2.0 * r * np.cos(t), y + 2.0 * r * np.sin(t)), color="ink", width=0.8)
    c.circle((x, y), r, fill="#F4C542", color="ink", width=0.7)


def chromo(c, x, y, a):
    c.polygon(oval(x, y, a, 0.52 * a), fill="#E98A6C", color="ink", width=0.9)
    for u, v in ((-0.6, 0.05), (-0.3, 0.27), (-0.35, -0.2), (0.0, 0.05), (0.05, -0.33), (0.62, 0.12)):
        c.circle((x + u * a, y + v * a), 0.075 * a, fill=RED, color=None)
    for u, v, t in ((0.3, 0.2, 25), (0.38, -0.1, -15), (0.12, 0.32, 10)):
        d = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))]) * 0.18 * a
        c.segment((x + u * a - d[0], y + v * a - d[1]), (x + u * a + d[0], y + v * a + d[1]), color="#8E2412", width=1.8)


def amylo(c, x, y, a):
    c.polygon(oval(x, y, a, 0.58 * a), fill="white", color="ink", width=0.9)
    for u, v, s, t in ((-0.42, 0.02, 0.33, 60), (0.12, 0.16, 0.30, 10), (0.52, -0.05, 0.24, 70), (0.02, -0.27, 0.22, 0)):
        c.polygon(oval(x + u * a, y + v * a, s * a, 0.72 * s * a, t), fill=tint("ink", 0.86), color="ink", width=0.7)
        c.polygon(oval(x + u * a - 0.06 * a, y + v * a, 0.42 * s * a, 0.30 * s * a, t), fill=None, color=tint("ink", 0.35), width=0.6)


def etio(c, x, y, a):
    c.polygon(oval(x, y, a, 0.52 * a), fill=YEL, color="ink", width=0.9)
    k = 0.085 * a
    n = 3
    for i in range(-n, n + 1):
        c.segment((x + i * k, y - n * k), (x + i * k, y + n * k), color="#8A6D1C", width=0.8)
        c.segment((x - n * k, y + i * k), (x + n * k, y + i * k), color="#8A6D1C", width=0.8)
    for m in (1, -1):
        for v in (-0.14, 0.12):
            c.segment((x + m * 0.32 * a, y + v * a), (x + m * 0.78 * a, y + v * a), color="#8A6D1C", width=0.8)


@figure("p1-02-plastid-family", size=(W, H), aspect="equal",
        alt="A small pale proplastid in the middle with arrows to four larger bodies: a green chloroplast with stacks of membranes at the top left, a red chromoplast with "
            "drops and needles at the top right, a white amyloplast with egg-shaped starch grains at the bottom right, and a pale yellow etioplast with a lattice at "
            "the bottom left. Further arrows lead from the etioplast to the chloroplast, from the chloroplast to the chromoplast, and from the amyloplast to the "
            "chloroplast. Beside each stands a small picture: a leaf, a tomato, a potato and a pale sprout.")
def family(c):
    c.view(0, W, 0, H)
    m = W / 2
    xl, xr, yt, yb = 1.28, W - 1.28, 2.86, 0.78
    a = 0.50
    c.polygon(oval(m, 1.86, 0.20, 0.13), fill="#F6F3E4", color="ink", width=0.9)
    c.segment((m - 0.09, 1.88), (m + 0.02, 1.90), color=tint("ink", 0.4), width=0.8)
    c.segment((m - 0.02, 1.82), (m + 0.10, 1.83), color=tint("ink", 0.4), width=0.8)
    say(c, m, 1.53, "proplastid")
    chloro(c, xl, yt, a, 0, fill=tint("plastid", 0.62), stacks=4)
    chromo(c, xr, yt, a)
    amylo(c, xr, yb, a)
    etio(c, xl, yb, a)
    say(c, xl, yt + 0.42, "chloroplast")
    say(c, xr, yt + 0.42, "chromoplast")
    say(c, xl, yb - 0.44, "etioplast")
    say(c, xr, yb - 0.46, "amyloplast")
    ar = dict(color="ink", width=1.2)
    c.arrow((m - 0.24, 1.95), (xl + 0.36, yt - 0.28), **ar)
    sun(c, 2.20, 2.50)
    c.arrow((m + 0.24, 1.95), (xr - 0.36, yt - 0.28), **ar)
    c.arrow((m + 0.27, 1.72), (xr - 0.42, yb + 0.29), **ar)
    c.arrow((m - 0.27, 1.72), (xl + 0.42, yb + 0.29), **ar)
    c.arrow((xl, yb + 0.33), (xl, yt - 0.33), **ar)
    sun(c, xl - 0.22, 1.82)
    c.arrow((xl + 0.56, yt + 0.04), (xr - 0.56, yt + 0.04), **ar)
    # the potato that turns green: from the amyloplast below the proplastid to the chloroplast
    c.spline([(xr - 0.54, yb + 0.06), (m + 0.12, 1.06), (m - 0.55, 1.42), (xl + 0.34, 2.02), (xl + 0.17, yt - 0.31)], arrow="->", **ar)
    sun(c, m - 0.02, 0.84)
    # the small pictures
    leaf(c, [(0.10, 2.52), (0.28, 2.80), (0.46, 3.16)], 0.30)
    x, y = W - 0.36, 2.86
    c.polygon(oval(x, y, 0.27, 0.235), fill=RED, color="ink", width=0.8)
    for t in (30, 65, 100, 135, 160):
        c.segment((x, y + 0.20), (x + 0.14 * np.cos(np.radians(t)), y + 0.20 + 0.09 * np.sin(np.radians(t))), color="plastid", width=1.8)
    x, y = W - 0.36, 0.78
    p = oval(x, y, 0.30, 0.19, 20)
    c.polygon(p, fill="#D8BE8A", color="ink", width=0.8)
    for u, v in ((-0.12, 0.03), (0.05, -0.08), (0.14, 0.08)):
        c.segment((x + u - 0.025, y + v), (x + u + 0.025, y + v + 0.01), color="ink", width=0.9)
    line(c, (0.30, 0.40), (0.31, 0.70), (0.28, 0.98), (0.36, 1.10), (0.44, 1.02), color="#D9CB84", width=3.2)
    c.polygon(oval(0.46, 0.95, 0.085, 0.045, -70), fill="#EADB86", color="#8A6D1C", width=0.7)
    c.segment((0.08, 0.40), (0.52, 0.40), color="ink", width=0.8)
