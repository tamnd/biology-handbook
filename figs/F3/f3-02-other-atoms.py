"""F3, Chapter 2, fig:other-atoms. Four small molecules that carry an oxygen, a nitrogen or a charge. The rule for
carbon does not hold for these atoms: their letters are drawn, and so are their hydrogens and any charge. Drawn at
true size with bhb.figlib.mol from the SMILES of each molecule.
"""

from _f3_02 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM

ITEMS = [
    ("CCO", "ethanol", "O-H drawn"),
    ("CCN", "ethylamine", "N-H drawn"),
    ("CC(=O)O", "acetic acid", "two kinds of O"),
    ("CC(=O)[O-]", "acetate", "a charge drawn"),
]


@figure("f3-02-other-atoms", size=(w(1), 2.2),
        alt="Four skeletal drawings in a row. Ethanol: a short line with O H written at one end. Ethylamine: a short"
            " line with N H2 written at one end. Acetic acid: a short line to a carbon joined to one oxygen by a"
            " double bond and to an O H by a single bond. Acetate: the same, but the single-bonded oxygen is written"
            " O with a minus sign, a negative charge. In every drawing the carbon letters and the carbon hydrogens"
            " are left out, while the oxygen, the nitrogen, their hydrogens and the charge are drawn.")
def other_atoms(c):
    xs = [0.0, 1.4 * NM, 2.9 * NM, 4.5 * NM]
    for x, (smiles, name, note) in zip(xs, ITEMS, strict=True):
        mol.structure(c, smiles, at=(x, 0.0))
        c.text((x, 0.55 * NM), name, pos="above", size="footnotesize")
        c.text((x, -0.55 * NM), note, pos="below", size="footnotesize")
