"""F3, Chapter 6, fig:f3-06-opening-plate. A dish of white crystals, and the glycine molecule with a charge at each
end."""

import math

import numpy as np
from _f3_kit import CODE, Mol, inch, lines, patch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-06-opening-plate",
    size=(5.29, 2.4),
    alt="A white crystalline solid in a small dish on the left, labelled glycine, a solid that melts near 233"
    " degrees and dissolves in water like table salt. On the right the glycine molecule is drawn as a"
    " zwitterion: a nitrogen group written H3N plus on the left, joined through a central carbon to a"
    " carboxyl group on the right that carries a negative charge, written COO minus. A red patch lies"
    " behind the positive end, marked plus end, and a blue patch behind the negative end, marked minus"
    " end, and a caption reads one molecule, a plus charge and a minus charge at once.")
def opening_plate(c):
    inch(c)
    c.path(
        [(0.05, 0.12), (1.65, 0.12), (1.45, -0.12), (0.25, -0.12)],
        closed=True,
        color="ink",
        width=1.2,
        fill=tint("ink", 0.93),
    )
    for x, y, s, a in (
        (0.45, 0.2, 0.17, 10),
        (0.7, 0.24, 0.2, 50),
        (0.97, 0.21, 0.19, 25),
        (1.22, 0.21, 0.17, 60),
        (0.83, 0.42, 0.18, 20),
        (1.06, 0.4, 0.15, 70),
        (0.6, 0.42, 0.13, 35),
    ):
        q = [
            np.array([x, y])
            + s * 0.72 * np.array([math.cos(math.radians(a + 90 * i)), math.sin(math.radians(a + 90 * i))])
            for i in range(4)
        ]
        c.polygon(q, color="ink", width=0.9, fill="white")
    c.path([(0.05, 0.12), (1.65, 0.12)], color="ink", width=1.2)
    lines(c, (0.85, -0.25), "glycine,|a white solid", pos="below", gap=0)
    c.text((0.85, 0.72), "melts near 233 degrees", pos="center", color="muted")
    m = Mol(
        c, (3.3, 0.05), "N:+H3N 0,0; C1 N -30; C2 C1 30; O1:O C2 90 =; O2:O- C2 -30", b=0.44, width=1.3, centre="C2=O1"
    )
    patch(c, [m["N"] + (-0.22, 0), m["N"]], "accent", 0.78, 0.15)
    patch(c, [m["C2"], m["O1"], m["O2"], m["O2"] + (0.08, 0)], "dna", 0.75, 0.15)
    c.text((3.12, 0.3), "plus end", pos="center", color="accent")
    c.text((4.95, 0.35), "minus end", pos="center", color="dna")
    lines(c, (3.85, -0.62), "one molecule, a plus charge|and a minus charge at once", pos="below", gap=0)
