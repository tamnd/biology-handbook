"""M2, Chapter 7, fig:m2-07-protons-for-atp. Ten protons out for one NADH, four back for one ATP."""

import numpy as np
from _m2_07 import SYN, I, III, IV, bend, coin, inch, lines, membrane, protein, proton, square, tint
from bhb.figlib import figure

S = 0.037


@figure(
    "m2-07-protons-for-atp",
    size=(5.35, 2.95),
    alt=(
        "The membrane as a brown band with the matrix above. At the left complexes I, III and IV with blue arrows that point down, out"
        " of the matrix, marked 4, 4 and 2. At the right two ways back up: ATP synthase, marked 3, with a coin for ATP at its head, and"
        " a small round carrier for phosphate, marked 1. Under the left part stand ten protons, under the right part four protons."
    ))
def draw(c):
    inch(c)
    membrane(c, [(-0.05, 0), (1.5, 0), (3.5, 0), (5.2, 0)], S)
    x1, x3, x4 = 0.52, 1.42, 2.12
    for code, x in ((I, x1), (III, x3), (IV, x4)):
        protein(c, code, (x, 0), S, dots=False)
    for x, n in ((x1 + 0.17, 4), (x3, 4), (x4, 2)):
        c.arrow((x, 0.20), (x, -0.42), color="water", width=2.0, layer=6)
        c.text((x + 0.07, -0.36), r"\textbf{" + str(n) + "}", pos="right", color="water", gap=1)
    square(c, (0.14, 0.83), r=0.065)
    c.text((x1 - 0.22, 0.27), r"\textbf{I}")
    c.text((x3, 0.47), r"\textbf{III}")
    c.text((x4 + 0.02, 0.33), r"\textbf{IV}")
    # back
    xs, xp = 3.66, 4.72
    protein(c, SYN, (xs, 0), S, dots=False)
    c.arrow((xs - 0.06, -0.42), (xs - 0.06, 0.16), color="water", width=2.0, layer=6)
    c.text((xs - 0.13, -0.36), r"\textbf{3}", pos="left", color="water", gap=1)
    coin(c, (xs + 0.56, 0.72), r=0.10)
    bend(c, (xs + 0.20, 0.50), (xs + 0.47, 0.64), up=0.03, color="energy", width=1.2)
    c.shapes([np.array([(xp - 0.10, 0.10), (xp + 0.10, 0.10), (xp + 0.13, 0.0), (xp + 0.10, -0.10), (xp - 0.10, -0.10), (xp - 0.13, 0.0)])], fill=tint("protein", 0.74), color="protein", width=0.9, layer=2)
    c.arrow((xp, -0.42), (xp, 0.24), color="water", width=2.0, layer=6)
    c.text((xp - 0.07, -0.36), r"\textbf{1}", pos="left", color="water", gap=1)
    lines(c, (xp + 0.02, 0.37), "with phosphate")
    lines(c, (2.72, 0.75), "matrix", color="muted")
    # the count
    y = -0.80
    for k in range(10):
        proton(c, (0.42 + 0.19 * k, y))
    for k in range(4):
        proton(c, (xs + 0.18 + 0.19 * k, y))
    lines(c, (1.27, y - 0.26), "out: 10 for one NADH")
    lines(c, (xs + 0.47, y - 0.26), "back: 4 for one ATP")
