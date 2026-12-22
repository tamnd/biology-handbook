"""C1, Chapter 12, fig:camp-molecule. The structure of cyclic AMP: an adenine base, a five-carbon sugar, and one
phosphate that bridges two carbons of the sugar to close a ring. Above it, ATP with its chain of three phosphates, and
an arrow from ATP to cyclic AMP, the step that adenylyl cyclase runs. Cyclic AMP is a small ring, small enough to
spread fast. Drawn from the atoms of the molecule; schematic, not to scale."""

from bhb.figlib import figure
from bhb.figlib.mol import small

from _c1_12 import ENERGY, ENZYME, MESSENGER

CODE = "C1"

# From PubChem (cid 6076): cyclic AMP is C10H12N5O6P, about 329 g/mol.
CAMP = small.record("cyclic AMP")
assert CAMP["formula"] == "C10H12N5O6P"
assert CAMP["cid"] == 6076

BOND = 0.42


@figure("c1-12-camp-molecule", size=(2.65, 3.4),
        alt="At the top, the structure of ATP, with an adenine base, a five-carbon sugar and a chain of three "
            "phosphates. A downward arrow labelled adenylyl cyclase leads to the structure of cyclic AMP below: the "
            "same adenine base and sugar, but now a single phosphate bridges two carbons of the sugar to close a small "
            "ring. Its formula is C10H12N5O6P, about 329 grams per mole.")
def camp_molecule(c):
    small.structure(c, "ATP", at=(0.0, 9.2), bond=BOND)
    c.text((2.6, 9.2), "ATP", pos="right", color=ENERGY, math=False)

    c.arrow((0.0, 5.6), (0.0, 3.4), color=ENZYME, width=1.3)
    c.text((0.3, 4.5), "adenylyl cyclase", pos="right", color=ENZYME, math=False)

    small.structure(c, "cyclic AMP", at=(0.0, 0.0), bond=BOND)
    c.text((0.0, -2.6), "cyclic AMP", pos="below", color=MESSENGER, math=False)
    c.label((0.0, -3.2), r"\mathrm{C_{10}H_{12}N_5O_6P},\ \approx 329\ \mathrm{g/mol}",
            pos="below", color="muted", size="footnotesize")
