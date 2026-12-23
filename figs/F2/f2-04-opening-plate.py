"""F2, Chapter 4, fig:opening-plate. One water molecule drawn four ways: the chemical formula, a ball-and-stick
model, a space-filling model and a charge map. Each picture shows one truth and hides another. Lengths in
nanometres; the molecule is drawn at true size.
"""

import math

from _f2_04 import w  # noqa: F401
from bhb.figlib import bio, figure, mol, tint

NM = bio.shape.NM
BOND = 0.096 * NM                      # the O-H bond length of water (benedict1956)
HALF = math.radians(104.5) / 2         # half the bond angle


def charge_map(c, cx, cy):
    """Water as a map of charge: a red cloud of extra electrons on the oxygen, blue on the two hydrogens."""
    o = (cx, cy + 0.03 * NM)
    h1 = (cx - BOND * math.sin(HALF), o[1] - BOND * math.cos(HALF))
    h2 = (cx + BOND * math.sin(HALF), o[1] - BOND * math.cos(HALF))
    c.circle(o, 0.075 * NM, fill=tint("energy", 0.55), color="none")
    for h in (h1, h2):
        c.circle(h, 0.05 * NM, fill=tint("water", 0.5), color="none")
    c.text(o, r"\delta^-", pos="above", math=True)
    c.text(((h1[0] + h2[0]) / 2, h1[1] - 0.02 * NM), r"2\,\delta^+", pos="below", math=True)
    c.arrow((cx, o[1] - 0.09 * NM), (cx, o[1] + 0.06 * NM), color="ink", width=1.0)


@figure("f2-04-opening-plate", size=(w(1), 2.6),
        alt="One water molecule drawn four ways, side by side. First, the chemical formula H2O, which shows the"
            " atoms but not the shape. Second, a ball-and-stick model: a red oxygen ball and two white hydrogen"
            " balls, joined by sticks that make a wide V, so the molecule is bent. Third, a space-filling model: the"
            " same three atoms as overlapping solid balls, which shows the room the molecule takes. Fourth, a charge"
            " map: a red cloud of negative charge on the oxygen, marked delta minus, and blue positive charge on the"
            " two hydrogens, marked delta plus, with an arrow from the positive end to the negative end. A scale bar"
            " of 0.1 nanometre stands under the models.")
def opening_plate(c):
    xs = [0.0, 1.05 * NM, 2.10 * NM, 3.15 * NM]
    labels = ["formula", "ball and stick", "space-filling", "charge map"]
    hides = ["hides the shape", "hides the room", "hides the bonds", "hides the atoms"]
    mol.structure(c, "water", at=(xs[0], 0.0))
    mol.balls(c, "water", at=(xs[1], 0.0), sticks=True, letters=True)
    part = mol.balls(c, "water", at=(xs[2], 0.0), letters=True)
    charge_map(c, xs[3], 0.0)
    for x, lab, hide in zip(xs, labels, hides, strict=True):
        c.text((x, 0.30 * NM), lab, pos="above")
        c.text((x, -0.34 * NM), hide, pos="below")
    del part
    bio.scale_bar(c, (xs[0] - 0.12 * NM, -0.52 * NM), 0.1 * NM, text="0.1 nm")
