"""A2, Chapter 3, fig:a2-03-four-tissues (02-four-tissues-build-a-body.md). One sharp drawing and one job for each of the four tissues.

The panels are drawings with their own scales. Sizes: cells of the epidermis about 10 micrometres wide, a muscle fibre 50 micrometres thick."""

import numpy as np
from _a2_03 import CELL, DERMIS, FIBRE, MUSCLE, NUC, head, living, oval, say, w

from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
BOX = [(0.02, 1.80), (2.70, 1.80), (0.02, 0.02), (2.70, 0.02)]
BW, BH = 2.57, 1.66


def epithelial(c, x, y):
    a, b = x + 0.15, x + BW - 0.15
    f = lambda t: np.full_like(np.asarray(t, float), y + 0.44)
    c.polygon([(a, y + 0.34), (b, y + 0.34), (b, y + 0.44), (a, y + 0.44)], fill=DERMIS, color=None)
    living(c, a, b, f, y + 1.32, 0.20, seed=6, fill=CELL)
    c.path([(a, y + 0.42), (b, y + 0.42)], color="protein", width=2.2)


def connective(c, x, y):
    a, b, lo, hi = x + 0.15, x + BW - 0.15, y + 0.34, y + 1.34
    c.polygon([(a, lo), (b, lo), (b, hi), (a, hi)], fill=DERMIS, color=None)
    rng = np.random.default_rng(12)
    for k in range(15):
        yy = lo + 0.05 + 0.065 * k
        t = np.linspace(a, b, 40)
        v = yy + 0.05 * np.sin(2.6 * (t - a) + 0.9 * k) + 0.02 * np.sin(9 * t + k)
        ok = (v > lo + 0.02) & (v < hi - 0.02)
        if ok.sum() > 4:
            c.spline(np.stack([t, v], axis=1)[ok], color=FIBRE, width=float(rng.uniform(1.6, 3.0)))
    for cx, cy, ang in ((x + 0.75, y + 0.95, 12), (x + 1.75, y + 0.68, -14)):
        q = sh.spline([(-0.42, 0.0), (-0.12, 0.055), (0.05, 0.075), (0.18, 0.05), (0.42, 0.03), (0.17, -0.02), (0.05, -0.075), (-0.12, -0.05)], 8, closed=True)
        c.polygon(sh.place(q, (cx, cy), ang), fill="white", color="ink", width=0.9)
        c.polygon(oval(cx, cy, 0.10, 0.042, angle=ang), fill=NUC, color="dna", width=0.5)


def muscle(c, x, y):
    a, b = x + 0.15, x + BW - 0.15
    for k in range(3):
        lo = y + 0.36 + 0.33 * k
        c.polygon([(a, lo), (b, lo), (b, lo + 0.30), (a, lo + 0.30)], fill=tint("energy", 0.86), color="energy", width=0.8)
        for u in np.arange(a + 0.04 + 0.02 * k, b - 0.02, 0.085):
            c.path([(u, lo + 0.015), (u, lo + 0.285)], color=MUSCLE, width=2.0)
        for u in (a + 0.45 + 0.25 * k, a + 1.55 + 0.15 * k):
            c.polygon(oval(u, lo + 0.265, 0.10, 0.026), fill=NUC, color="dna", width=0.5)


def nervous(c, x, y):
    cx, cy = x + 0.62, y + 0.86
    body = np.array([cx, cy])
    rng = np.random.default_rng(4)
    for ang in (60, 105, 150, 190, 235, 285):
        e = body + 0.42 * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang)) * 0.95])
        m = (body + e) / 2 + rng.uniform(-0.03, 0.03, 2)
        line = sh.spline([body, m, e], 8)
        c.polygon(sh.tube(line, np.linspace(0.13, 0.012, len(line))), fill=tint("dna", 0.70), color="dna", width=0.7)
        for d in (-24, 24):
            f = m + 0.24 * np.array([np.cos(np.radians(ang + d)), np.sin(np.radians(ang + d))])
            c.spline([m, (m + f) / 2 + rng.uniform(-0.015, 0.015, 2), f], color="dna", width=1.0)
    axon = sh.spline([(cx + 0.1, cy), (cx + 0.6, cy - 0.10), (cx + 1.15, cy + 0.10), (x + BW - 0.38, cy - 0.02)], 14)
    c.path(axon, color="dna", width=2.6)
    n = len(axon)
    for k in range(5):
        i, j = int(n * (0.16 + 0.155 * k)), int(n * (0.285 + 0.155 * k))
        c.polygon(sh.tube(axon[i:j], 0.12), fill="white", color="dna", width=0.8)
    for dy in (-0.17, 0.0, 0.17):
        e = (x + BW - 0.20, cy - 0.02 + dy)
        c.spline([tuple(axon[-1]), ((axon[-1][0] + e[0]) / 2, axon[-1][1] + 0.6 * dy), e], color="dna", width=1.2)
        c.circle(e, 0.030, fill="dna", color=None)
    c.polygon(oval(cx, cy, 0.17, 0.15), fill=tint("dna", 0.70), color="dna", width=0.8)
    c.circle((cx, cy), 0.062, fill=NUC, color="dna", width=0.5)


@figure("a2-03-four-tissues", size=(W, H), aspect="equal",
        alt="Four panels. Epithelial tissue, covers: tall cells at the bottom and flat cells at the top stand edge to edge on a thin sheet. Connective tissue, holds: thick wavy cords fill the "
            "space, and two thin cells with long ends lie between them. Muscle tissue, pulls: three long fibres side by side with fine cross stripes and flat nuclei at their edges. Nervous "
            "tissue, signals: a cell with branches around its body and one long fibre in white sleeves that ends in three small knobs.")
def four(c):
    c.view(0, W, 0, H)
    for (x, y), name, job, draw in zip(BOX, ("Epithelial tissue", "Connective tissue", "Muscle tissue", "Nervous tissue"), ("covers", "holds", "pulls", "signals"),
                                       (epithelial, connective, muscle, nervous), strict=True):
        c.rounded_rect(x, y, x + BW, y + BH, 0.06, fill="white", color="muted", width=0.8)
        head(c, x + BW / 2, y + BH - 0.15, name)
        draw(c, x, y)
        say(c, x + BW / 2, y + 0.16, job)
