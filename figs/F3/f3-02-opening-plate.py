"""F3, Chapter 2, fig:opening-plate. One molecule of glucose drawn six ways, from the formula to a space-filling
model. Each drawing keeps some of the truth and drops the rest. The structures are drawn at true size with
bhb.figlib.mol; glucose is the ring form that the molecule takes in water.
"""

import numpy as np

from _f3_02 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM
BOND = 0.15 * NM           # the bond length that mol.structure uses


def flat_centre(name):
    """The centre of the flat structure of a molecule, so it can be placed on a point."""
    d = mol.record(name)
    xy = np.array([a[1:3] for a in d["atoms"]], float) * BOND
    return xy.mean(axis=0)


def solid_centre(name):
    """The centre of the space model of a molecule, so it can be placed on a point."""
    d = mol.record(name, solid=True)
    xyz = np.array([a[1:] for a in d["solid"]], float) * 1e-4
    return xyz[:, :2].mean(axis=0)


@figure("f3-02-opening-plate", size=(w(1), 3.5),
        alt="One glucose molecule drawn six ways, in two rows of three. First, the molecular formula C6H12O6, which"
            " says how many atoms of each kind but nothing about how they join. Second, a condensed formula written"
            " on one line, HOCH2(CHOH)4CHO, the open-chain form. Third, the skeletal formula: a six-sided ring with"
            " one corner an oxygen, and short lines to five oxygen-hydrogen groups, with no carbon letters and no"
            " carbon hydrogens drawn. Fourth, the same skeletal ring with the five hydroxyl groups shaded, to pick"
            " them out. Fifth, a ball-and-stick model: grey carbon, red oxygen and white hydrogen balls joined by"
            " sticks. Sixth, a space-filling model: the same atoms as solid overlapping balls, which shows the room"
            " the molecule takes. A scale bar of 0.2 nanometre stands under the models.")
def opening_plate(c):
    dx, dy = 1.7 * NM, 2.7 * NM
    cols = [0.0, dx, 2 * dx]
    top, bot = 0.0, -dy
    labels = ["molecular formula", "condensed formula", "skeletal formula",
              "groups picked out", "ball and stick", "space-filling"]
    keep = ["which atoms", "the order on a line", "the frame of bonds",
            "where the groups are", "the angles", "the room it takes"]
    fc = flat_centre("glucose")
    sc = solid_centre("glucose")
    # row 1
    c.label((cols[0], top), r"\mathrm{C_6H_{12}O_6}", pos="center")
    c.label((cols[1], top), r"\mathrm{HOCH_2(CHOH)_4CHO}", pos="center", size="footnotesize")
    mol.structure(c, "glucose", at=(cols[2] - fc[0], top - fc[1]))
    # row 2
    mol.structure(c, "glucose", at=(cols[0] - fc[0], bot - fc[1]), mark=["hydroxyl group"])
    mol.balls(c, "glucose", at=(cols[1] - sc[0], bot - sc[1]), sticks=True, letters=True)
    mol.balls(c, "glucose", at=(cols[2] - sc[0], bot - sc[1]), letters=True)
    for i, (lab, kp) in enumerate(zip(labels, keep, strict=True)):
        x = cols[i % 3]
        y = top if i < 3 else bot
        c.text((x, y + 1.0 * NM), lab, pos="above", size="footnotesize")
        c.text((x, y - 1.0 * NM), kp, pos="below", size="footnotesize")
    bio.scale_bar(c, (cols[0] - 0.55 * NM, bot - 1.5 * NM), 0.2 * NM, text="0.2 nm")
