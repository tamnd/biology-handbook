"""B1, Chapter 10, fig:b1-10-summary (summary.md). The witness, the three groups, and life beyond the dish."""

import math

import numpy as np

from _b1_10 import GREY, MID, PALE, SHADE, armed, head, nucleated, oval, rod, say, tt, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]


def witness(c, x):
    y = 1.60
    c.polygon(oval(x, y + 0.13, 0.46, 0.27), fill=PALE, color="ink", width=0.9)
    c.polygon(oval(x, y - 0.22, 0.40, 0.17), fill="white", color="ink", width=0.9)
    t = np.linspace(0, 1, 260)
    c.path(np.stack([x - 0.26 + 0.52 * t + 0.035 * np.sin(2 * math.pi * 9 * t), y - 0.22 + 0.08 * np.cos(2 * math.pi * 6.5 * t)], axis=1), color="accent", width=1.3)
    rows = ("GUAAUACG", "GUAACACC", "GUAAUUCC")  # E. coli, the rod from the sludge and human, from the figure b1-10-same-stretch
    s, x0 = 0.115, x - 0.115 * 3.5
    for k in range(8):
        if len({r[k] for r in rows}) == 1:
            c.rounded_rect(x0 + s * (k - 0.5), 0.62, x0 + s * (k + 0.5) + 0.004, 1.18, 0.0, fill=SHADE, color=None)
    for j, r in enumerate(rows):
        for k, q in enumerate(r):
            tt(c, x0 + s * k, 1.08 - 0.18 * j, q)
    say(c, x, 0.34, "one molecule")
    say(c, x, 0.16, "in all cells")


def groups(c, x):
    ys = (1.86, 1.32, 0.78)
    n, r = (x - 0.38, (ys[1] + ys[2]) / 2), (x - 0.62, (ys[0] + (ys[1] + ys[2]) / 2) / 2)
    t = x - 0.10
    c.segment((x - 0.76, r[1]), r, width=1.4)
    c.segment((r[0], ys[0]), (r[0], n[1]), width=1.4)
    c.segment((r[0], ys[0]), (t, ys[0]), width=1.4)
    c.segment((r[0], n[1]), n, width=1.4)
    c.segment((n[0], ys[1]), (n[0], ys[2]), width=1.4)
    for y in ys[1:]:
        c.segment((n[0], y), (t, y), width=1.4)
    rod(c, x + 0.30, ys[0], 0.50, 0.19, 0, fill=MID)
    rod(c, x + 0.32, ys[1], 0.54, 0.10, 0, bend=0.06, fill=PALE)
    nucleated(c, x + 0.32, ys[2], 0.60)
    say(c, x, 0.34, "bacteria, archaea,")
    say(c, x, 0.16, "eukaryotes")


def beyond(c, x):
    y = 1.76
    c.polygon(sh.spline([(x - 0.50, y + 0.28), (x - 0.62, y + 0.10), (x - 0.70, y - 0.08), (x - 0.50, y - 0.24), (x - 0.30, y - 0.08), (x - 0.38, y + 0.10), (x - 0.50, y + 0.28)], 8), fill=tint("muted", 0.88), color="ink", width=1.0)
    for u, v, a in ((-0.07, -0.04, 30), (0.07, -0.05, 100), (0.0, -0.16, 160), (0.0, 0.06, 60)):
        rod(c, x - 0.50 + u, y + v, 0.10, 0.045, a, fill=GREY, width=0.4)
    c.arrow((x - 0.22, y), (x + 0.14, y), width=1.4)
    for r in (0.20, 0.235):
        c.circle((x + 0.46, y), r, color="accent", width=1.4)
    for k in range(16):
        a = 2 * math.pi * k / 16
        d = np.array([math.cos(a), math.sin(a)])
        c.segment(np.array([x + 0.46, y]) + 0.20 * d, np.array([x + 0.46, y]) + 0.235 * d, color="accent", width=0.9)
    armed(c, x - 0.14, 0.98, 0.72)
    c.text((x + 0.46, 0.98), r"\strut\textbf{?}")
    say(c, x, 0.34, "genomes first,")
    say(c, x, 0.16, "cells later")


@figure("b1-10-summary", size=(W, H), aspect="equal",
        alt="Three framed panels. The witness: a ribosome with a long folded strand in its small part, and below it three short rows of letters with shaded columns. Three groups: a small "
            "tree with a rod for bacteria, a rod for archaea and a cell with a nucleus for eukaryotes. Beyond the dish: a drop of water, an arrow and a ring of DNA, and below it a cell "
            "with long arms and a question mark.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The witness", "Three groups", "Beyond the dish"), (witness, groups, beyond), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, fill="white", color="muted", width=0.9)
        head(c, (x0 + x1) / 2, H - 0.18, name)
        draw(c, (x0 + x1) / 2)
