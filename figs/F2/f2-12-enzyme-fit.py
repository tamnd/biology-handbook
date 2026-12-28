"""F2, Chapter 12, fig:enzyme-fit. One turn of an enzyme: substrate binds, reacts, products leave, enzyme unchanged."""

import math

from _f2_12 import CODE, enzyme, substrate, w
from _f2_kit import lines
from bhb.figlib import figure

PITCH = 1.72


@figure("f2-12-enzyme-fit", size=(w(0.9), 2.4),
        alt="Three panels left to right showing one turn of an enzyme. In the first, a large rounded protein shape has"
            " a notch, the active site, and a small two-part substrate molecule approaches it. In the second, the"
            " substrate sits in the notch, held snugly, with a small burst mark showing the reaction happening. In the"
            " third, the substrate has split into two product pieces that leave the notch, and the protein is"
            " unchanged, ready again. An arrow runs along the bottom marked the enzyme is unchanged and used again.")
def enzyme_fit(c):
    for i, words in enumerate((r"the substrate\\approaches", r"it is held\\and it reacts", r"the products\\leave")):
        x = i * PITCH
        enzyme(c, x, 0)
        lines(c, (x, 1.12), words, pos="above")
    substrate(c, 0, 0.93)
    c.arrow((0, 0.76), (0, 0.5), color="muted", width=1.1)
    c.segment((0.2, 0.36), (0.6, 0.72), color="muted", width=0.7)
    lines(c, (0.62, 0.8), r"active\\site", pos="right", align="left")
    substrate(c, PITCH, 0.27)
    for a in (20, 55, 90, 125, 160):
        p, q = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((PITCH + 0.33 * p, 0.42 + 0.22 * q), (PITCH + 0.48 * p, 0.42 + 0.37 * q), color="accent", width=1.3)
    substrate(c, 2 * PITCH, 0.93, apart=0.2)
    for s in (-1, 1):
        c.arrow((2 * PITCH + s * 0.13, 0.5), (2 * PITCH + s * 0.28, 0.76), color="muted", width=1.1)
    c.arrow((-0.55, -0.62), (2 * PITCH + 0.55, -0.62), color="accent", width=1.2)
    c.text((PITCH, -0.65), "the enzyme is unchanged and used again", pos="below", color="accent")
