"""A1, Chapter 4, fig:a1-04-opening-plate (index.md). A breadcrumb sponge, a sea gooseberry and Trichoplax. Our own drawing,
not to one scale."""

import numpy as np

from _a1_04 import CLEAR, CODE, at, chimney, comb_rows, egg, lines, tentacle, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
GREEN = tint("plastid", 0.5)


def sponge(c):
    rock = sh.spline(np.array([(0.08, 0.55), (0.1, 0.85), (0.45, 1.08), (1.0, 1.15), (1.6, 1.05), (1.95, 0.85), (2.02, 0.55)]), n=8)
    c.polygon(rock, fill=tint("muted", 0.6), color="ink", width=0.9)
    for x, y, h, r, lean in ((0.55, 1.35, 0.55, 0.12, -0.08), (1.45, 1.35, 0.6, 0.13, 0.08), (0.95, 1.4, 0.95, 0.15, 0.02),
                             (0.3, 1.15, 0.42, 0.1, -0.05), (1.75, 1.1, 0.42, 0.1, 0.06)):
        chimney(c, x, y, h, r, GREEN, lean)
    body = sh.spline(np.array([(0.08, 0.92), (0.12, 1.2), (0.42, 1.42), (0.75, 1.5), (1.0, 1.52), (1.3, 1.48), (1.65, 1.36), (1.93, 1.15),
                               (1.98, 0.9), (1.7, 0.95), (1.3, 1.05), (1.0, 1.07), (0.7, 1.05), (0.35, 0.95)]), n=6, closed=True)
    c.polygon(body, fill=GREEN, color=None)
    c.path(body, color="ink", width=0.8, closed=True)
    rs = np.random.RandomState(4)
    n = 0
    while n < 130:
        x, y = rs.uniform(0.12, 1.94), rs.uniform(0.95, 1.5)
        k = np.argmin(np.hypot(*(body - (x, y)).T))
        inside = sum(1 for i in range(len(body)) if (body[i][1] > y) != (body[i - 1][1] > y)
                     and x < body[i][0] + (y - body[i][1]) * (body[i - 1][0] - body[i][0]) / (body[i - 1][1] - body[i][1])) % 2
        if inside and np.hypot(*(body[k] - (x, y))) > 0.035:
            c.circle((x, y), 0.009, color=None, fill="ink", n=8)
            n += 1


def gooseberry(c, x, y, s):
    tentacle(c, x, y, s, [(-0.2, 0.1), (-0.47, 0.05), (-0.55, -0.3), (-0.42, -0.75), (-0.52, -1.25)], threads=13, side=-1)
    tentacle(c, x, y, s, [(0.2, 0.1), (0.47, 0.05), (0.54, -0.35), (0.42, -0.72), (0.5, -1.15)], threads=13, side=1)
    c.polygon(at(egg(), x, y, s), fill=tint(CLEAR, 0.82), color="ink", width=0.9)
    c.path(at(sh.spline(np.array([(-0.03, -0.49), (-0.05, -0.3), (-0.08, -0.12), (0, 0.02), (0.08, -0.12), (0.05, -0.3), (0.03, -0.49)]), n=6), x, y, s),
           color="muted", width=0.7)
    comb_rows(c, x, y, s, rungs=19, color="accent", width=1.1, lo=-0.3)


def flat(c, x, y):
    c.polygon([(x - 0.78, y - 0.55), (x + 0.55, y - 0.55), (x + 0.72, y + 0.55), (x - 0.61, y + 0.55)], fill=tint("light", 0.7), color="ink", width=0.8)
    c.polygon(at(sh.blob(0.42, 0.33, 0.2, np.random.RandomState(8), n=90, modes=(2, 7)), x - 0.03, y), fill=tint("muted", 0.45), color="ink", width=0.9)
    rs = np.random.RandomState(2)
    for _ in range(60):
        t, q = rs.uniform(0, 2 * np.pi), 0.8 * rs.uniform() ** 0.5
        c.circle((x - 0.05 + 0.4 * q * np.cos(t), y - 0.02 + 0.28 * q * np.sin(t)), 0.009, color=None, fill="ink", n=8)


@figure("a1-04-opening-plate", size=(W, H), aspect="equal",
        alt="A sponge with five chimneys on a rock; a clear egg-shaped comb jelly with rows of plates and two long tentacles; a"
            " flat animal with a wavy edge on a glass plate. Labels: breadcrumb sponge, sea gooseberry, Trichoplax.")
def opening_plate(c):
    c.view(0, W, 0, H)
    sponge(c)
    gooseberry(c, 2.88, 2.68, 1.25)
    flat(c, 4.51, 1.75)
    lines(c, 1.05, 0.33, ["breadcrumb sponge,", "5 to 20 cm"])
    lines(c, 2.88, 0.33, ["sea gooseberry,", "a comb jelly"])
    lines(c, 4.5, 0.33, ["\\textit{Trichoplax},", "1 to 3 mm"])
