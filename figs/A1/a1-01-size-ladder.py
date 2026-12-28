"""A1, Chapter 1, fig:a1-01-size-ladder (07-what-counts-as-an-animal-across-scales.md). Lengths of some animals on a scale
where each step is ten times the last. The sources of the numbers stand in the section."""

import numpy as np

from _a1_01 import CODE, GREEN, at, ellipse, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2
X0, STEP, Y = 0.36, 0.755, 0.98
TICKS = ("0.1 mm", "1 mm", "1 cm", "10 cm", "1 m", "10 m", "100 m")


def place(mm):
    """The place of a length in millimetres on the scale."""
    return X0 + STEP * (np.log10(mm) + 1)


def fly(c, x, y, s, wide=1.0):
    c.polygon(at(ellipse(0.42, 0.24 * wide, x=-0.3), x, y, s), fill=tint("ink", 0.25), color=None)
    c.polygon(at(ellipse(0.2, 0.18 * wide, x=0.25), x, y, s), fill=tint("ink", 0.25), color=None)
    for q in (-0.35, -0.1, 0.12):
        for m in (-1, 1):
            c.path(at([(q, 0), (q - 0.1, m * 0.36), (q - 0.18, m * 0.55)], x, y, s), color="ink", width=0.6)
    for m in (-1, 1):
        c.path(at([(0.38, m * 0.08), (0.62, m * 0.25), (0.95, m * 0.28)], x, y, s), color="ink", width=0.6)


def frog(c, x, y, s):
    col = tint("membrane", 0.4)
    c.spline(at([(0.5, 0.12), (0.4, 0.3), (0.15, 0.36), (-0.2, 0.22), (-0.45, 0.0), (-0.42, -0.14), (0.0, -0.16), (0.32, -0.08)], x, y, s), closed=True,
             fill=col, color="ink", width=0.7)
    c.path(at([(-0.38, -0.1), (-0.02, 0.06), (-0.3, -0.24), (0.02, -0.26)], x, y, s), color="ink", width=1.3)
    c.path(at([(0.25, -0.1), (0.28, -0.26), (0.42, -0.26)], x, y, s), color="ink", width=1.3)
    c.circle(tuple(at([(0.33, 0.26)], x, y, s)[0]), 0.045 * s, color=None, fill="ink", n=12)


def barrel(c, x, y, s):
    c.spline(at([(-0.3, -0.45), (-0.45, 0.0), (-0.38, 0.42), (0.38, 0.42), (0.45, 0.0), (0.3, -0.45)], x, y, s), closed=True, fill=tint("rna", 0.5),
             color=tint("rna", 0.0), width=0.8)
    for q in (-0.25, -0.08, 0.08, 0.25):
        c.path(at([(q * 1.3, 0.3), (q * 1.5, 0.0), (q, -0.4)], x, y, s), color=tint("rna", 0.15), width=0.6)
    c.polygon(at(ellipse(0.36, 0.1, y=0.42), x, y, s), fill=tint("ink", 0.35), color=tint("rna", 0.0), width=0.8)


def whale(c, x, y, s):
    c.spline(at([(0.5, 0.0), (0.42, 0.1), (0.2, 0.15), (-0.05, 0.12), (-0.3, 0.04), (-0.42, 0.03), (-0.52, 0.12), (-0.5, 0.0), (-0.54, -0.07), (-0.42, -0.02),
                 (-0.25, -0.05), (0.05, -0.13), (0.3, -0.12), (0.46, -0.07)], x, y, s), closed=True, fill=tint("water", 0.35), color="ink", width=0.8)
    c.path(at([(0.49, -0.01), (0.33, -0.02), (0.2, -0.08)], x, y, s), color="ink", width=0.5)
    c.path(at([(0.12, -0.09), (0.0, -0.22), (0.02, -0.11)], x, y, s), color="ink", width=0.8)
    c.point(tuple(at([(0.33, 0.02)], x, y, s)[0]), r=1.0, color="ink")


ANIMALS = [(0.139, 2.36, ["male fairyfly", "0.139 mm"], fly, 0.32, 0.6), (0.325, 1.42, ["smallest beetle", "0.325 mm"], None, 0.32, 1.13),
           (7.7, 2.1, ["frog of New Guinea", "7.7 mm"], frog, 0.5, None), (2500, 1.42, ["barrel sponge", "2.5 m"], barrel, 0.42, None),
           (33000, 2.36, ["blue whale", "33 m"], whale, 1.0, 4.62)]


@figure("a1-01-size-ladder", size=(W, H), aspect="equal",
        alt="A scale of body length from 0.1 millimetres to 100 metres, each step ten times the last. Points: male fairyfly 0.139 mm,"
            " smallest beetle 0.325 mm, frog of New Guinea 7.7 mm, barrel sponge 2.5 m, blue whale 33 m; about 240,000 times.")
def size_ladder(c):
    c.view(0, W, 0, H)
    c.path([(X0 - 0.15, Y), (X0 + 6 * STEP + 0.3, Y)], color="ink", width=1.0, arrow="->")
    for k, words in enumerate(TICKS):
        x = X0 + STEP * k
        c.segment((x, Y - 0.05), (x, Y + 0.05), color="ink", width=0.9)
        c.text((x, Y - 0.2), "\\strut " + words, color="mutedtext")
    for mm, y, words, icon, s, x in ANIMALS:
        p = place(mm)
        c.segment((p, Y + 0.03), (p, y - 0.17), color="muted", width=0.6)
        c.point((p, Y), r=2.8, color="accent")
        cx = p if x is None else x
        lines(c, cx, y + 0.0825, words)
        if icon is None:
            fly(c, cx, y + 0.42, s, wide=1.45)
            c.segment((cx - 0.23, y + 0.42), (cx + 0.02, y + 0.42), color="white", width=0.8)
        else:
            icon(c, cx, y + (0.5 if icon is barrel else 0.42), s)
    a, b = place(0.139), place(33000)
    c.path([(a, 0.58), (a, 0.48), (b, 0.48), (b, 0.58)], color="ink", width=0.9)
    c.text(((a + b) / 2, 0.3), "\\strut about 240,000 times")
