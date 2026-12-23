"""F3, Chapter 3, fig:phosphate-ladder. One, two and three phosphate groups in a row. AMP carries one phosphate, ADP
two, ATP three. Each extra phosphate stores more of the energy that the cell spends. The phosphate groups are lit in
orange.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM
ORANGE = GROUPS["phosphate group"]

ITEMS = [
    ("AMP", "AMP", "one phosphate"),
    ("ADP", "ADP", "two phosphates"),
    ("ATP", "ATP", "three phosphates"),
]
DX = 3.4 * NM


@figure("f3-03-phosphate-ladder", size=(w(1), 2.8),
        alt="Three line structures in a row, each the same adenine base and ribose sugar with a different number of"
            " phosphate groups, all phosphates lit on orange patches. AMP, on the left, has one phosphate, labelled"
            " one phosphate. ADP, in the middle, has a chain of two phosphates, labelled two phosphates. ATP, on the"
            " right, has a chain of three phosphates, labelled three phosphates. A note says each extra phosphate"
            " stores more of the energy the cell spends.")
def phosphate_ladder(c):
    for k, (name, label, note) in enumerate(ITEMS):
        x = k * DX
        mol.structure(c, name, at=(x, 0), mark={"phosphate group": ORANGE})
        c.text((x, -1.35 * NM), label, pos="below", color=ORANGE)
        c.text((x, -1.68 * NM), note, pos="below", size="footnotesize", color="mutedtext")
