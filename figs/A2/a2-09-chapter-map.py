"""A2, Chapter 9, fig:a2-09-chapter-map (index.md). Six sections: one start and three branches."""

import numpy as np

from _a2_09 import PLASMA, disc, edge_on, head, heap, say, threads, tube, vessel, w
from bhb.figlib import figure, tint

W, H = w(1), 3.40


def many(c, x, y):
    for k, (u, v) in enumerate(((-0.42, 0.02), (-0.14, 0.05), (0.14, 0.0), (0.42, 0.04))):
        (disc if k % 2 == 0 else edge_on)(c, x + u, y + v, 0.14)


def iron(c, x, y):
    disc(c, x - 0.30, y, 0.20)
    for u, v in ((0.12, 0.10), (0.30, -0.06), (0.46, 0.11)):
        c.circle((x + u - 0.035, y + v), 0.045, fill=tint("water", 0.4), color="water", width=0.7)
        c.circle((x + u + 0.035, y + v), 0.045, fill=tint("water", 0.4), color="water", width=0.7)


def cut(c, x, y):
    vessel(c, x - 0.60, x + 0.60, y - 0.13, y + 0.07, (x - 0.10, x + 0.10), thick=0.07)
    heap(c, [(x - 0.06, y + 0.08), (x + 0.06, y + 0.10), (x, y + 0.02)], 0.045, arms=5)
    for u in (-0.38, 0.36):
        disc(c, x + u, y - 0.03, 0.075)


def net(c, x, y):
    threads(c, x - 0.52, x + 0.52, y - 0.17, y + 0.17, 13, seed=4, width=0.8)
    for u, v in ((-0.28, 0.03), (0.05, -0.05), (0.33, 0.04)):
        disc(c, x + u, y + v, 0.085)


def table(c, x, y):
    marks = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
    for i, row in enumerate(marks):
        for j, m in enumerate(row):
            p = (x - 0.32 + 0.32 * j, y + 0.13 - 0.13 * i)
            c.circle(p, 0.052, fill="energy" if m else tint("energy", 0.78), color="energy", width=0.6)


@figure("a2-09-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes, each with a small picture. The tube: 1 layers. The red cell: 2 made without a pause, 3 iron and oxygen. The cut: 4 the first "
            "minute, 5 threads. Whose blood: 6 the table of 1901. Arrows lead from the tube to the red cell, to the cut and to the table.")
def chapter_map(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.02, 0.95, 1.22, 2.45, 0.08, color="muted", width=0.8, fill="white")
    head(c, 0.62, 2.62, "The tube")
    tube(c, 0.62, 1.34, 0.30, [(0.36, tint("energy", 0.10)), (0.40, PLASMA)], over=0.12)
    say(c, 0.62, 1.12, "1  layers")
    rows = [(2.86, "The red cell", [("2  made without a pause", many), ("3  iron and oxygen", iron)]), (1.70, "The cut", [("4  the first minute", cut), ("5  threads", net)]),
            (0.54, "Whose blood?", [("6  the table of 1901", table)])]
    for y, name, boxes in rows:
        head(c, 1.98, y + 0.46, name, pos="right")
        for k, (words, icon) in enumerate(boxes):
            x0 = 1.98 + 1.68 * k
            c.rounded_rect(x0, y - 0.48, x0 + 1.60, y + 0.31, 0.08, color="muted", width=0.8, fill="white")
            icon(c, x0 + 0.80, y + 0.06)
            say(c, x0 + 0.80, y - 0.33, words)
        c.arrow((1.28, 1.70 + 0.12 * (y - 1.70)), (1.92, y - 0.08), color="ink", width=1.5)
