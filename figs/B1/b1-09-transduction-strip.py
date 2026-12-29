"""B1, Chapter 9, fig:b1-09-transduction-strip (section 4). A phage packs a piece of its host by mistake and brings it to the next cell."""

import numpy as np

from _b1_09 import GREY, cell, loop, phage, ring, say, turn, w
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:b1-09-transduction
W, H = w(1), 3.55
VX, VY = 1.28, 0.70
CW, CH = 1.75, 0.80
CYC = -0.24


def squiggle(c, x, y, s=0.10, angle=0.0):
    t = np.linspace(0, 1, 30)
    c.path(turn(np.stack([s * (t - 0.5) * 2, 0.35 * s * np.sin(12 * t)], axis=1), x, y, angle), color=GREY, width=1.1)


@figure("b1-09-transduction-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: a phage stands on a rod-shaped cell and its grey DNA goes in. The cell has a blue loop of DNA with one thick red gene. Panel b: the "
            "loop is cut into blue pieces, one of them with the red gene, and empty heads and grey phage DNA lie between them. Panel c: the cell has burst. Three phages "
            "carry grey DNA, and one carries the red piece. Panel d: the phage with the red piece stands on a second cell, and the red gene lies in the blue loop of this "
            "cell.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-VX, VX, -VY, VY)
    # a
    cell(a, 0, CYC, CW, CH)
    loop(a, ring(0.12, CYC - 0.02, 0.60, 0.23, lobes=11), gene=(338, 370))
    phage(a, -0.52, CYC + CH / 2 + 0.268, 0.42, load=GREY)
    a.spline([(-0.52, CYC + CH / 2 - 0.02), (-0.55, CYC + 0.28), (-0.62, CYC + 0.18), (-0.58, CYC + 0.06), (-0.66, CYC - 0.04)], color=GREY, width=1.2)
    say(a, 0.50, 0.42, "phage DNA goes in")
    a.caption = "infection"
    # b
    cell(b, 0, CYC, CW, CH)
    p = ring(0.0, CYC, 0.68, 0.29, lobes=11)
    for i in range(0, 360, 60):
        b.path(np.take(p, range(i + 6, i + 50), axis=0, mode="wrap"), color="dna", width=1.2)
    b.path(np.take(p, range(306, 338), axis=0), color="accent", width=3.2)
    for x, y in ((-0.30, 0.02), (0.02, -0.10), (0.30, 0.07)):
        phage(b, x, CYC + y, 0.34, tail=False)
    for x, y, g in ((-0.10, 0.12, 20), (0.12, 0.16, -30), (-0.18, -0.15, 60), (0.20, -0.20, 10)):
        squiggle(b, x, CYC + y, 0.07, g)
    say(b, 0, 0.42, "cut DNA, new heads")
    b.caption = "the DNA of the cell is cut"
    # c
    cell(d, 0, CYC, CW, CH, dash="dashed", fill="white", inner=False)
    for x, y, load, g in ((-0.86, 0.06, GREY, 20), (-0.28, -0.08, GREY, 0), (0.28, -0.04, "accent", 0), (0.86, 0.02, GREY, -20)):
        phage(d, x, CYC + y + 0.22, 0.56, g, load=load)
    say(d, 0.30, 0.45, "a gene of the cell")
    d.path([(0.28, 0.35), (0.28, 0.17)], color="ink", width=0.6)
    d.caption = "one head holds a wrong piece"
    # d
    cell(e, 0, CYC, CW, CH, angle=0)
    loop(e, ring(0.12, CYC - 0.02, 0.60, 0.23, lobes=8), gene=(148, 180))
    phage(e, -0.52, CYC + CH / 2 + 0.268, 0.42)
    e.arrow((-0.52, CYC + CH / 2 - 0.02), (-0.50, CYC + 0.13), color="accent", width=1.6)
    say(e, 0.50, 0.42, "another cell")
    e.caption = "the piece goes in"
