"""F3, Chapter 1, fig:skeletons-of-life. Three molecules of the body as carbon frames: glucose, palmitate, alanine.

Drawn with bhb.figlib.mol.structure at true relative size: glucose is a ring, palmitate a long chain, alanine a
frame of two carbon atoms. The groups of other atoms are drawn where the chemistry happens.
"""

from _f3_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure, mol

BOND = mol.small.BOND


@figure("f3-01-skeletons-of-life", size=(w(1), 2.8),
        alt="Three molecules drawn as skeletal structures. Top left, glucose, a six-membered ring with five carbon"
            " atoms and one oxygen, with oxygen-hydrogen groups around it, labelled glucose, a ring. Top right,"
            " alanine, a short frame of two carbon atoms, one with a nitrogen group and the other double-bonded to"
            " oxygen, labelled alanine, a frame of two. Along the bottom, palmitate, a long straight zigzag of"
            " sixteen carbon atoms ending in a carbon double-bonded to oxygen, labelled palmitate, a chain.")
def skeletons_of_life(c):
    g = mol.structure(c, "glucose", at=(-9 * BOND, 6 * BOND))
    c.text((g.centre[0], g.box[2] - 1.3 * BOND), "glucose: a ring", pos="center", size="footnotesize")

    a = mol.structure(c, "alanine", at=(9 * BOND, 6 * BOND))
    c.text((a.centre[0], a.box[2] - 1.3 * BOND), "alanine: a frame of two", pos="center", size="footnotesize")

    p = mol.structure(c, "palmitate", at=(0.0, -7 * BOND))
    c.text((p.centre[0], p.box[2] - 1.3 * BOND), "palmitate: a chain", pos="center", size="footnotesize")
