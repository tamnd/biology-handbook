"""P1, Chapter 6, fig:p1-06-pull-strip (section 2). The water thread from the leaf to the soil, in four panels."""

import math

import numpy as np

from _p1_06 import GREEN, PALE, SOFT, XYLEM, head, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.75
GAP = 0.09
BW = (W - 0.04 - 3 * GAP) / 4
LOW, TOP = 0.36, 2.40
WET = tint("water", 0.68)


def box(k):
    x0 = 0.02 + k * (BW + GAP)
    return x0, x0 + BW


def up(c, x, y0, y1, width=1.0):
    c.arrow((x, y0), (x, y1), color="water", width=width)


def leaf_cut(c, x0, x1):
    m = (x0 + x1) / 2
    y = 1.16
    # two green cells with a wet wall
    for x, a in ((x0 + 0.32, 0.25), (x1 - 0.32, 0.25)):
        c.polygon(sh.blob(a, 0.36, rough=0, n=48, power=3.2) + [x, 1.92], fill=SOFT, color="water", width=2.6)
        for u, v in ((-0.12, 0.17), (0.12, 0.19), (-0.13, -0.05), (0.13, -0.03), (0.0, -0.22), (0.0, 0.05)):
            c.polygon(sh.blob(0.052, 0.034, rough=0, n=20) + [x + u, 1.92 + v], fill=GREEN, color=None)
    # the skin with a pore
    for a, b in ((x0 + 0.03, m - 0.33), (m + 0.33, x1 - 0.03)):
        c.polygon([(a, y - 0.09), (b, y - 0.09), (b, y + 0.09), (a, y + 0.09)], fill="white", color="ink", width=0.8)
    for s in (-1, 1):
        c.polygon(sh.blob(0.105, 0.125, rough=0, n=30) + [m + s * 0.20, y], fill=GREEN, color="ink", width=0.9)
    for s in (-1, 0, 1):
        c.arrow((m + s * 0.045, 1.44), (m + s * 0.07, 0.76), color="water", width=1.0)
    say(c, m, 0.58, "air")


def wall(c, x0, x1):
    m = (x0 + x1) / 2
    a, b = m - 0.21, m + 0.21
    y = 1.74
    t = np.linspace(-1, 1, 30)
    top = np.stack([m + 0.21 * t, y + 0.15 * t ** 2], axis=1)
    c.polygon([(a, 0.46), *top, (b, 0.46)], fill=WET, color=None)
    c.path(top, color="water", width=1.8)
    for s in (-1, 1):
        for k in range(3):
            x = m + s * (0.27 + 0.13 * k)
            c.polygon(sh.tube(np.array([(x + 0.012 * math.sin(3 * q + k), q) for q in np.linspace(0.50, 2.08, 16)]), 0.11), fill=tint("wall", 0.55), color="ink", width=0.6)
    say(c, m, 2.22, "air")
    say(c, m, 1.30, "water")
    c.arrow((m, 0.64), (m, 1.08), color="water", width=1.0)


def pipe(c, x0, x1):
    m = (x0 + x1) / 2
    c.polygon([(m - 0.30, 0.44), (m + 0.30, 0.44), (m + 0.30, 2.32), (m - 0.30, 2.32)], fill=WET, color=None)
    for s in (-1, 1):
        a, b = sorted((m + s * 0.30, m + s * 0.44))
        c.polygon([(a, 0.44), (b, 0.44), (b, 2.32), (a, 2.32)], fill=XYLEM, color="ink", width=0.8)
    for k in range(9):
        y = 0.56 + 0.205 * k
        x = m - 0.08 + 0.035 * (-1) ** k
        for s in (-1, 1):
            c.circle((x + s * 0.062, y - 0.048), 0.036, fill="white", color="ink", width=0.5)
        c.circle((x, y), 0.064, fill="water", color="ink", width=0.5)
    up(c, m + 0.17, 0.92, 1.86, 1.2)


def root(c, x0, x1):
    m = (x0 + x1) / 2
    body = [(m - 0.17, 2.32), (m - 0.17, 1.10), (m - 0.12, 0.82), (m, 0.68), (m + 0.12, 0.82), (m + 0.17, 1.10), (m + 0.17, 2.32)]
    rs = sh.rng("soil", 11)
    grains = [(-0.44, 2.10, 0.13), (-0.42, 1.64, 0.12), (-0.45, 1.20, 0.12), (-0.38, 0.78, 0.14), (-0.10, 0.52, 0.08), (0.18, 0.54, 0.09), (0.42, 0.86, 0.14), (0.45, 1.34, 0.13), (0.43, 1.80, 0.13), (0.45, 2.20, 0.09), (-0.42, 0.50, 0.07), (0.46, 0.54, 0.08)]
    for u, v, r in grains:
        c.polygon(sh.blob(r, r * 0.9, rough=0.10, rs=rs, n=30) + [m + u, v], fill=PALE, color="ink", width=0.7)
    c.polygon(sh.spline(body, 8), fill="white", color="ink", width=1.0)
    c.polygon([(m - 0.05, 2.32), (m - 0.05, 1.05), (m + 0.05, 1.05), (m + 0.05, 2.32)], fill=XYLEM, color="ink", width=0.6)
    for s in (-1, 1):
        for yy in (1.86, 1.42, 1.00) if s < 0 else (2.02, 1.56, 1.09):
            c.arrow((m + s * 0.40, yy + 0.02), (m + s * 0.09, yy + 0.02), color="water", width=1.0)


@figure("p1-06-pull-strip", size=(W, H), aspect="equal",
        alt="Four panels beside each other. Panel 1: a cut leaf with an open pore below; thin arrows go out into the air. Panel 2: a gap between the fibres of a cell wall, filled with water whose surface curves inwards. Panel 3: a "
            "water pipe with thick walls and a chain of water molecules, with an arrow up. Panel 4: a root tip between grains of soil, with thin arrows into the root.")
def strip(c):
    c.view(0, W, 0, H)
    for k, (name, draw) in enumerate((("leaf", leaf_cut), ("cell wall", wall), ("wood pipe", pipe), ("root", root))):
        x0, x1 = box(k)
        draw(c, x0, x1)
        c.rounded_rect(x0, LOW, x1, TOP, 0.05, color="muted", width=0.8)
        head(c, (x0 + x1) / 2, H - 0.14, f"{k + 1}~~{name}")
    c.arrow((0.45, 0.13), (W - 0.45, 0.13), width=1.2)
    c.polygon([(W / 2 - 1.1, 0.02), (W / 2 + 1.1, 0.02), (W / 2 + 1.1, 0.25), (W / 2 - 1.1, 0.25)], fill="white", color=None)
    say(c, W / 2, 0.13, "the pull travels this way")
