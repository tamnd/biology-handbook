"""F5, Chapter 1, fig:f5-01-boxes-across-scales (08-boxes-across-scales.md). The same signs for channels, for messenger RNA
and protein, for people on a ship and for places in a wood. The small drawings are not to scale."""

import numpy as np

from _f5_01 import CODE, ILL, NOT_YET, OVER, box, flow, lines, push, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.6
GREEN, BROWN = "plastid", "membrane"


def skin(c, x, y):
    for m in (-1, 1):
        for k in range(13):
            if k in (3, 4, 8, 9):
                continue
            p = x - 0.42 + 0.07 * k
            c.circle((p, y + m * 0.11), 0.03, color=None, fill=BROWN, n=10)
            c.segment((p, y + m * 0.085), (p, y + m * 0.01), color=BROWN, width=0.7)
    for p, gap in ((x - 0.175, 0.0), (x + 0.175, 0.03)):
        for m in (-1, 1):
            c.rounded_rect(p + min(0, m * 0.065) + m * gap, y - 0.17, p + max(0, m * 0.065) + m * gap, y + 0.17, 0.03, color="ink", width=0.8,
                           fill=tint("signal", 0.35))


def cell(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.19, x + 0.42, y + 0.19, 0.19, color="ink", width=1.0, fill=tint("water", 0.85))
    t = np.linspace(0, 1, 24)
    for a, b, long in ((-0.3, 0.06, 0.3), (0.02, -0.08, 0.26), (-0.2, -0.1, 0.16)):
        c.path(np.stack([x + a + long * t, y + b + 0.022 * np.sin(18 * t)], axis=1), color="rna", width=1.0)
    for a, b in ((0.1, 0.08), (0.2, 0.02), (0.3, 0.08), (0.33, -0.05), (0.18, 0.12)):
        c.circle((x + a, y + b), 0.03, color=None, fill=GREEN, n=10)


def boat(c, x, y):
    c.polygon([(x - 0.42, y - 0.02), (x + 0.44, y - 0.02), (x + 0.33, y - 0.2), (x - 0.32, y - 0.2)], fill=tint("ink", 0.45), color="ink", width=0.8)
    c.polygon([(x - 0.25, y - 0.02), (x + 0.2, y - 0.02), (x + 0.2, y + 0.1), (x - 0.25, y + 0.1)], fill="white", color="ink", width=0.8)
    c.polygon([(x - 0.1, y + 0.1), (x + 0.02, y + 0.1), (x + 0.02, y + 0.24), (x - 0.1, y + 0.24)], fill=tint("rna", 0.4), color="ink", width=0.8)
    for k in range(4):
        c.circle((x - 0.18 + 0.1 * k, y + 0.04), 0.022, color="ink", width=0.6, fill=tint("water", 0.6), n=10)
    t = np.linspace(0, 1, 40)
    c.path(np.stack([x - 0.5 + t, y - 0.2 + 0.018 * np.sin(38 * t)], axis=1), color="water", width=1.2)


def wood(c, x, y):
    c.segment((x - 0.48, y - 0.22), (x + 0.48, y - 0.22), color="ink", width=0.8)
    for a in (-0.36, -0.14, 0.36):
        c.segment((x + a, y - 0.22), (x + a, y - 0.05), color=BROWN, width=2.0)
        c.spline([(x + a - 0.11, y - 0.05), (x + a - 0.09, y + 0.12), (x + a, y + 0.24), (x + a + 0.09, y + 0.12), (x + a + 0.11, y - 0.05), (x + a, y - 0.09)],
                 closed=True, fill=tint(GREEN, 0.35), color="ink", width=0.7)
    c.segment((x + 0.11, y - 0.22), (x + 0.11, y - 0.15), color=GREEN, width=1.0)
    for m in (-1, 1):
        c.segment((x + 0.11, y - 0.15), (x + 0.11 + m * 0.04, y - 0.11), color=GREEN, width=1.0)


def there_and_back(c, y, one, two):
    box(c, 3.1, y, one, wide=0.72)
    box(c, 4.7, y, two, wide=0.72)
    flow(c, (3.5, y + 0.075), (4.3, y + 0.075))
    flow(c, (4.3, y - 0.075), (3.5, y - 0.075))


@figure("f5-01-boxes-across-scales", size=(W, H), aspect="equal",
        alt="Four rows, each with a small drawing and boxes with arrows. In the skin of a cell: boxes closed and open"
            " for channels, with arrows both ways. In a cell: a box messenger RNA and a box protein, each with an arrow"
            " in and an arrow out, and a dashed arrow with a plus sign from the messenger to the arrow into protein. On"
            " a ship: boxes S, I and R in a row. In a wood: boxes gap and tree, with arrows both ways named grows and"
            " storm.")
def boxes_across_scales(c):
    c.view(0, W, 0, H)
    ys = (3.2, 2.28, 1.36, 0.42)
    for y, words, draw in zip(ys, (["in the skin", "of a cell"], ["inside", "a cell"], ["on", "a ship"], ["in", "a wood"]), (skin, cell, boat, wood),
                              strict=True):
        lines(c, 0.02, y + 0.08, words, pos="right")
        draw(c, 1.55, y)
    for a, b in zip(ys, ys[1:], strict=False):
        c.segment((0, (a + b) / 2 + 0.02), (W, (a + b) / 2 + 0.02), color="light", width=0.8)
    there_and_back(c, ys[0], "closed", "open")
    y = ys[1] - 0.09
    box(c, 3.1, y, "messenger RNA", wide=1.08)
    box(c, 4.7, y, "protein", wide=0.62)
    for p, q in ((2.3, 2.54), (3.66, 3.9), (4.1, 4.37), (5.03, 5.27)):
        flow(c, (p, y), (q, y))
    push(c, (3.1, y + 0.18), (3.65, y + 0.37), (4.22, y + 0.06), at=(3.68, y + 0.37))
    y = ys[2]
    for x, name, colour in ((3.0, "$S$", NOT_YET), (3.9, "$I$", ILL), (4.8, "$R$", OVER)):
        box(c, x, y, name, colour)
    flow(c, (3.24, y), (3.66, y))
    flow(c, (4.14, y), (4.56, y))
    y = ys[3]
    there_and_back(c, y, "gap", "tree")
    c.text((3.9, y + 0.21), "\\strut grows")
    c.text((3.9, y - 0.22), "\\strut storm")
