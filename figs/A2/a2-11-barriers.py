"""A2, Chapter 11, fig:a2-11-barriers (Section 3). Three walls against germs: skin, windpipe, stomach."""

import numpy as np

from _a2_11 import MUCUS, SKIN, TISSUE, ball, broken, lead, line, oval, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
M, T = 1.65, 2.55
DEAD = tint("membrane", 0.62)


def flake(c, x, y, long, angle=0.0):
    c.polygon(sh.place(sh.capsule(long, 0.075, 60), (x, y), angle), fill=DEAD, color="ink", width=0.7)


def cells(c, y0, y1, n, fill):
    """A row of upright cells with a nucleus each, on a thin base layer."""
    d = M / n
    for k in range(n):
        c.rounded_rect(k * d + 0.008, y0, (k + 1) * d - 0.008, y1, 0.05, fill=fill, color="ink", width=0.8)
        c.polygon(oval((k + 0.5) * d, y0 + 0.28 * (y1 - y0), 0.075, 0.10, 0, 24), fill=tint("dna", 0.45), color="dna", width=0.7)
    c.segment((0, y0 - 0.03), (M, y0 - 0.03), color="membrane", width=2.2)


@figure("a2-11-barriers", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three cut panels. Panel a, skin: a stack of flat dead cells on top, living cells below, and three round bacteria on the surface; one flake with a bacterium on it comes off. Panel b, windpipe: a row "
            "of cells with short hairs, a layer of mucus on the hairs, a bacterium and a dust grain stuck in it, and an arrow that shows the mucus moving up to the throat. Panel c, stomach: a wall of cells "
            "covered with a thick mucus, acid above it with the number pH 2, and broken bacteria in the acid.")
def barriers(a, b, d):
    for c, words in ((a, "skin"), (b, "windpipe"), (d, "stomach")):
        c.view(0, M, 0, T)
        c.caption = words
    # a: the skin
    rs = sh.rng("skin")
    for r in range(3):
        n = (5, 5, 4)[r]
        for k in range(n):
            x, y = (k + 0.5) * M / n + rs.uniform(-0.02, 0.02), (0.35, 0.58, 0.80)[r]
            v = (0.125, 0.11, 0.085)[r]
            a.polygon(oval(x, y, M / n / 2 * 0.95, v, 0, 30), fill=tint("dna", 0.88), color="ink", width=0.8)
            a.polygon(oval(x, y, 0.06, v * 0.42, 0, 20), fill=tint("dna", 0.45), color="dna", width=0.7)
    for r in range(6):
        for k in range(-1, 4):
            x = k * 0.56 + (0.28 if r % 2 else 0.06) + 0.10
            u0, u1 = max(x - 0.27, 0.0), min(x + 0.27, M)
            if u1 - u0 > 0.1:
                flake(a, (u0 + u1) / 2, 0.94 + 0.088 * r, u1 - u0)
    for x in (0.25, 0.62):
        ball(a, x, 1.482, 0.058)
    flake(a, 1.22, 1.72, 0.54, 24)
    ball(a, 1.17, 1.80, 0.058)
    a.path(sh.spline([(1.40, 1.92), (1.52, 2.03), (1.55, 2.20)], 8), color="ink", width=1.3, arrow="->")
    say(a, 0.02, 2.36, "bacteria", pos="right")
    lead(a, (0.25, 2.24), (0.25, 1.55))
    say(a, 0.62, 2.10, "flake", pos="right")
    lead(a, (0.86, 1.98), (1.02, 1.68))
    a.rounded_rect(0.36, 1.07, 1.30, 1.27, 0.05, fill="white", color=None)
    say(a, 0.83, 1.17, "dead cells")
    a.segment((0, 0.21), (M, 0.21), color="membrane", width=2.2)
    say(a, M / 2, 0.09, "living cells")
    # b: the windpipe
    cells(b, 0.24, 0.94, 6, tint("water", 0.80))
    b.polygon([(0, 1.12), (M, 1.12), (M, 1.52), (0, 1.52)], fill=MUCUS, color=None)
    b.path([(0, 1.52), (M, 1.52)], color="ink", width=0.9)
    b.path([(0, 1.12), (M, 1.12)], color="wall", width=0.6)
    for k in range(36):
        x = (k + 0.5) * M / 36
        s = 0.05 * np.sin(k * 0.55)
        line(b, (x, 0.95), (x + s * 0.4, 1.05), (x + s + 0.01, 1.16), color="ink", width=0.8)
    rod(b, 0.42, 1.35, 0.17, 25)
    b.polygon(sh.place(sh.blob(0.085, 0.07, rough=0.25, rs=sh.rng("dust"), n=9), (1.18, 1.32)), fill=tint("ink", 0.45), color="ink", width=0.8)
    b.arrow((0.40, 1.72), (1.30, 1.72), color="ink", width=2.0)
    say(b, M / 2, 1.92, "up to the throat")
    say(b, 0.02, 2.36, "mucus", pos="right")
    lead(b, (0.18, 2.24), (0.18, 1.42))
    say(b, 1.63, 2.36, "dust", pos="left")
    lead(b, (1.44, 2.24), (1.44, 1.60), (1.24, 1.36))
    say(b, M / 2, 0.09, "cells with short hairs")
    # c: the stomach
    d.polygon([(0, 1.0), (M, 1.0), (M, T), (0, T)], fill=tint("rna", 0.80), color=None)
    cells(d, 0.24, 0.80, 6, tint("membrane", 0.86))
    top = sh.spline([(0, 1.24), (0.35, 1.29), (0.80, 1.22), (1.25, 1.29), (M, 1.24)], 10)
    d.polygon(np.vstack([[(0, 0.80)], top, [(M, 0.80)]]), fill=MUCUS, color=None)
    d.path(top, color="ink", width=0.9)
    say(d, M / 2, 1.02, "thick mucus")
    say(d, M / 2, 0.09, "wall of cells")
    say(d, M / 2, 2.36, "acid, pH 2")
    broken(d, 0.42, 1.62, 0.32, 20)
    broken(d, 1.20, 1.76, 0.32, -25)
    broken(d, 0.62, 2.06, 0.30, 70)
