"""C1, Chapter 4, fig:water-shell. Water held around a protein. Lengths in nanometres (the unit of the canvas)."""

import numpy as np

from _c1_04 import SMALL, WATER, blob_at

from bhb.figlib import HALF, figure, tint

CODE = "C1"

PROTEIN_R = 2.5    # a folded protein is about 5 nm across
WATER_R = 0.15     # a water molecule is about 0.3 nm across
SHELL_R = PROTEIN_R + 0.7


def drop(c, at, r, colour):
    c.circle(at, r, fill=tint(colour, 0.35), color=colour, width=0.3)


@figure("c1-04-water-shell", size=(HALF, 2.6),
        alt="A folded protein in the middle, drawn as a lumpy ball. A ring of small water molecules clings to its"
            " surface, drawn ordered and close. Beyond the ring the water is drawn loose and in every direction. A"
            " few ions sit among the loose water. A dashed circle marks the ordered ring as the hydration shell.")
def water_shell(c):
    assert abs(PROTEIN_R / WATER_R - 16.7) < 0.5    # the protein is about 17 water molecules across, so 5 nm to 0.3 nm
    c.view(-8.8, 8.8, -9.7, 7.9)
    blob_at(c, (0, 0), PROTEIN_R, "protein", seed=7)
    # The hydration shell: water molecules in an even ring that clings to the surface. The ring is ordered.
    for k in range(18):
        a = 2 * np.pi * k / 18
        drop(c, (SHELL_R * np.cos(a), SHELL_R * np.sin(a)), WATER_R, WATER)
    # Beyond the ring the water is loose, with a few ions among it. No two touch, and the way of the leader stays free.
    rs = np.random.default_rng(31)
    put = []
    while len(put) < 150:
        r = 0.28 if len(put) < 6 else WATER_R
        p = np.array([rs.uniform(-8.5, 8.5), rs.uniform(-7.6, 7.6)])
        if np.hypot(*p) < SHELL_R + 0.75 or (abs(p[0]) < 0.6 and p[1] < 0) or any(np.hypot(*(p - q)) < 0.62 for q in put):
            continue
        put.append(p)
        drop(c, tuple(p), r, SMALL if r > WATER_R else WATER)
    # The dashed ring in the accent marks the held water: this is the one thing to see.
    c.circle((0, 0), SHELL_R + 0.3, color="accent", width=0.8, dash="dashed")
    c.segment((0, -SHELL_R - 0.3), (0, -8.1), color="accent", width=0.6)
    c.text((0, -8.1), "the held water", pos="below", color="accent", gap=2)
