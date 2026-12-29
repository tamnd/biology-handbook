"""A2, Chapter 11, fig:a2-11-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _a2_11 import BLOOD, CELL, FLUID, GLAND, LYMPH, MUCUS, NUCLEUS, ball, head, line, lobes, oval, rod, say, small, vessel, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.60
BH = 0.96
COLS = [(0.02, 1.62), (1.84, 3.44), (3.66, W - 0.02)]


def leak(c, x, y):
    c.polygon([(x - 0.62, y - 0.26), (x + 0.62, y - 0.26), (x + 0.62, y + 0.26), (x - 0.62, y + 0.26)], fill=FLUID, color=None)
    c.polygon([(x - 0.62, y + 0.02), (x + 0.62, y + 0.02), (x + 0.62, y + 0.20), (x - 0.62, y + 0.20)], fill=BLOOD, color="ink", width=0.9)
    for u in (-0.42, -0.21, 0.0, 0.21, 0.42):
        c.arrow((x + u, y - 0.01), (x + u, y - 0.20), color="water", width=1.6)


def doors(c, x, y):
    vessel(c, [(x - 0.62, y), (x, y), (x + 0.62, y)], (0.28, 0.40, 0.28, 0.40, 0.28, 0.40, 0.28), valves=(0.33, 0.67))
    c.arrow((x - 0.13, y), (x + 0.16, y), color="water", width=2.0)


def walls(c, x, y):
    for r in range(4):
        for k in range(4):
            u = x - 0.45 + 0.31 * k + (0.07 if r % 2 else -0.07)
            c.polygon(sh.capsule(0.29, 0.065, 30) + [u, y - 0.18 + 0.075 * r], fill=tint("membrane", 0.62), color="ink", width=0.6)
    for u in (-0.36, 0.08, 0.40):
        ball(c, x + u, y + 0.125, 0.045)


def eater(c, x, y):
    c.spline(list(sh.union([oval(x - 0.16, y, 0.30, 0.25), sh.tube(sh.spline([(x + 0.02, y + 0.16), (x + 0.20, y + 0.19), (x + 0.34, y + 0.12)], 6), 0.11),
                            sh.tube(sh.spline([(x + 0.02, y - 0.16), (x + 0.20, y - 0.19), (x + 0.34, y - 0.12)], 6), 0.11)], 0.010, 2.0, n=80)), closed=True, fill=CELL, color="ink", width=1.0)
    lobes(c, x - 0.22, y, 0.24)
    rod(c, x + 0.25, y, 0.15, 65)


def bean(c, x, y):
    pts = sh.spline([(0, -0.10), (0.18, -0.17), (0.40, -0.08), (0.40, 0.13), (0.16, 0.24), (-0.16, 0.24), (-0.40, 0.13), (-0.40, -0.08), (-0.18, -0.17)], 10, closed=True)
    for u in (-0.26, 0.26):
        c.path([(x + 1.9 * u, y + 0.27), (x + u, y + 0.12)], color="ink", width=5.0)
        c.path([(x + 1.9 * u, y + 0.27), (x + u, y + 0.12)], color=LYMPH, width=3.6)
    c.path([(x, y - 0.06), (x, y - 0.29)], color="ink", width=5.0)
    c.path([(x, y - 0.06), (x, y - 0.29)], color=LYMPH, width=3.6)
    c.polygon(pts + [x, y], fill=GLAND, color="ink", width=1.0)
    for u, v in ((-0.24, 0.05), (0.0, 0.12), (0.24, 0.05)):
        c.circle((x + u, y + v), 0.072, fill=NUCLEUS, color="dna", width=0.7, n=24)


def crowds(c, x, y):
    rs = sh.rng("crowds")
    for u, n, r in ((-0.38, 3, 0.10), (0.30, 16, 0.24)):
        c.circle((x + u - (0.20 if n == 3 else 0.32), y + 0.20), 0.036, fill=tint("accent", 0.30), color="accent", width=0.7, n=16)
        for k in range(n):
            g, q = 2.4 * k, r * np.sqrt((k + 0.4) / n)
            small(c, x + u + q * np.cos(g) * 1.15, y - 0.02 + q * np.sin(g) * 0.95, 0.052)
    c.arrow((x - 0.18, y - 0.02), (x - 0.02, y - 0.02), color="ink", width=1.3)


GROUPS = [("The fluid", [("1  what stays out", leak), ("2  one-way doors", doors)]), ("The door", [("3  barriers", walls), ("4  cells that eat", eater)]),
          ("The meeting place", [("5  nodes and spleen", bean), ("6  second meeting", crowds)])]


@figure("a2-11-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The fluid: 1 what stays out, 2 one-way doors. The door: 3 barriers, 4 cells that eat. The meeting place: 5 nodes and spleen, 6 second meeting. Arrows "
            "lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    mid = 1.08
    for (x0, x1), (name, boxes) in zip(COLS, GROUPS):
        head(c, (x0 + x1) / 2, 2.40, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.53 - 1.06 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.345, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
