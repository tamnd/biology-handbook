"""C1, Chapter 11, fig:across-scales. One idea at five sizes: many weak holds that share the load, from one bond to
one whole body. A drawing of our own, not to scale."""

import numpy as np


from _c1_kit import inches, lines
from bhb.figlib import bio, figure, tint
from bhb.figlib.bio import shape
from bhb.figlib.bio import not_to_scale
from _c1_11 import CELL, MATRIX, MEMBRANE, REACH, cell, mat, skin_v, zip_seal

CODE = "C1"

STOPS = [8.0, 20.0, 32.0, 44.0, 56.0]


@figure("c1-11-across-scales", size=(5.35, 2.1), alt="Five stops on a line of lengths, left to right: two proteins gripping across a gap of about 2 "
            "nanometres; a single cell with many such grips round it; a sheet of cells held, sealed and anchored; an "
            "organ, the skin, folded over a body; and a whole animal. A short label at each stop names what holds it.")
def across_scales(c):
    inches(c, 5.35, 2.1)
    y, xs = 1.38, [0.5 + 1.055 * k for k in range(5)]
    for x, words in zip(xs, (r"one bond:\\two cadherins", r"one cell:\\thousands\\of bonds", r"a sheet:\\held, sealed,\\anchored", r"an organ:\\many sheets", r"a body:\\the same\\few joins")):
        lines(c, (x, 0.82), words, pos="below", gap=0)
    # 1: two proteins that grip across the gap between two membranes.
    x = xs[0]
    for s in (-1, 1):
        skin_v(c, x + s * 0.3, y - 0.36, y + 0.36, 0.08)
        c.polygon(shape.place(shape.capsule(0.32, 0.07), (x + s * 0.15, y + s * 0.02), 0), fill=tint("accent", 0.5), color="accent", width=1.0)
    # 2: a cell with many grips round it.
    x = xs[1]
    for a in range(0, 360, 20):
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        c.segment(tuple(np.array([x, y]) + 0.24 * d), tuple(np.array([x, y]) + 0.4 * d), color=REACH, width=1.5)
    c.circle((x, y), 0.31, fill=CELL, color=MEMBRANE, width=1.3)
    c.circle((x, y), 0.1, fill=tint("dna", 0.7), color="dna", width=0.8)
    # 3: a sheet of cells on its mat.
    x = xs[2]
    mat(c, x - 0.46, x + 0.46, y - 0.38, y - 0.3)
    for k in range(4):
        u = x - 0.44 + 0.225 * k
        cell(c, u, y - 0.29, u + 0.195, y + 0.34, r=0.03, nucleus=0.05)
        if k:
            zip_seal(c, u - 0.03, u, y + 0.22, y + 0.31)
            c.segment((u - 0.07, y + 0.08), (u + 0.04, y + 0.08), color=REACH, width=1.3)
            c.segment((u - 0.07, y - 0.04), (u + 0.04, y - 0.04), color=REACH, width=1.3)
    # 4: skin, folded over the tissue below.
    x = xs[3]
    u = np.linspace(-0.46, 0.46, 80)
    wave = 0.05 * np.cos(2 * np.pi * u / 0.23)
    top = np.stack([x + u, y + 0.3 + 0.02 * np.cos(2 * np.pi * u / 0.46)], axis=1)
    mid, low = np.stack([x + u, y + 0.22 + 0.3 * wave], axis=1), np.stack([x + u, y + 0.02 + wave], axis=1)
    foot_ = np.stack([x + u, y * np.ones(80) - 0.36], axis=1)
    c.polygon(np.vstack([low, foot_[::-1]]), fill=tint("accent", 0.88), color=None)
    c.polygon(np.vstack([mid, low[::-1]]), fill=tint(MEMBRANE, 0.7), color=None)
    c.polygon(np.vstack([top, mid[::-1]]), fill=tint("ink", 0.75), color=None)
    c.polyline(low, color=MATRIX, width=1.6)
    c.polyline(top, color="ink", width=1.2)
    c.polyline(mid, color=MEMBRANE, width=0.8)
    for k in range(7):
        a = x - 0.42 + 0.125 * k
        c.path(shape.spline(np.array([(a, y - 0.28 + 0.07 * (k % 2)), (a + 0.05, y - 0.23 + 0.07 * (k % 2)), (a + 0.1, y - 0.28 + 0.07 * (k % 2))])), color="muted", width=0.6)
    # 5: a whole animal.
    x = xs[4]
    bio.mouse(c, (x - 0.28, y - 0.3), level=1, long=0.62)
    c.arrow((0.1, 0.12), (5.1, 0.12), color="muted", width=0.9)
    c.text((0.05, 0.16), "from one bond to one body", pos="above right", color="mutedtext", gap=0.5)
