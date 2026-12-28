"""C1, Chapter 7, fig:nuclear-envelope (02-the-envelope-and-its-gates.md). A cutaway of the edge of a nucleus: two
membranes with a thin gap, the outer one flowing into the rough endoplasmic reticulum with its ribosomes, the lamina
mesh under the inner membrane, pores where the two membranes join, and the DNA thread pressed against the lamina. The
membranes and the lamina are drawn far too thick. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import DNA, SKIN, bag


CODE = "C1"

OUT, INN = 1.3, 0.0        # the heights of the outer and inner membranes
PORES = (-6.5, 1.5)        # where the two membranes join round a channel
GAP = 0.9                  # the half width of a pore channel


@figure("c1-07-nuclear-envelope", size=(4.77, 2.7),
        alt="A cut through the edge of a nucleus. Two thick parallel membranes with a thin gap. The outer membrane "
            "flows right into a folded rough endoplasmic reticulum dotted with ribosomes. A criss-cross lamina mesh "
            "lines the inner membrane. At two places the membranes join around a pore. The DNA thread lies inside, "
            "some of it against the lamina.")
def nuclear_envelope(c):
    inches(c, 4.77, 2.7)
    y0, y1, w = 1.15, 1.43, 0.17           # the inner and the outer membrane; half the width of a pore
    left, pores = 1.02, (1.62, 2.9)
    c.view(0, 4.65, 0, 2.58)
    for a, b in ((left, pores[0] - w), (pores[0] + w, pores[1] - w)):
        if a == left:                       # the envelope runs on at the left: this bag is open there
            t = np.radians(np.linspace(-90, 90, 24))
            r = (y1 - y0) / 2
            end = np.stack([b - r + r * np.cos(t), y0 + r + r * np.sin(t)], axis=1)
            line = np.vstack([[(a, y0)], end, [(a, y1)]])
            c.polygon(line, fill=tint(SKIN, 0.86), color=None)
            c.polyline(line, color=SKIN, width=1.8)
        else:
            bag(c, a, b, y0, y1)
    # The right part of the envelope: its outer membrane goes over into the sheets of the rough ER.
    a = pores[1] + w
    parts = [shape.place(shape.capsule(long, wide), at) for long, wide, at in (
        (3.0, y1 - y0, (a + 1.5, (y0 + y1) / 2)), (1.42, 0.2, (3.88, 1.83)), (1.3, 0.2, (3.94, 2.2)))]
    parts += [shape.place(shape.capsule(0.62, 0.15), at, 90) for at in ((3.3, 1.62), (4.42, 2.0))]
    er = shape.union(parts, 0.012, blend=2.0)
    c.polygon(er, fill=tint(SKIN, 0.86), color=SKIN, width=1.8)
    for y in (1.96, 1.7, 2.33, 2.07):
        for x in np.arange(3.5, 4.32, 0.135):
            c.circle((x, y), 0.026, fill="rna", color=None)
    # A ring of protein lines each pore.
    for p in pores:
        for s in (-1, 1):
            c.rounded_rect(p + s * 0.14 - 0.045, y0 - 0.05, p + s * 0.14 + 0.045, y1 + 0.05, 0.04, fill=tint("protein", 0.5),
                           color="protein", width=0.8)
    # The lamina: a fine mesh under the inner membrane, with a hole at each pore.
    for a, b in ((left, pores[0] - 0.2), (pores[0] + 0.2, pores[1] - 0.2), (pores[1] + 0.2, 4.65)):
        n = round((b - a) / 0.12)
        xs = np.linspace(a, b, n + 1)
        for u, v in zip(xs, xs[1:]):
            c.segment((u, y0 - 0.07), (v, y0 - 0.21), color="protein", width=0.6)
            c.segment((v, y0 - 0.07), (u, y0 - 0.21), color="protein", width=0.6)
    # The DNA thread: a part of it lies against the lamina.
    t = np.linspace(0, 1, 220)
    c.polyline(np.stack([left + 0.1 + 3.5 * t, 0.72 + 0.2 * np.sin(2 * np.pi * 5 * t) * np.abs(np.sin(np.pi * 2.2 * t)) +
                         0.03 * np.sin(2 * np.pi * 23 * t)], axis=1), color=DNA, width=1.2)
    t = np.linspace(0, 1, 160)
    c.polyline(np.stack([left + 0.1 + 3.1 * t, 0.34 + 0.13 * np.sin(2 * np.pi * 4 * t + 1)], axis=1), color=DNA, width=1.2)
    for y, words, color in ((1.47, "outer membrane", SKIN), (1.24, "inner membrane", SKIN), (1.01, "lamina", "protein"),
                            (0.6, "DNA", DNA)):
        c.text((left - 0.04, y), words, pos="left", gap=0, color=color)
    c.text(((pores[0] + pores[1]) / 2, (y0 + y1) / 2), "gap", pos="center", color="muted")
    c.segment((pores[0], 1.32), (pores[0], 1.75), color="muted", width=0.6)
    c.text((pores[0], 1.75), "pore", pos="above")
    c.text((3.94, 2.36), "rough ER", pos="above", color=SKIN)
    c.segment((3.47, 1.96), (2.98, 1.96), color="muted", width=0.6)
    c.text((2.96, 1.96), "ribosomes", pos="left", gap=0, color="rna")
    c.text((0, 2.45), "cytoplasm", pos="right", gap=0, color="muted")
    c.text((0, 0.12), "nucleus", pos="right", gap=0, color="muted")
