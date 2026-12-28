"""A1, Chapter 2, fig:a1-02-six-cuts (section 4). Six animals cut across: the layers and the rooms between them."""

import math

import numpy as np

from _a1_02 import beetle, earthworm, fish, flatworm, jellyfish, say, sponge, w
from _layers import OUTER, hollow, inner, jelly, legend, middle, outer, oval
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6
CW = W / 3
YS = (2.62, 1.02)


def tag(c, x, y, name):
    say(c, x - CW / 2 + 0.04, y + 0.76, name, pos="right")


def knife(c, x0, y0, x1, y1):
    c.path([(x0, y0), (x1, y1)], color="ink", width=1.0, dash="dashed")


def cut_sponge(c, x, y):
    base = np.array([(-0.62, -0.42), (-0.64, -0.10), (-0.50, 0.12), (-0.40, 0.30), (-0.30, 0.42), (-0.14, 0.42), (-0.05, 0.26), (0.10, 0.18), (0.30, 0.20), (0.50, 0.10), (0.64, -0.10), (0.62, -0.42), (0.3, -0.45),
                     (-0.3, -0.45)])
    jelly(c, sh.spline(base + (x, y), 8, closed=True), width=1.0)
    main = [(-0.22, 0.46), (-0.22, 0.20), (-0.10, -0.02), (0.02, -0.22)]
    for path, wide in ((main, 0.13), ([(-0.18, 0.05), (-0.34, -0.10), (-0.50, -0.14)], 0.055), ([(-0.06, -0.08), (-0.20, -0.26), (-0.36, -0.34)], 0.055),
                       ([(-0.06, -0.10), (0.16, 0.00), (0.36, 0.06)], 0.055), ([(0.02, -0.20), (0.24, -0.18), (0.48, -0.14)], 0.055), ([(0.02, -0.22), (0.20, -0.33), (0.40, -0.34)], 0.05)):
        c.polygon(sh.tube(sh.spline(np.array(path) + (x, y), 6), wide), fill="white", color=None)
    for u, v in ((-0.50, -0.14), (-0.36, -0.34), (0.36, 0.06), (0.48, -0.14), (0.40, -0.34), (-0.34, -0.10), (0.24, -0.18), (0.16, 0.0), (-0.18, -0.24), (0.20, -0.33)):
        c.polygon(oval(x + u, y + v, 0.052, n=24), fill="white", color="ink", width=0.6, dash="dotted")
    c.arrow((x - 0.22, y + 0.12), (x - 0.22, y + 0.60), width=0.9)
    say(c, x - 0.14, y + 0.58, "water", pos="right")


def dome(x, y, a, up, down, n=50):
    t = np.linspace(0, math.pi, n)
    return np.vstack([np.stack([x + a * np.cos(t), y + up * np.sin(t)], axis=1), np.stack([x - a * np.cos(t), y + down * np.sin(t)], axis=1)[1:-1]])


def cut_jellyfish(c, x, y):
    y -= 0.18
    outer(c, dome(x, y, 0.70, 0.56, 0.10))
    jelly(c, dome(x, y + 0.03, 0.64, 0.475, 0.13))
    # the mouth and its arms
    for m in (1, -1):
        c.polygon(np.array([(m * 0.06, 0.20), (m * 0.06, -0.02), (m * 0.10, -0.24), (m * 0.17, -0.22), (m * 0.13, 0.0), (m * 0.13, 0.16)]) + (x, y), fill=OUTER, color="ink", width=0.6)
        for u in (0.40, 0.50, 0.60):
            c.path([(x + m * u, y + 0.055), (x + m * (u + 0.02), y - 0.08), (x + m * u, y - 0.20)], color="ink", width=0.7)
    p = oval(x, y + 0.25, 0.42, 0.135)
    inner(c, p, oval(x, y + 0.25, 0.36, 0.08))
    c.polygon(np.array([(-0.05, 0.18), (-0.05, -0.05), (0.05, -0.05), (0.05, 0.18)]) + (x, y), fill="white", color=None)
    for m in (1, -1):
        c.path([(x + m * 0.05, y + 0.175), (x + m * 0.05, y - 0.05)], color="ink", width=0.7)
    say(c, x, y + 0.255, "gut")


def cut_flatworm(c, x, y):
    y -= 0.05
    outer(c, oval(x, y, 0.76, 0.27, power=2.4))
    p = oval(x, y, 0.71, 0.22, power=2.4)
    g = oval(x, y, 0.30, 0.145)
    middle(c, p, holes=[g])
    inner(c, g, oval(x, y, 0.23, 0.085))
    say(c, x, y, "gut")


def cut_earthworm(c, x, y):
    y -= 0.06
    outer(c, oval(x, y, 0.60))
    m = oval(x, y, 0.55)
    h = oval(x, y, 0.42)
    middle(c, m, holes=[h])
    hollow(c, h)
    middle(c, oval(x, y + 0.02, 0.255), holes=[oval(x, y + 0.02, 0.21)], width=0.4)
    inner(c, oval(x, y + 0.02, 0.215), oval(x, y + 0.02, 0.15))
    say(c, x, y + 0.02, "gut")
    c.path([(x + 0.31, y - 0.14), (x + 0.60, y - 0.52)], color="ink", width=0.6)
    say(c, x + 0.86, y - 0.60, "cavity", pos="left")


