"""C1, Chapter 11, fig:opening-plate. The opening plate of Holding on: a block of skin in section, and one pair of
living cells with the four joins down the line where they touch. A drawing of our own, not to scale."""

import numpy as np


from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib.bio import not_to_scale
from _c1_11 import CELL, MATRIX, MEMBRANE, belt, box, button, cell, foot, lead, mat, pore, zip_seal

CODE = "C1"


@figure("c1-11-opening-plate", size=(5.3, 3.1), aspect="equal",
        alt="On the left, a block of skin in section from the surface down: flat dead scales on top, then living "
            "cells that grow smaller towards the base, then a thin line, then loose tissue with scattered fibres. On "
            "the right, one pair of neighbouring living cells drawn large, with four joins down the line where they "
            "touch: a seal of interlocking strands, two rows of rivets, a round pore that bridges the two insides, "
            "and a foot on the thin line at the base. The four joins are marked seal, hold, share and anchor.")
def opening_plate(c):
    inches(c, 5.3, 3.1)
    x0, x1, base = 0.05, 1.6, 0.92
    rs = shape.rng("skin-block")
    # Loose tissue with its fibres, then the thin line, then the living cells, smallest at the base.
    for k in range(13):
        x, y = x0 + 0.02 + 1.15 * rs.rand(), 0.1 + 0.055 * k
        c.path(shape.spline(np.array([(x, y), (x + 0.12, y + 0.05), (x + 0.25, y - 0.02), (x + 0.38, y + 0.04)])), color="muted", width=0.7)
    mat(c, x0, x1, base - 0.07, base)
    y = base + 0.01
    for row, (n, high) in enumerate(((11, 0.17), (8, 0.21), (6, 0.24), (5, 0.27), (4, 0.24))):
        wide = (x1 - x0) / n
        for i in range(n + row % 2):
            a = max(x0, x0 + (i - 0.5 * (row % 2)) * wide)
            b = min(x1, x0 + (i + 1 - 0.5 * (row % 2)) * wide)
            if b - a < 0.05:
                continue
            c.rounded_rect(a + 0.008, y, b - 0.008, y + high - 0.015, 0.035, fill=CELL, color=MEMBRANE, width=1.0)
            if b - a > 0.7 * wide:
                c.polygon(shape.place(shape.blob(0.045, 0.04), ((a + b) / 2, y + high / 2)), fill=tint("dna", 0.6), color="dna", width=0.6)
        y += high
    top = y
    for row in range(6):
        for i in range(-1, 4):
            a, b = x0 + (i + 0.5 * (row % 2)) * 0.52, x0 + (i + 1 + 0.5 * (row % 2)) * 0.52
            a, b = max(a, x0), min(b, x1)
            if b - a > 0.06:
                box(c, a + 0.008, y + 0.008, b - 0.008, y + 0.052, fill=tint("ink", 0.72), color="muted", width=0.5)
        y += 0.06
    for v, words, q in ((top + 0.2, r"dead flat\\scales", top + 0.2), (1.62, r"living\\cells", 1.62), (0.93, r"basement\\membrane", 0.885), (0.35, r"loose\\tissue", None)):
        if q:
            lead(c, (1.72, v), (1.61, q))
        lines(c, (1.74, v), words, pos="right", align="left", color=MATRIX if "base" in words else "ink", gap=0)
    # Two neighbours, drawn large, with the four kinds of join.
    a, b, y0, y1 = 3.42, 3.54, 0.42, 2.72
    mat(c, 2.68, 4.28, y0 - 0.2, y0 - 0.06)
    for p, q in ((2.75, a), (b, 4.21)):
        cell(c, p, y0, q, y1, nucleus=0)
        c.polygon(shape.place(shape.blob(0.11, 0.17), ((p + q) / 2 + (0.12 if p > 3 else -0.12), 1.05)), fill=tint("dna", 0.7), color="dna", width=0.8)
        foot(c, (p + q) / 2, y0 + 0.03, y0 - 0.14)
    zip_seal(c, a, b, 2.36, 2.68)
    belt(c, a, b, 2.0, 2.16, 2)
    button(c, a, b, 1.7)
    pore(c, a, b, 1.25, high=0.22)
    for v, words, q in ((2.52, "seal", b), (1.88, "hold", None), (1.25, "share", b + 0.09), (0.3, "anchor", 4.02)):
        if q:
            lead(c, (4.4, v), (q, v))
        c.text((4.42, v), words, pos="right", color="accent", gap=0)
    lead(c, (4.4, 1.9), (b + 0.4, 2.08))
    lead(c, (4.4, 1.86), (b + 0.37, 1.7))
