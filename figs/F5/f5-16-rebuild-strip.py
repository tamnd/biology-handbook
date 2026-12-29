"""F5, Chapter 16, fig:f5-16-rebuild-strip (02-rebuild-a-sunflower-of-1919.md). From a printed page to the same curve in
five steps, one panel for each step of the mechanism."""

import numpy as np

from _f5_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 5           # one panel for each step of mech:f5-16-rebuild


def curve(late=0.0, low=0.0):
    x = np.linspace(0, 1, 21)
    return x, 1 / (1 + np.exp(-9 * (x - 0.5 - late * np.clip(x - 0.35, 0, 1)))) - low * np.clip(x - 0.35, 0, 1)


def pair(c, x0, y0, wide, high):
    c.path([(x0, y0 + high + 0.06), (x0, y0), (x0 + wide + 0.08, y0)], color="ink", width=0.8)
    x, y = curve()
    c.path(list(zip(x0 + wide * x, y0 + 0.02 + high * y, strict=True)), color="accent", width=1.5)
    x, y = curve(0.55)
    c.path(list(zip(x0 + wide * x, y0 + 0.02 + high * y, strict=True)), color="ink", width=1.3, dash="dashed")


@figure("f5-16-rebuild-strip", size=(w(1), 2.75), panels=PANELS, cols=3, aspect="equal",
        alt="Five panels. a, a printed page with an equation, a small table and a curve, each ringed. b, a sheet with"
            " four lines, of which one is an empty box with a question mark. c, a hand calculator beside the first row"
            " of a table. d, a solid curve and a dashed curve drawn over each other that part half-way. e, the same two"
            " curves with a ring round the point where they part.")
def rebuild_strip(a, b, c, d, e):
    for q, words in ((a, "read the parts"), (b, "one sheet"), (c, "one row by hand"), (d, "lay it over"), (e, "where do they part?")):
        q.view(0, 1.7, 0.02, 1.05)
        q.caption = words
    # (a) the printed page
    a.polygon([(0.3, 0.05), (1.4, 0.05), (1.4, 1.04), (0.3, 1.04)], color="ink", width=0.8, fill="white")
    a.text((0.85, 0.86), "$y = \\dots$")
    for k in range(3):
        for j in range(2):
            a.rounded_rect(0.44 + 0.13 * j, 0.42 - 0.1 * k, 0.55 + 0.13 * j, 0.49 - 0.1 * k, 0.01, color=None, fill=tint("ink", 0.35 if k == 0 else 0.7))
    x, y = curve()
    a.path([(0.92, 0.52), (0.92, 0.2), (1.28, 0.2)], color="ink", width=0.7)
    a.path(list(zip(0.93 + 0.32 * x, 0.22 + 0.27 * y, strict=True)), color="ink", width=1.1)
    for x0, y0, x1, y1 in ((0.5, 0.74, 1.2, 0.98), (0.38, 0.15, 0.74, 0.56), (0.86, 0.13, 1.34, 0.56)):
        a.rounded_rect(x0, y0, x1, y1, 0.1, color="accent", width=1.1)
    for u, v in ((0.38, 1.32),):
        a.segment((u, 0.65), (v, 0.65), color="muted", width=0.7)
    # (b) the sheet with one empty space
    b.polygon([(0.3, 0.05), (1.4, 0.05), (1.4, 1.04), (0.3, 1.04)], color="ink", width=0.8, fill="white")
    for k in range(4):
        y = 0.9 - 0.23 * k
        if k == 2:
            b.rounded_rect(0.42, y - 0.09, 1.28, y + 0.09, 0.03, color="accent", width=1.1, fill=tint("accent", 0.9))
            b.text((0.85, y), "\\textbf{?}", color="accent")
        else:
            b.segment((0.42, y), (0.62, y), color="ink", width=1.4)
            b.segment((0.7, y), (1.26 - 0.1 * (k == 1), y), color="muted", width=1.0)
    # (c) the calculator and the first row
    c.rounded_rect(0.12, 0.08, 0.68, 1.0, 0.05, color="ink", width=0.9, fill="white")
    c.rounded_rect(0.18, 0.76, 0.62, 0.93, 0.02, color="ink", width=0.7, fill=tint("ink", 0.88))
    c.text((0.6, 0.845), "17.0", pos="left")
    for k in range(9):
        p, q = 0.2 + 0.15 * (k % 3), 0.56 - 0.18 * (k // 3)
        c.rounded_rect(p, q, p + 0.1, q + 0.1, 0.02, color="ink", width=0.6, fill="white")
    for j in range(5):
        c.segment((0.86, 0.94 - 0.2 * j), (1.62, 0.94 - 0.2 * j), color="ink" if j < 2 else "muted", width=0.8)
    for x in (0.86, 1.14, 1.62):
        c.segment((x, 0.14), (x, 0.94), color="muted", width=0.7)
    c.text((1.0, 0.84), "7")
    c.text((1.38, 0.84), "17.0", color="accent")
    # (d), (e) one curve over the other
    pair(d, 0.25, 0.12, 1.2, 0.78)
    pair(e, 0.25, 0.12, 1.2, 0.78)
    x, y = curve()
    k = 8
    e.circle((0.25 + 1.2 * x[k], 0.14 + 0.78 * y[k]), 0.13, color="ink", width=1.2, n=30)