def cut_beetle(c, x, y):
    y -= 0.08
    t = np.linspace(0, math.pi, 40)
    lid = np.stack([0.66 * np.cos(t), 0.50 * np.sin(t) + 0.02], axis=1)
    body = np.vstack([np.stack([0.60 * np.cos(t), 0.33 * np.sin(t)], axis=1), np.stack([-0.60 * np.cos(t), -0.38 * np.sin(t)], axis=1)[1:-1]]) + (x, y)
    outer(c, body, width=2.0)
    room = sh.offset(body, -0.07) if sh.area(body) > 0 else sh.offset(body, 0.07)
    hollow(c, room)
    for m in (1, -1):
        c.spline(sh.resample(lid + (x, y), n=30)[:14] if m > 0 else sh.resample(lid + (x, y), n=30)[16:], color="ink", width=3.0)
        for sg, hi in ((1, 0.17), (-1, 0.20)):
            blk = oval(x + m * 0.37, y + sg * hi * 0.92, 0.10, 0.055, n=30)
            middle(c, blk, step=0.06, size=0.018)
    middle(c, oval(x, y, 0.235, 0.165), holes=[oval(x, y, 0.2, 0.135)])
    inner(c, oval(x, y, 0.21, 0.145), oval(x, y, 0.155, 0.092))
    say(c, x, y, "gut")
    c.path([(x + 0.36, y - 0.02), (x + 0.60, y - 0.48)], color="ink", width=0.6)
    say(c, x + 0.86, y - 0.58, "cavity", pos="left")


def cut_fish(c, x, y):
    y -= 0.06
    o = oval(x, y, 0.40, 0.64, power=2.2)
    outer(c, o)
    m = oval(x, y, 0.36, 0.60, power=2.2)
    room = oval(x, y - 0.27, 0.27, 0.27)
    bone, cord = oval(x, y + 0.12, 0.085, n=30), oval(x, y + 0.27, 0.055, n=30)
    middle(c, m, holes=[room, bone, cord])
    c.polygon(bone, fill="white", color="ink", width=1.8)
    c.polygon(cord, fill=OUTER, color="ink", width=0.6)
    hollow(c, room)
    middle(c, oval(x, y - 0.25, 0.228, 0.175), holes=[oval(x, y - 0.25, 0.195, 0.145)])
    inner(c, oval(x, y - 0.25, 0.20, 0.15), oval(x, y - 0.25, 0.158, 0.105), cells=0.06)
    say(c, x, y - 0.25, "gut")
    c.path([(x + 0.045, y + 0.28), (x + 0.44, y + 0.46)], color="ink", width=0.6)
    say(c, x + 0.45, y + 0.47, "nerves", pos="right")
    c.path([(x + 0.08, y + 0.13), (x + 0.44, y + 0.16)], color="ink", width=0.6)
    say(c, x + 0.45, y + 0.16, "bone", pos="right")
    c.path([(x + 0.10, y - 0.48), (x + 0.44, y - 0.42)], color="ink", width=0.6)
    say(c, x + 0.45, y - 0.42, "cavity", pos="right")


@figure("a1-02-six-cuts", size=(W, H), aspect="equal",
        alt="Six panels, each with a small grey animal, a dashed line for the cut, and the cut face in large. Panel a, sponge: light jelly with branching "
            "water canals, and no layers of skin, muscle or gut. Panel b, jellyfish: a thin outer layer, thick jelly, and an inner layer round the "
            "gut, whose one opening is below. Panel c, flatworm: a flat oval with an outer layer, a middle layer that fills all the room, and the "
            "gut. Panel d, earthworm: a round body with an outer layer, a ring of middle layer, a white cavity, and the gut with its own coat of "
            "middle layer. Panel e, beetle: a thick hard skin under two wing covers, a white cavity with blocks of muscle, and the gut. Panel f, fish: "
            "an upright oval, mostly middle layer, with a bone, a nerve cord above it, and a cavity with the gut below.")
def six(c):
    c.view(0, W, 0, H)
    cells = [(CW * (k % 3) + CW / 2, YS[k // 3]) for k in range(6)]
    names = ("(a)~sponge", "(b)~jellyfish", "(c)~flatworm", "(d)~earthworm", "(e)~beetle", "(f)~fish")
    draws = (cut_sponge, cut_jellyfish, cut_flatworm, cut_earthworm, cut_beetle, cut_fish)
    for (x, y), n, f in zip(cells, names, draws, strict=True):
        tag(c, x, y, n)
        f(c, x, y)
    ix = CW / 2 - 0.30
    for (x, y), f, s, d in zip(cells, (sponge, jellyfish, flatworm, earthworm, beetle, fish), (0.42, 0.36, 0.52, 0.52, 0.36, 0.50), (0.0, 0.0, 0.05, 0.05, -0.1, 0.02), strict=True):
        f(c, x + ix, y + 0.72, s)
        knife(c, x + ix + d, y + 0.87, x + ix + d, y + 0.56)
    for u in (CW, 2 * CW):
        c.segment((u, 0.32), (u, H - 0.03), color="light", width=0.6)
    c.segment((0.02, 1.90), (W - 0.02, 1.90), color="light", width=0.6)
    legend(c, 0.05, 0.12, [("outer", "outer layer", 1.18), ("middle", "middle layer", 1.24), ("inner", "inner layer", 1.18), ("jelly", "jelly", 0.72), ("cavity", "hollow")])
