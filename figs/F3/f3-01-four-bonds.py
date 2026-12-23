"""F3, Chapter 1, fig:four-bonds. Methane: one carbon joined to four hydrogen atoms.

The four bonds keep as far apart as they can, so they point to the corners of a tetrahedron, 109.5 degrees apart.
Drawn as a ball-and-stick model at true size with bhb.figlib.mol.
"""

from _f3_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f3-01-four-bonds", size=(w(0.65), 2.7),
        alt="A ball-and-stick model of methane: a central grey carbon ball joined by four sticks to four white"
            " hydrogen balls. Two bonds point up and two point down, so the four spread to the corners of a"
            " tetrahedron. The angle between two bonds, 109.5 degrees, is marked, and the formula CH4 is printed"
            " below.")
def four_bonds(c):
    part = mol.balls(c, "methane", at=(0.0, 0.0), sticks=True, letters=True)
    c.text((0.0, part.box[3] + 0.06 * NM), r"109.5°", pos="above", math=False)
    c.text((0.0, part.box[2] - 0.05 * NM), r"\mathrm{CH_4}\text{: four bonds, a tetrahedron}", pos="below", math=True)
