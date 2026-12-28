"""C1, Chapter 12, fig:camp-molecule. The structure of cyclic AMP: an adenine base, a five-carbon sugar, and one
phosphate that bridges two carbons of the sugar to close a ring. Above it, ATP with its chain of three phosphates, and
an arrow from ATP to cyclic AMP, the step that adenylyl cyclase runs. Cyclic AMP is a small ring, small enough to
spread fast. Drawn from the atoms of the molecule; schematic, not to scale."""

from _c1_kit import inches
from bhb.figlib import figure
from bhb.figlib.mol import small
from _c1_12 import ENERGY, ENZYME, MESSENGER, cyclase, ring


CODE = "C1"

# From PubChem (cid 6076): cyclic AMP is C10H12N5O6P, about 329 g/mol.
CAMP = small.record("cyclic AMP")
assert CAMP["formula"] == "C10H12N5O6P"
assert CAMP["cid"] == 6076

BOND = 0.42


@figure("c1-12-camp-molecule", size=(3.7, 3.45),
        alt="At the top, the structure of ATP, with an adenine base, a five-carbon sugar and a chain of three "
            "phosphates. A downward arrow labelled adenylyl cyclase leads to the structure of cyclic AMP below: the "
            "same adenine base and sugar, but now a single phosphate bridges two carbons of the sugar to close a small "
            "ring. Its formula is C10H12N5O6P, about 329 grams per mole.")
def camp_molecule(c):
    inches(c, 3.7, 3.45)
    small.structure(c, "ATP", at=(1.75, 2.72), bond=0.235)
    c.text((0.02, 3.24), "ATP", pos="right", color=ENERGY, gap=0)
    c.arrow((1.6, 2.02), (1.6, 1.58), color=ENZYME, width=1.6)
    c.text((1.72, 1.8), "adenylyl cyclase", pos="right", color=ENZYME, gap=0)
    small.structure(c, "cyclic AMP", at=(1.6, 0.92), bond=0.235)
    c.text((0.02, 1.24), "cyclic AMP", pos="right", color=MESSENGER, gap=0)
    c.label((3.55, 0.1), r"\mathrm{C_{10}H_{12}N_5O_6P},\ 329\ \mathrm{g/mol}", pos="left", color="muted", gap=0)
