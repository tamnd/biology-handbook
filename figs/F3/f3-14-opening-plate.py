"""F3, Chapter 14, fig:f3-14-opening-plate. A cut apple browns in the air; with lemon juice it stays pale."""

import math

import numpy as np
from _f3_14 import apple, catechol
from _f3_kit import CODE, chem, inch, known, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-14-opening-plate",
    size=(5.29, 3.5),
    alt="A plate in two halves. On the left, a cut apple left in the air turns from pale to brown over a few"
    " minutes, drawn as three halves that darken. A close-up shows the chemistry: a carbon ring with two O"
    " H groups loses two hydrogens, and the ring ends with two double bonds to oxygen, labelled oxidation,"
    " loss of hydrogen. On the right, a second cut apple beside a slice of lemon, headed brushed with"
    " lemon juice, stays pale. Its close-up shows the structure of vitamin C, with an arrow marked two H"
    " from it to O 2, labelled vitamin C, an antioxidant, takes the hit. A caption reads oxygen browns the"
    " apple by taking its hydrogens; an antioxidant keeps it pale by giving its own.")
def opening_plate(c):
    inch(c)
    c.text((1.3, 1.62), "left in the air", pos="center")
    for x, k in ((0.35, 0.88), (1.3, 0.55), (2.2, 0.1)):
        apple(c, (x, 1.1), 0.3, "membrane", k)
    for x in (0.825, 1.75):
        c.arrow((x - 0.11, 1.1), (x + 0.11, 1.1), color="muted", width=1.1)
    c.text((1.3, 0.65), "a few minutes", pos="center", color="muted")
    c.segment((2.75, 1.65), (2.75, -1.35), color="muted", width=0.7)
    catechol(c, (0.35, -0.3), hi="O1 O2 C1-O1 C2-O2")
    c.arrow((1.02, -0.3), (1.52, -0.3), width=1.3)
    c.label((1.27, -0.25), r"-2\,\mathrm{H}", pos="above", gap=0, color="accent")
    catechol(c, (1.88, -0.3), oxidised=True)
    lines(c, (1.3, -0.9), "oxidation:|loss of hydrogen", pos="below", gap=0, color="accent")
    c.text((4.0, 1.62), "brushed with lemon juice", pos="center")
    apple(c, (3.55, 1.1), 0.3, "membrane", 0.88)
    c.circle((4.45, 1.1), 0.25, fill=tint("membrane", 0.7), color="membrane", width=1.8)
    for k in range(8):
        u = np.array([math.cos(math.pi * k / 4 + 0.2), math.sin(math.pi * k / 4 + 0.2)])
        c.segment(np.array([4.45, 1.1]) + 0.04 * u, np.array([4.45, 1.1]) + 0.21 * u, color="membrane", width=1.0)
    c.text((3.55, 0.65), "stays pale", pos="center", color="muted")
    known(c, (3.55, -0.32), "ascorbic acid", b=0.235, hi="", width=1.2)
    c.arrow((4.36, -0.32), (4.75, -0.32), width=1.3, color="dna")
    c.label((4.55, -0.27), r"2\,\mathrm{H}", pos="above", gap=0, color="dna")
    chem(c, (4.95, -0.32), "O2")
    lines(c, (4.0, -0.9), "vitamin C,|an antioxidant, takes the hit", pos="below", gap=0, color="dna")
    lines(
        c,
        (2.63, -1.45),
        "oxygen browns the apple by taking its hydrogens;|an antioxidant keeps it pale by giving its own",
        pos="below",
        gap=0,
        color="muted",
    )
