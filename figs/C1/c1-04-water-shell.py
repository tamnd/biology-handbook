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


@figure("c1-04-water-shell", size=(HALF, 2.4),
        alt="A folded protein in the middle, drawn as a lumpy ball. A ring of small water molecules clings to its "
            "surface, drawn ordered and close. Beyond the ring the water is drawn loose and in every direction. A few "
            "ions sit among the loose water. A bracket marks the ordered ring as the hydration shell.")
def water_shell(c):
    assert abs(PROTEIN_R / WATER_R - 16.7) < 0.5    # the protein is about 17 water molecules across, so 5 nm to 0.3 nm
    blob_at(c, (0, 0), PROTEIN_R, "protein", seed=7)

    # The hydration shell: water molecules in an even ring that clings to the surface. The ring is ordered.
    for k in range(18):
        a = 2 * np.pi * k / 18
        drop(c, (SHELL_R * np.cos(a), SHELL_R * np.sin(a)), WATER_R, WATER)

    # Beyond the ring the water is loose and points every way, with a few ions among it.
    rs = np.random.default_rng(31)
    for _ in range(150):
        rad = rs.uniform(SHELL_R + 0.5, 8.5)
        a = rs.uniform(0, 2 * np.pi)
        drop(c, (rad * np.cos(a), rad * np.sin(a)), WATER_R, WATER)
    for _ in range(6):
        rad = rs.uniform(SHELL_R + 1.0, 8.0)
        a = rs.uniform(0, 2 * np.pi)
        drop(c, (rad * np.cos(a), rad * np.sin(a)), 0.28, SMALL)

    # The bracket in the accent marks the held ring: this is the one thing to see.
    c.circle((0, 0), SHELL_R + 0.25, color="accent", width=0.7, dash="dashed")
    c.brace((-SHELL_R - 0.5, -SHELL_R - 0.5), (SHELL_R + 0.5, -SHELL_R - 0.5), color="accent")
    c.text((0, -SHELL_R - 1.9), "the held water", pos="center", color="accent")
