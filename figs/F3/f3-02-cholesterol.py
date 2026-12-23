"""F3, Chapter 2, fig:cholesterol. One skeletal drawing of cholesterol, a molecule of 74 atoms. The same rules that
read pentane read this: every corner and end is a carbon, the hydrogens are filled to four, and only the oxygen and
its hydrogen are written. Drawn at true size with bhb.figlib.mol.
"""

from _f3_02 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f3-02-cholesterol", size=(w(0.9), 2.6),
        alt="The skeletal formula of cholesterol: four rings fused together, three of six carbons and one of five, a"
            " short branched tail on the right, and an O H group at the lower left. No carbon letters and no carbon"
            " hydrogens are drawn. A note reads: 27 carbons, 46 hydrogens and 1 oxygen, 74 atoms, in one line. The"
            " molecular formula C27H46O is printed below. A scale bar of 0.5 nanometre stands under the drawing.")
def cholesterol(c):
    part = mol.structure(c, "cholesterol", at=(0.0, 0.0), mark=["hydroxyl group"])
    out = part.outline
    lo = out[:, 1].min()
    c.label((0.0, lo - 0.18 * NM), r"\mathrm{C_{27}H_{46}O}", pos="below")
    c.text((0.0, out[:, 1].max() + 0.12 * NM), "74 atoms in one line", pos="above", size="footnotesize")
    bio.scale_bar(c, (out[:, 0].min(), lo - 0.5 * NM), 0.5 * NM, text="0.5 nm")
