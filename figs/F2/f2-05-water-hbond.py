"""F2, Chapter 5, fig:water-hbond. A hydrogen bond between two water molecules: a hydrogen of the left molecule
points at a lone pair on the oxygen of the right molecule, joined by a dotted line. The O-O distance is about 0.28 nm."""

import numpy as np

from _f2_05 import CODE, WATER, w, water_molecule
from bhb.figlib import figure


@figure("f2-05-water-hbond", size=(w(0.7), 2.4), aspect="auto",
        alt="Two bent water molecules. Each has an oxygen with a small minus mark and two hydrogens with small plus"
            " marks. A hydrogen of the left molecule points straight at the oxygen of the right molecule, joined by a"
            " dotted line labelled the hydrogen bond. The distance between the two oxygen atoms is marked as about"
            " 0.28 nanometres.")
def water_hbond(c):
    left = (0.0, 0.0)
    right = (2.2, 0.0)
    r = 0.22
    hs_l = water_molecule(c, left, r=r, angle=-18)
    water_molecule(c, right, r=r, angle=180 + 40)

    # the donating hydrogen is the one of the left molecule nearest the right oxygen
    donor = min(hs_l, key=lambda h: (h[0] - right[0]) ** 2 + (h[1] - right[1]) ** 2)
    donor = np.array(donor)
    acc = np.array(right)
    d = acc - donor
    start = donor + 0.12 * d
    end = acc - 0.42 * d
    c.segment(tuple(start), tuple(end), color="accent", width=1.4, dash="dotted")
    c.text(((start[0] + end[0]) / 2, (start[1] + end[1]) / 2 + 0.28), "hydrogen bond",
           pos="above", size="footnotesize", color="accent")

    # the O-O distance
    c.arrow((left[0], -0.95), (right[0], -0.95), color="muted", width=0.8)
    c.arrow((right[0], -0.95), (left[0], -0.95), color="muted", width=0.8)
    c.text(((left[0] + right[0]) / 2, -0.95), "\u2248 0.28 nm", pos="below",
           size="footnotesize", color="mutedtext")

    c.text((left[0] - 0.1, 0.8), "donor", pos="above", size="footnotesize", color="mutedtext")
    c.text((right[0] + 0.1, 0.8), "acceptor", pos="above", size="footnotesize", color="mutedtext")
