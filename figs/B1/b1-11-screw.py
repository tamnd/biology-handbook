"""B1, Chapter 11, fig:b1-11-screw (06-spirals-gliders-and-hunters.md). The end of a spirochaete cut open, and the way of one turn in jelly and in water."""

import math

import numpy as np

from _b1_11 import GREY, WATER, lead, say, screw_line, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.55
PANELS = 3
JELLY = tint("wall", 0.72)


@figure("b1-11-screw", size=(W, H), aspect="equal",
        alt="Three panels. Panel a: one end of a spirochaete, cut open. A wavy cell body, a thin outer membrane around it, and between them a flagellum that starts at a small motor near the tip. "
            "Panel b: a screw in jelly after one turn. It has moved forward by nearly one distance between threads. Panel c: the same screw in water. It has moved by about a third of that distance. Double arrows mark the two distances.")
def screw(c):
    c.view(0, W, 0, H)
    # (a)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    s = np.linspace(0, 1, 90)
    line = np.stack([0.05 + 1.92 * s, 1.36 + 0.15 * np.sin(2 * math.pi * 1.35 * s + 2.6)], axis=1)
    n = len(line)
    outer, inner = (sh.tube(line, d)[:2 * n + 5] for d in (0.43, 0.21))
    c.polygon(outer, fill=tint("membrane", 0.86), color=None)
    c.polygon(inner, fill=GREY, color=None)
    c.path(outer, color="membrane", width=1.4)
    c.path(inner, color="ink", width=1.2)
    up = sh.offset(line, 0.16)
    if up[40][1] < line[40][1]:
        up = sh.offset(line, -0.16)
    c.path(up[14:81], color="accent", width=2.0)
    m = up[81]
    c.circle(tuple(m), 0.050, fill="accent", color="ink", width=0.8)
    lead(c, (1.80, 1.98), (m[0], m[1] + 0.06))
    say(c, 1.80, 2.10, "motor")
    lead(c, (0.78, 1.98), tuple(up[34]))
    say(c, 0.78, 2.10, "flagellum")
    lead(c, (0.52, 0.76), tuple(line[22]))
    say(c, 0.52, 0.64, "cell body")
    edge = (sh.offset(line, -0.215) if sh.offset(line, 0.215)[40][1] > line[40][1] else sh.offset(line, 0.215))[62]
    lead(c, (1.42, 0.76), tuple(edge))
    say(c, 1.42, 0.64, "outer membrane")
    # (b) and (c)
    say(c, 2.36, H - 0.12, "(b)", pos="right")
    say(c, 2.36, 1.05, "(c)", pos="right")
    p = 0.42
    for name, y0, fill, part in (("jelly", 1.36, JELLY, 0.92), ("water", 0.16, WATER, 0.30)):
        x0, x1 = 2.62, W - 0.02
        c.polygon([(x0, y0), (x1, y0), (x1, y0 + 0.98), (x0, y0 + 0.98)], fill=fill, color="ink", width=0.7)
        say(c, x0 + 0.06, y0 + 0.86, name, pos="right")
        y = y0 + 0.37
        a = x0 + 0.16
        c.path(screw_line((a, y), (a + 1.68, y), p, 0.10), color=tint("ink", 0.55), width=1.2, dash="dashed")
        c.path(screw_line((a + part * p, y), (a + part * p + 1.68, y), p, 0.10), color="ink", width=2.4)
        e = a + 1.68
        for q in (e, e + part * p):
            c.path([(q, y + 0.13), (q, y + 0.32)], color="accent", width=0.7)
        if part > 0.5:
            c.arrow((e + 0.13, y + 0.26), (e, y + 0.26), color="accent", width=1.2)
            c.arrow((e + 0.13, y + 0.26), (e + part * p, y + 0.26), color="accent", width=1.2)
        else:
            c.arrow((e - 0.16, y + 0.26), (e, y + 0.26), color="accent", width=1.2)
            c.arrow((e + part * p + 0.16, y + 0.26), (e + part * p, y + 0.26), color="accent", width=1.2)
