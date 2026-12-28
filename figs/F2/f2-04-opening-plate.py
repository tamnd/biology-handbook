"""F2, Chapter 4, fig:opening-plate. One water molecule drawn four ways: the chemical formula, a ball-and-stick
model, a space-filling model and a charge map. Each picture shows one truth and hides another. Lengths in
nanometres; the molecule is drawn at true size.
"""

import math

from _f2_04 import w
from bhb.figlib import bio, figure, mol, tint

NM = bio.shape.NM
BOND = 0.096 * NM                      # the O-H bond length of water (benedict1956)
HALF = math.radians(104.5) / 2         # half the bond angle


def charge_map(c, cx, cy):
    """Water as a map of charge: a red cloud of extra electrons on the oxygen, blue on the two hydrogens."""
    o = (cx, cy - 0.03 * NM)
    c.circle(o, 0.075 * NM, fill=tint("energy", 0.55), color="none")
    c.text((cx, o[1] - 0.08 * NM), r"2\,\delta^-", pos="below", math=True)
    for s in (-1, 1):
        h = (cx + s * BOND * math.sin(HALF), o[1] + BOND * math.cos(HALF))
        c.circle(h, 0.05 * NM, fill=tint("water", 0.5), color="none")
        c.text(h, r"\delta^+", math=True)
    c.arrow((cx, o[1] + 0.05 * NM), (cx, o[1] - 0.06 * NM), color="ink", width=1.1)


@figure("f2-04-opening-plate", size=(w(1), 2.2),
        alt="Water drawn four ways in a row, each with its name above and what it hides below. One, the formula H2O,"
            " which hides the shape. Two, a ball-and-stick model: a red oxygen ball joined by two sticks to two white"
            " hydrogen balls, bent in a wide V. Three, a space-filling model: the same atoms as fat overlapping"
            " spheres. Four, a hand-drawn charge map: the oxygen marked with a double delta-minus and each hydrogen"
            " with a delta-plus, and an arrow for the pull toward the oxygen. A scale bar of 0.1 nanometres stands"
            " below.")
def opening_plate(c):
    pitch = 0.42 * NM                  # the hydrogens stand up in all four, as in the models of the library
    xs = [i * pitch for i in range(4)]
    labels = ["formula", "ball and stick", "space-filling", "charge map"]
    hides = ["hides the shape", "hides the room", "hides the bonds", "hides the atoms"]
    c.text((xs[0], 0.0), r"\mathrm{H_2O}", math=True, size="large")
    mol.balls(c, "water", at=(xs[1], 0.0), sticks=True, letters=True)
    mol.balls(c, "water", at=(xs[2], 0.0), letters=True)
    charge_map(c, xs[3], 0.0)
    for x, lab, hide in zip(xs, labels, hides, strict=True):
        c.text((x, 0.2 * NM), lab, pos="above")
        c.text((x, -0.2 * NM), hide, pos="below")
    bio.scale_bar(c, (xs[1] - 0.05 * NM, -0.32 * NM), 0.1 * NM, text="0.1 nm")
