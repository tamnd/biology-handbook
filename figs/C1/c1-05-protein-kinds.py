"""C1, Chapter 5, fig:protein-kinds. Three ways a protein meets the lipid bilayer: transmembrane (integral),
lipid-anchored and peripheral.

A schematic, not to scale. The buried middle of the transmembrane protein is drawn in the tail colour, because it is
water-fearing like the tails that surround it; its ends, which stand in the water, are in the head colour. The rust
accent marks that one idea, the water-fearing middle."""

import numpy as np  # noqa: F401

from bhb.figlib import FULL, figure, tint

from _c1_05 import CODE, HEAD, PROTEIN, TAIL, TAIL_FILL, bilayer, lipid, protein_blob  # noqa: F401

ACCENT = "accent"


@figure("c1-05-protein-kinds", size=(FULL, 2.3),
        alt="A strip of bilayer with three proteins. On the left a blob passes right through both layers and sticks "
            "out on each side, labelled transmembrane. In the middle a protein rests on the top surface, tied to a "
            "single lipid tail that dips into the layer, labelled lipid-anchored. On the right a protein sits lightly "
            "on the surface, touching the heads only, labelled peripheral.")
def protein_kinds(c):
    x0, x1 = 0.8, 12.2
    ym, length = 2.6, 0.85
    bilayer(c, x0, x1, ym, 0.82, length, head_r=0.15, tail_len=0.5, width=0.9)
    top, bot = ym + length, ym - length

    # left: a transmembrane (integral) protein, through both layers and out each side
    xt, w = 2.3, 0.78
    c.rounded_rect(xt - w / 2, bot, xt + w / 2, top, 0.18, color=TAIL, width=1.1, fill=TAIL_FILL)
    c.rounded_rect(xt - w / 2, top - 0.1, xt + w / 2, top + 0.6, 0.18, color=HEAD, width=1.1, fill=tint(HEAD, 0.15))
    c.rounded_rect(xt - w / 2, bot - 0.6, xt + w / 2, bot + 0.1, 0.18, color=HEAD, width=1.1, fill=tint(HEAD, 0.15))
    bxr = xt - w / 2 - 0.18
    c.segment((bxr, bot), (bxr - 0.14, bot), color=ACCENT, width=1.1)
    c.segment((bxr - 0.14, bot), (bxr - 0.14, top), color=ACCENT, width=1.1)
    c.segment((bxr - 0.14, top), (bxr, top), color=ACCENT, width=1.1)
    c.label((bxr - 0.2, (bot + top) / 2), "water-fearing", pos="left", color=ACCENT, math=False)
    c.text((xt, 0.3), "transmembrane (integral)", pos="center")

    # middle: a lipid-anchored protein, held above the top face by a single tail that dips into the top leaflet
    xa = 6.4
    protein_blob(c, (xa, top + 0.55), 0.8, 0.5)
    tail_pts = [(xa + 0.08 * np.sin(3 * np.pi * t), top + 0.3 - 0.42 * t) for t in np.linspace(0, 1, 16)]
    c.spline(tail_pts, color=TAIL, width=0.9)
    c.text((xa, 0.3), "lipid-anchored", pos="center")

    # right: a peripheral protein, sitting lightly on the top face, touching the heads only
    xp = 10.6
    protein_blob(c, (xp, top + 0.3), 0.9, 0.5)
    c.text((xp, 0.3), "peripheral", pos="center")
