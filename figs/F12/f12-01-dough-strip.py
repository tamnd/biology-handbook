"""F12, Chapter 1, fig:f12-01-dough-strip (02-a-net-and-an-oven.md). Six steps from flour to loaf, each with an enlarged round view."""

import numpy as np

from _f12_01 import CLEAR, CRUMB, CRUST, GREY, PALE, bowl, closed, line, loaf, oval, say, slice_, view, w, yeast
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 6
W, H = w(1), 2.90
PW, PH = W / 3, 1.45
R = 0.44
RING = [90 + 72 * i for i in range(5)]          # the places of the five bubbles, in degrees
SLOT = [54 + 72 * i for i in range(5)]          # the places of the yeast cells, between the bubbles


def at(x, y, r, deg):
    return x + r * np.cos(np.radians(deg)), y + r * np.sin(np.radians(deg))


def bubbles(c, x, y, ring, r, fill="white", width=0.8):
    for d in RING:
        c.polygon(oval(*at(x, y, ring, d), r), fill=fill, color="ink", width=width)


def cells(c, x, y, n, ring, r=0.055, dead=False):
    for i, d in enumerate([SLOT[k] for k in (0, 2, 4, 1, 3)[:n]]):
        yeast(c, *at(x, y, ring, d), r, bud=False, dead=dead, k=0.7)


def net(c, x, y, r):
    """Two sets of wavy lines, for the net of proteins."""
    for k, tilt in enumerate((25, -35)):
        a = np.radians(tilt)
        for u in np.linspace(-0.72, 0.72, 5) * r:
            h = np.sqrt(r * r - u * u) * 0.96
            t = np.linspace(-h, h, 26)
            v = u + 0.012 * np.sin(t * 40 + 3 * u + k)
            c.path(np.stack([x + t * np.cos(a) - v * np.sin(a), y + t * np.sin(a) + v * np.cos(a)], axis=1), color=GREY, width=0.45)


def dome(x, y, wide, up, down):
    """A lump of dough in a bowl with its rim at y: it reaches `up` above and `down` below the height y."""
    t = np.linspace(0, 2 * np.pi, 60, endpoint=False)
    s = np.sin(t)
    return np.stack([x + wide / 2 * np.cos(t), y + np.where(s > 0, up * s, down * s)], axis=1)


@figure("f12-01-dough-strip", size=(W, H), aspect="equal",
        alt="Six panels, each with the dough at the left and an enlarged round view at the right. Panel a, flour: a heap in a bowl; starch grains and three yeast cells. "
            "Panel b, kneaded: a small ball; a few small bubbles, net lines, three yeast cells. Panel c, resting: a larger ball; larger bubbles, four yeast cells. "
            "Panel d, risen: dough above the rim; large bubbles with thin walls, five yeast cells. Panel e, oven: a loaf between glowing bars; the bubbles larger still, "
            "grey dead yeast cells. Panel f, loaf: a cut loaf; firm walls and open holes.")
def dough_strip(c):
    c.view(0, W, 0, H)
    names = ["(a)~flour", "(b)~kneaded", "(c)~resting", "(d)~risen", "(e)~oven", "(f)~loaf"]
    for i, name in enumerate(names):
        x0, y0 = PW * (i % 3), H - PH * (i // 3 + 1)
        say(c, x0 + 0.04, y0 + PH - 0.13, name, pos="right")
        lx, ly = x0 + 0.37, y0 + 0.66                       # the bowl, with its rim at ly
        vx, vy = x0 + 1.24, y0 + 0.62                       # the round view
        view(c, vx, vy, R, fill=CLEAR if i == 0 else CRUMB)
        if i < 4:
            wide, up, down = [(0.50, 0, 0), (0.44, -0.10, 0.30), (0.58, 0.02, 0.31), (0.62, 0.24, 0.32)][i]
            if i == 0:
                c.polygon(closed((lx - 0.25, ly - 0.17), (lx - 0.10, ly - 0.05), (lx, ly + 0.08), (lx + 0.12, ly - 0.05), (lx + 0.25, ly - 0.17), (lx + 0.13, ly - 0.29), (lx - 0.13, ly - 0.29)),
                          fill="white", color="ink", width=0.9)
            elif i == 1:
                c.polygon(oval(lx, ly - 0.17, 0.20, 0.13), fill=CRUMB, color="ink", width=1.0)
            else:
                c.polygon(dome(lx, ly - (0.10 if i == 2 else 0.02), wide, up + (0.10 if i == 2 else 0.02), down - (0.10 if i == 2 else 0.02)), fill=CRUMB, color="ink", width=1.0)
            bowl(c, lx, ly, 0.68, 0.34)
        elif i == 4:
            loaf(c, lx, ly - 0.24, 0.62, 0.42)
            for v in (ly + 0.34, ly - 0.36):
                c.path([(lx - 0.33, v), (lx + 0.33, v)], color="accent", width=2.4)
        else:
            slice_(c, lx, ly - 0.32, 0.68, 0.60)
        if i == 0:
            rs = sh.rng("starch")
            spots = [(0.0, 0.30), (0.20, 0.24), (-0.22, 0.22), (-0.31, 0.04), (0.31, 0.06), (0.10, 0.10), (-0.10, 0.06), (0.0, -0.13), (-0.24, -0.15), (0.24, -0.13), (0.10, -0.31), (-0.13, -0.31)]
            for u, v in spots:
                c.polygon(oval(vx + u, vy + v, 0.075 + 0.02 * rs.rand(), 0.065 + 0.012 * rs.rand()), fill="white", color=GREY, width=0.8)
            for u, v in ((-0.115, 0.335), (0.215, 0.045), (-0.115, -0.21)):
                yeast(c, vx + u, vy + v, 0.055, bud=False, k=0.7)
        elif i == 1:
            net(c, vx, vy, R)
            bubbles(c, vx, vy, 0.25, 0.045)
            cells(c, vx, vy, 3, 0.28)
        elif i == 2:
            net(c, vx, vy, R)
            bubbles(c, vx, vy, 0.25, 0.092)
            cells(c, vx, vy, 4, 0.33)
        elif i == 3:
            bubbles(c, vx, vy, 0.245, 0.135)
            cells(c, vx, vy, 5, 0.355)
        elif i == 4:
            bubbles(c, vx, vy, 0.262, 0.152)
            cells(c, vx, vy, 5, 0.378, 0.05, dead=True)
        else:
            for d in RING:                                  # the openings between neighbours
                p, q = at(vx, vy, 0.262, d), at(vx, vy, 0.262, d + 72)
                if d != RING[3]:
                    c.path([p, q], color="ink", width=8.4)
            bubbles(c, vx, vy, 0.262, 0.146, width=1.8)
            for d in RING:
                p, q = at(vx, vy, 0.262, d), at(vx, vy, 0.262, d + 72)
                if d != RING[3]:
                    c.path([p, q], color="white", width=6.0)
