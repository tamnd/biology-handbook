"""B1, Chapter 8, fig:b1-08-hay (section 2). One long boiling against many short ones, in eight flasks."""

import numpy as np

from _b1_08 import FAINT, GREY, SHADE, cell, oval, say, spore, w
from bhb.figlib import figure

W, H = w(1), 3.35
R = 0.47
XS = (0.60, 1.96, 3.32, 4.68)
YS = (2.25, 0.72)

SPORES = [(-0.31, 0.03, 20), (0.05, -0.12, -30), (0.33, 0.01, 70), (-0.17, -0.31, 0), (0.24, -0.25, 40), (-0.30, -0.18, 100)]
RODS = [(-0.09, 0.02, 40), (0.13, 0.03, -20), (-0.21, -0.13, -50), (0.30, -0.13, 80), (0.04, -0.23, 10), (-0.02, -0.38, 0)]


def flask(c, x, y, fill):
    """A round flask with a short neck and a plug, filled a little above its middle."""
    p = oval(x, y, R, R, n=90)
    c.polygon(p, fill="white", color=None)
    q = p[p[:, 1] < y + 0.13]
    a = np.arctan2(q[:, 1] - y, q[:, 0] - x)
    q = q[np.argsort(np.where(a > 0.5 * np.pi, a - 2 * np.pi, a))]
    c.polygon(q, fill=fill, color=None)
    t = np.linspace(np.radians(103), np.radians(437), 80)
    c.path([(x - 0.105, y + 0.66), (x - 0.105, y + 0.46)] + [(x + R * np.cos(u), y + R * np.sin(u)) for u in t] + [(x + 0.105, y + 0.46), (x + 0.105, y + 0.66)], color="ink", width=1.0)
    c.segment((x - 0.448, y + 0.13), (x + 0.448, y + 0.13), color="ink", width=0.6)
    c.rounded_rect(x - 0.095, y + 0.56, x + 0.095, y + 0.72, 0.03, fill=FAINT, color="ink", width=0.7)


def fill_with(c, x, y, spores=(), rods=(), more=0):
    for k in spores:
        u, v, a = SPORES[k]
        spore(c, x + u, y + v, 0.062, a, width=1.1)
    for k in rods:
        u, v, a = RODS[k]
        cell(c, x + u, y + v, 0.17, 0.065, a)
    if more:
        rs = np.random.RandomState(4)
        pts = []
        for _ in range(20000):
            if len(pts) == more:
                break
            p = rs.uniform(-0.42, 0.42, 2)
            if np.hypot(*p) < 0.39 and p[1] < 0.07 and all(np.hypot(*(p - q)) > 0.078 for q in pts):
                pts.append(p)
                cell(c, x + p[0], y + p[1], 0.105, 0.042, rs.uniform(0, 180), width=0.5)


def flame(c, x, y):
    """Heat below a flask: three wavy lines."""
    for d in (-0.14, 0.0, 0.14):
        c.spline([(x + d, y), (x + d + 0.03, y + 0.05), (x + d - 0.03, y + 0.11), (x + d, y + 0.16)], color="accent", width=1.6)


@figure("b1-08-hay", size=(W, H), aspect="equal",
        alt="Eight round flasks in two rows of four: at the start, heated, hours later, at the end. Both rows begin with rods and ovals, have only ovals after the heating, and some rods again hours later. The upper row was boiled once for ten minutes, and its last flask is dark and full of rods. The lower row is heated for a minute again and again, and its last flask is clear.")
def hay(c):
    c.view(0, W, 0, H)
    for x, words in zip(XS, ("start", "heated", "hours later", "at the end"), strict=True):
        say(c, x, H - 0.12, words)
    for row, y in enumerate(YS):
        last = SHADE if row else GREY
        for k, x in enumerate(XS):
            flask(c, x, y, last if (k == 3 and row == 0) else SHADE)
        fill_with(c, XS[0], y, spores=(0, 2, 3, 4), rods=(0, 1, 2, 4))
        fill_with(c, XS[1], y, spores=(0, 2, 3, 4))
        fill_with(c, XS[2], y, spores=(0, 3), rods=(1, 4))
        for a, b in zip(XS, XS[1:], strict=False):
            c.arrow((a + R + 0.09, y), (b - R - 0.09, y), color="ink", width=1.1)
        flame(c, (XS[0] + XS[1]) / 2, y + 0.07)
    y0, y1 = YS
    fill_with(c, XS[3], y0, more=28)
    for d in (-0.13, 0.13):
        flame(c, (XS[2] + XS[3]) / 2 + d * 0, y1 + 0.07)
    say(c, 0.02, y0 - 0.63, "ten minutes, once", pos="right")
    say(c, 0.02, y1 - 0.61, "one minute, again and again", pos="right")
    say(c, XS[3], y0 - 0.63, "cloudy")
    say(c, XS[3], y1 - 0.61, "clear")
