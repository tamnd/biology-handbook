"""F2, Chapter 4, fig:methane. Methane, one carbon with four hydrogens. The four bonds keep as far apart as they
can, so they point to the corners of a tetrahedron, 109.5 degrees apart. Drawn as a ball-and-stick model at true
size."""

import math

from _f2_04 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f2-04-methane", size=(w(0.7), 2.6),
        alt="A ball-and-stick model of methane: a central grey carbon ball joined by four sticks to four white"
            " hydrogen balls. One bond points up and three point down and outwards, one of them towards the reader,"
            " so the four spread to the corners of a tetrahedron. The angle between two bonds, 109.5 degrees, is"
            " marked. A label reads CH4, tetrahedral.")
def methane(c):
    part = mol.balls(c, "methane", at=(0.0, 0.0), sticks=True, letters=True)
    # the angle between the bond that points up and the one that points down to the right
    arc = [(0.075 * NM * math.cos(math.radians(a)), 0.075 * NM * math.sin(math.radians(a))) for a in range(-22, 87, 4)]
    c.path(arc, color="ink", width=0.9)
    c.text((0.075 * NM, 0.05 * NM), "109.5°", pos="above right")
    c.text((0.0, part.box[2] - 0.05 * NM), r"\mathrm{CH_4}\text{, tetrahedral}", pos="below", math=True)
