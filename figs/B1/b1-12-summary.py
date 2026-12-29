"""B1, Chapter 12, fig:b1-12-summary (summary.md). No nucleus, a nucleus, no cell."""

import numpy as np

from _b1_12 import CODE, head, phage, ring_rna, say, slipper, square_cell, w, web, yeast  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
EDGES = [(0.02, 1.54), (1.62, 3.46), (3.54, W - 0.02)]


def archaea(c, x):
    square_cell(c, x, 1.40, 0.88, 8)
    say(c, x, 0.56, "salt, heat,")
    say(c, x, 0.34, "cattle, sea")


def nucleus(c, x):
    l, r = x - 0.44, x + 0.44
    yeast(c, l - 0.04, 1.66, 0.42, bud=0.55, angle=35, width=0.8)
    say(c, l, 1.24, "bud")
    web(c, [[(r - 0.36, 1.52), (r - 0.12, 1.58), (r + 0.08, 1.70), (r + 0.34, 1.68)], [(r - 0.08, 1.59), (r + 0.04, 1.82), (r + 0.26, 1.90)]], 0.085, ((0, 0.2), (0, 0.75), (1, 0.6)), width=0.7)
    say(c, r, 1.24, "thread")
    slipper(c, l, 0.74, 0.80, angle=-8, width=0.6, cilia=0.045)
    say(c, l, 0.34, "hunt")
    for k in range(3):
        u = r - 0.33 + 0.225 * k
        c.polygon([(u, 0.58), (u + 0.21, 0.58), (u + 0.21, 0.92), (u, 0.92)], fill="white", color="ink", width=0.8)
        c.polygon([(u + 0.04, 0.64), (u + 0.17, 0.63), (u + 0.16, 0.87), (u + 0.04, 0.86)], fill=tint("membrane", 0.25), color=None)
        c.segment((u + 0.105, 0.58), (u + 0.105, 0.92), color="ink", width=0.5)
    say(c, r, 0.34, "light")


def guests(c, x):
    l, r = x - 0.42, x + 0.34
    phage(c, l, 1.50, 0.0019, width=0.7)
    say(c, r - 0.12, 1.66, "virus", pos="right")
    ring_rna(c, l, 1.16, 0.62, 0.06, angle=6, width=0.9, rungs=11)
    say(c, r - 0.12, 1.16, "viroid", pos="right")
    p = np.array([(-0.24, 0.05), (-0.10, 0.12), (0.06, 0.10), (0.20, 0.13), (0.24, 0.03), (0.10, -0.01), (-0.06, 0.03), (-0.20, -0.02), (-0.16, -0.11), (0.0, -0.08), (0.14, -0.12), (0.26, -0.10)])
    c.spline(sh.spline(p, 10) + (l, 0.74), color="protein", width=2.2, cap="round")
    say(c, r - 0.12, 0.74, "prion", pos="right")
    c.path([(x - 0.74, 0.50), (x + 0.74, 0.50)], color="muted", width=0.8)
    say(c, x, 0.32, "needs a cell")


@figure("b1-12-summary", size=(W, H), aspect="equal",
        alt="Three panels. No nucleus: a square archaeon, with the words salt, heat, cattle and sea. A nucleus: a yeast, a mould thread, a slipper animalcule and a "
            "glass box, with the words bud, thread, hunt and light. No cell: a phage, a ring of RNA and a folded protein, with the words virus, viroid and prion, and "
            "below them the line needs a cell.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("No nucleus", "A nucleus", "No cell"), (archaea, nucleus, guests), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
