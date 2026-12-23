"""F3, Chapter 3, fig:opening-plate. A gallery of functional groups on real molecules of the body, one colour for each
group. Each molecule is drawn at true size, with its working group on a tint of its own colour. The structure of a
chemist: carbon atoms are the corners and ends of the lines, and their hydrogens are not drawn.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM

# one body molecule for each group, with the group to light up and the name to print
ITEMS = [
    ("ethanol", "hydroxyl group", "hydroxyl", "in drink and in cells"),
    ("pyruvate", "carbonyl group", "carbonyl", "the hub of metabolism"),
    ("acetate", "carboxyl group", "carboxyl", "the acid of vinegar"),
    ("dopamine", "amino group", "amino", "a signal of the brain"),
    ("cysteine", "thiol group", "thiol", "an amino acid"),
    ("AMP", "phosphate group", "phosphate", "a piece of ATP and of RNA"),
]
COLS = 3
DX = 1.5 * NM
DY = 1.9 * NM


@figure("f3-03-opening-plate", size=(w(1), 3.1),
        alt="A gallery of six molecules of the body, drawn as line structures at true size, in two rows of three. On"
            " each molecule one small part, its functional group, is lit up on a coloured patch, and a different"
            " colour is used for each group. Ethanol has a blue hydroxyl group, labelled hydroxyl. Pyruvate has a"
            " purple carbonyl group, labelled carbonyl. Acetate has a dark red carboxyl group, labelled carboxyl."
            " Dopamine has a magenta amino group, labelled amino. Cysteine has an olive thiol group, labelled thiol."
            " AMP has an orange phosphate group, labelled phosphate. The caption says the group is the part that does"
            " the work.")
def opening_plate(c):
    for k, (name, group, label, note) in enumerate(ITEMS):
        col, row = k % COLS, k // COLS
        x = col * DX
        y = -row * DY
        mol.structure(c, name, at=(x, y), mark={group: GROUPS[group]})
        c.text((x, y + 0.72 * NM), label, pos="above", color=GROUPS[group])
        c.text((x, y - 0.66 * NM), note, pos="below", size="footnotesize", color="mutedtext")
