"""C1, Chapter 11, fig:gut-sheet. A row of tall gut cells on a thin mat, with the way across through a cell open and
the way between cells shut near the top. A drawing of our own, not to scale."""

import numpy as np


from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib.bio import not_to_scale
from _c1_11 import MATRIX, REACH, cell, lead, mat, zip_seal

CODE = "C1"


@figure("c1-11-gut-sheet", size=(4.5, 2.75), aspect="equal",
        alt="A single row of tall cells standing on a thin line. Above them a space marked food, with small dots for "
            "bacteria. Below the line, loose tissue with a blood vessel. One arrow crosses straight through a cell "
            "from top to bottom and is ticked. A second arrow tries to pass between two cells and is stopped by a bar "
            "near the top. A third arrow runs from the tissue up to the base of a cell.")
def gut_sheet(c):
    inches(c, 4.5, 2.75)
    xs = [0.85 + 0.55 * k for k in range(5)]
    base, top = 1.0, 2.0
    mat(c, 0.75, 3.7, base - 0.1, base)
    for x in xs:
        cell(c, x, base + 0.01, x + 0.49, top, nucleus=0.11, villi=True)
    for x in xs[:-1]:
        zip_seal(c, x + 0.49, x + 0.55, top - 0.2, top - 0.05)
    for x, y in ((0.85, 2.42), (1.42, 2.55), (1.95, 2.3), (2.9, 2.55), (3.2, 2.3), (3.55, 2.5)):
        c.polygon(shape.place(shape.capsule(0.13, 0.055), (x, y), 40 * x * 9 % 180), fill=tint("ink", 0.6), color="ink", width=0.7)
    # The good way, through a cell; the shut way, between two cells; the supply from below.
    x = xs[1] + 0.1
    c.arrow((x, 2.4), (x, 0.7), color="accent", width=1.8)
    c.path([(x + 0.08, 1.72), (x + 0.13, 1.66), (x + 0.24, 1.82)], color="accent", width=1.8)
    x = xs[2] + 0.52
    c.arrow((x, 2.5), (x, 2.04), color="ink", width=1.4)
    c.segment((x - 0.1, 2.0), (x + 0.1, 2.0), color="ink", width=2.6)
    vessel = (3.3, 0.36)
    c.circle(vessel, 0.2, fill=tint("accent", 0.75), color="ink", width=1.2)
    c.circle(vessel, 0.14, fill="white", color="ink", width=0.6)
    c.arrow((vessel[0], 0.6), (vessel[0], 0.96), color="ink", width=1.2)
    for k in range(9):
        x = 0.9 + 0.23 * k
        c.path(shape.spline(np.array([(x - 0.1, 0.2 + 0.13 * (k % 3)), (x + 0.04, 0.27 + 0.13 * (k % 3)), (x + 0.2, 0.2 + 0.13 * (k % 3))])), color="muted",
               width=0.6)
    for y, words, q, col in ((2.5, r"food", None, "mutedtext"), (1.45, r"through\\a cell", (1.46, 1.45), "accent"), (0.95, "mat", (0.75, 0.95), MATRIX),
                             (0.4, r"loose\\tissue", None, "mutedtext")):
        lines(c, (0.0, y), words, pos="right", align="left", color=col, gap=0)
        if q:
            lead(c, (0.36 if words == "mat" else 0.62, y), q)
    lead(c, (3.68, 2.25), (2.6, 2.02))
    c.text((3.7, 2.25), "stopped", pos="right", gap=0)
    lead(c, (3.75, 1.6), (3.03, 1.87))
    c.text((3.77, 1.6), "zip", pos="right", color=REACH, gap=0)
    lead(c, (3.68, 0.36), (3.5, 0.36))
    lines(c, (3.7, 0.36), r"blood\\vessel", pos="right", align="left", gap=0)
