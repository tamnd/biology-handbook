"""B1, Chapter 7, fig:b1-07-summary (summary.md). The five answers for the made-up cup on one scale, and what lies between them."""

import math

from _b1_07 import SHADE, Scale, cell, dish, frame, head, say, tube, w
from bhb.figlib import figure

W, H = w(1), 3.5
STEP = 0.60


def plate(c, x, y):
    dish(c, x, y, 0.20)
    for k in range(5):
        c.circle((x + 0.11 * math.cos(1.3 * k), y + 0.11 * math.sin(1.3 * k)), 0.024, fill="accent", color=None)


def dyes(c, x, y):
    cell(c, x, y + 0.09, 0.34, 0.13, 0, fill="accent")
    cell(c, x, y - 0.10, 0.34, 0.13, 0, fill="white", color="muted")


def grid(c, x, y):
    for u in (-0.18, -0.06, 0.06, 0.18):
        c.segment((x + u, y - 0.18), (x + u, y + 0.18), color="muted", width=0.7)
        c.segment((x - 0.18, y + u), (x + 0.18, y + u), color="muted", width=0.7)
    for px, py, a in ((-0.09, 0.09, 30), (0.10, 0.01, -40), (-0.04, -0.11, 5)):
        cell(c, x + px, y + py, 0.13, 0.055, a, fill="accent", width=0.5)


def genes(c, x, y):
    cell(c, x, y, 0.42, 0.20, 0, fill=SHADE)
    for u in (-0.08, 0.0, 0.08):
        c.segment((x + u, y - 0.05), (x + u, y + 0.05), color="ink", width=1.8)


def light(c, x, y):
    tube(c, x, y, 0.16, 0.42)
    c.arrow((x - 0.28, y - 0.03), (x + 0.28, y - 0.03), color="accent", width=1.0)


ROWS = (("Plate", 4_000, "4,000", plate), ("Two dyes", 780_000, "780,000", dyes), ("Grid", 1_200_000, "1,200,000", grid), ("Gene copies", 2_500_000, "2,500,000", genes),
        ("Light", 10_000_000, "fewer than 10,000,000", light))


@figure("b1-07-summary", size=(W, H), aspect="equal",
        alt="Five rows on a scale in powers of ten, from 1,000 to 100 million in a millilitre. Each row begins with a small picture. Plate, a dish with "
            "spots: 4,000. Two dyes, a filled and an open rod: 780,000. Grid, a square net with rods: 1,200,000. Gene copies, a rod with bars: 2,500,000. "
            "Light, a tube with a beam: an arrow that points left from 10,000,000, with the words fewer than. Dotted steps between plate and dyes are "
            "labelled at rest, slow, wrong food, clumps; between dyes and grid torn cells; between grid and gene copies several copies in a cell.")
def summary(c):
    c.view(0, W, 0, H)
    floor, top = 0.50, 3.20
    sx, sy = Scale(1e3, 1e8, 1.72, 5.14, log=True), Scale(0, 1, floor, H - 0.06)
    ys = [top - STEP * k for k in range(5)]
    for (name, value, words, icon), y in zip(ROWS, ys, strict=True):
        icon(c, 0.30, y)
        head(c, 0.64, y, name, pos="right")
        if name == "Light":
            c.arrow((sx(value), y), (sx(value) - 0.62, y), color="accent", width=2.0)
            c.segment((sx(value), y - 0.08), (sx(value), y + 0.08), color="accent", width=2.0)
            say(c, sx(value) - 0.70, y, words, pos="left")
        else:
            c.circle((sx(value), y), 0.06, fill="accent", color="ink", width=0.7)
            say(c, sx(value) + 0.11, y, words, pos="right")
    for k, words in enumerate(("at rest, slow, wrong food, clumps", "torn cells", "several copies in a cell")):
        a, b = sx(ROWS[k][1]), sx(ROWS[k + 1][1])
        m = (ys[k] + ys[k + 1]) / 2
        c.path([(a, ys[k] - 0.08), (a, m), (b, m), (b, ys[k + 1] + 0.08)], color="muted", width=1.0, dash="dotted")
        if k == 0:
            say(c, b - 0.08, m - 0.13, words, pos="left")
        else:
            say(c, a - 0.08, m, words, pos="left")
    frame(c, sx, sy, [(10 ** k, f"$10^{k}$") for k in range(3, 9)], [])
    say(c, (sx.p0 + sx.p1) / 2, 0.13, "in a millilitre of the cup")
