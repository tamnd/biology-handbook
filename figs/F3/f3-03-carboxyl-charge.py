"""F3, Chapter 3, fig:carboxyl-charge. The carboxyl group gives up its proton. On the left, acetic acid with a whole
carboxyl group; on the right, acetate, the same molecule after the proton has left, carrying a negative charge. At the
pH of the body almost every carboxyl group is in the charged form on the right.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM
RED = GROUPS["carboxyl group"]


@figure("f3-03-carboxyl-charge", size=(w(0.85), 2.1),
        alt="Two line structures side by side, each with the carboxyl group lit on a dark red patch. On the left,"
            " acetic acid, whose carboxyl ends in O H, labelled whole acid. A double arrow points right, marked"
            " loses a proton, with plus H plus written below it. On the right, acetate, whose carboxyl now ends in O"
            " with a minus charge, labelled charged form. A note says at the pH of the body almost every carboxyl"
            " group is the charged form.")
def carboxyl_charge(c):
    mol.structure(c, "CC(=O)O", at=(0, 0), mark={"carboxyl group": RED})
    c.text((0.25 * NM, -0.85 * NM), "acetic acid", pos="below", color=RED)
    c.text((0.25 * NM, -1.18 * NM), "whole acid", pos="below", size="footnotesize", color="mutedtext")
    c.arrow((1.2 * NM, 0.2 * NM), (1.95 * NM, 0.2 * NM))
    c.arrow((1.95 * NM, 0.02 * NM), (1.2 * NM, 0.02 * NM), color="muted")
    c.text((1.58 * NM, 0.35 * NM), "loses a proton", pos="above", size="footnotesize")
    c.label((1.58 * NM, -0.3 * NM), r"+\,\mathrm{H^+}", size="footnotesize", color="mutedtext")
    mol.structure(c, "acetate", at=(2.5 * NM, 0), mark={"carboxyl group": RED})
    c.text((2.75 * NM, -0.85 * NM), "acetate", pos="below", color=RED)
    c.text((2.75 * NM, -1.18 * NM), "charged form", pos="below", size="footnotesize", color="mutedtext")
