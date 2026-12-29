"""B1, Chapter 1, fig:b1-01-summary (summary.md). The chapter on one page: a ladder of sizes, and how each kind of picture gets its contrast."""

import math

import numpy as np

from _b1_01 import FAINT, GREY, PALE, SHADE, hairs, head, oval, ribosome, rod, salt, say, slipper, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45
X0, X1 = 0.30, W - 0.30           # 1 nm at the left and 1 mm at the right
THINGS = [(25, "ribosome"), (300, "virus"), (3000, r"\textit{E. coli}"), (5000, "yeast"), (200000, r"\textit{Paramecium}"), (400000, "salt")]


def at(nm):
    return X0 + (X1 - X0) * math.log10(nm) / 6


@figure("b1-01-summary", size=(W, H), aspect="equal",
        alt="Above, a line in powers of ten from one nanometre to one millimetre. Small pictures stand on it at their sizes: a ribosome at 25 nanometres, a rod-shaped virus at 300, a "
            "cell of E. coli at 3 micrometres, yeast at 5, Paramecium at 200 and a grain of salt at 400 micrometres. Three bars under the line show the reach: electrons over "
            "the whole line, light down to 200 nanometres, the naked eye down to about 100 micrometres. Below, four fields with one cell: no dye, a dye in the cell, a dye "
            "round the cell, and a glowing part on black.")
def summary(c):
    c.view(0, W, 0, H)
    y = 2.42
    c.path([(X0, y), (X1, y)], color="ink", width=1.2)
    for k, words in enumerate(("1~nm", "10~nm", "100~nm", "1~µm", "10~µm", "100~µm", "1~mm")):
        x = at(10 ** k)
        c.path([(x, y - 0.05), (x, y + 0.05)], color="ink", width=1.0)
        say(c, x, y - 0.17, words)
    # things above the line, not at one scale
    ribosome(c, at(25), y + 0.32, 0.28, width=0.6)
    x = at(300)
    c.polygon([(x - 0.24, y + 0.29), (x + 0.24, y + 0.29), (x + 0.24, y + 0.36), (x - 0.24, y + 0.36)], fill=SHADE, color="ink", width=0.7)
    c.polygon(rod(at(3000) - 0.05, y + 0.32, 0.36, 0.15, 20), fill=GREY, color="ink", width=0.7)
    c.polygon(oval(at(5000) + 0.23, y + 0.32, 0.14, 0.13), fill=PALE, color="ink", width=0.8)
    c.polygon(oval(at(5000) + 0.39, y + 0.41, 0.07), fill=PALE, color="ink", width=0.8)
    out, _ = slipper(at(200000) - 0.10, y + 0.32, 0.46, 0.11, 30)
    hairs(c, out, 0.03, 3)
    c.polygon(out, fill=SHADE, color="ink", width=0.7)
    salt(c, at(400000) + 0.18, y + 0.32, 0.30, width=0.8)
    for nm, dx, words in ((25, 0, "ribosome"), (300, 0, "virus"), (3000, -0.05, r"\textit{E. coli}"), (5000, 0.35, "yeast"), (200000, -0.12, r"\textit{Paramecium}"), (400000, 0.22, "salt")):
        say(c, at(nm) + dx, y + 0.68, words)
    # the reach of each way of seeing
    for (a, b, words), yy in zip(((1, 1e6, "electrons"), (200, 1e6, "light microscope"), (1e5, 1e6, "eye")), (1.98, 1.72, 1.46), strict=True):
        c.rounded_rect(at(a) if a > 1 else X0, yy - 0.09, X1, yy + 0.09, 0.03, fill=tint("accent", 0.80), color="accent", width=0.6)
        say(c, (at(a) + X1) / 2, yy, words)
    # contrast
    r = 0.40
    for k, words in enumerate(("no dye", "dye in the cell", "dye round it", "one part glows")):
        x = 0.68 + 1.31 * k
        yy = 0.72
        ground = ("white", "white", tint("ink", 0.25), "ink")[k]
        cell = ("white", "accent", "white", "ink")[k]
        edge = (tint("ink", 0.72), "accent", "white", tint("ink", 0.45))[k]
        c.circle((x, yy), r, fill=ground, color="ink", width=0.9)
        c.polygon(rod(x, yy, 0.58, 0.20, 24), fill=cell, color=edge, width=0.7)
        if k == 3:
            c.polygon(rod(x, yy, 0.24, 0.07, 114), fill=tint("accent", 0.60), color=None)
        say(c, x, 0.16, words)
