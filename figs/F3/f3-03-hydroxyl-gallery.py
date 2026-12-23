"""F3, Chapter 3, fig:hydroxyl-gallery. The hydroxyl group on three molecules of the body, from one to many. Ethanol
carries one, glycerol three, glucose five. The more hydroxyl groups a molecule has, the more it mixes with water.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM
BLUE = GROUPS["hydroxyl group"]

ITEMS = [
    ("ethanol", "ethanol", "one"),
    ("glycerol", "glycerol", "three"),
    ("glucose", "glucose", "five"),
]
DX = 2.3 * NM


@figure("f3-03-hydroxyl-gallery", size=(w(1), 2.4),
        alt="Three line structures in a row, each with every hydroxyl group lit on a blue patch. Ethanol, on the"
            " left, has one hydroxyl, labelled one. Glycerol, in the middle, has three hydroxyls, labelled three."
            " Glucose, a six-sided ring on the right, has five hydroxyls, labelled five. A note says the more"
            " hydroxyl groups, the more the molecule mixes with water.")
def hydroxyl_gallery(c):
    for k, (name, label, count) in enumerate(ITEMS):
        x = k * DX
        mol.structure(c, name, at=(x, 0), mark={"hydroxyl group": BLUE})
        c.text((x, -0.95 * NM), label, pos="below", color=BLUE)
        c.text((x, -1.28 * NM), count + " hydroxyl", pos="below", size="footnotesize", color="mutedtext")
