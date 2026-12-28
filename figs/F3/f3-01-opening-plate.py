"""F3, Chapter 1, fig:f3-01-opening-plate. Carvone in its two mirror forms, with the plants that smell of them.

The left form is R-(-)-carvone, spearmint, and the right form is S-(+)-carvone, caraway (leitereg1971). The right
drawing is the left one turned over, so the wedge stays a wedge.
"""

from _f3_01 import leaf, seed
from _f3_kit import CODE, Mol, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-opening-plate",
    size=(5.29, 3.0),
    alt="Two drawings of the same molecule, carvone, set on the left and the right of a tall mirror line down"
    " the middle. Each drawing is a six-membered carbon ring with a double bond, one oxygen drawn as a"
    " double bond to the ring, and a small branch with its own double bond. The right drawing is the exact"
    " mirror image of the left: same ring, same atoms, same bonds, but turned over. Below the left"
    " molecule is a sprig of spearmint and the word spearmint. Below the right molecule is a cluster of"
    " caraway seeds and the word caraway. A small nose icon sits on the mirror line between them.")
def opening_plate(c):
    inch(c)
    spec = (
        "C1 0,1; O C1 90 =; C2 C1 -30; C7 C2 30; C3 C2 -90 =; C4 C3 -150; C5 C4 150; C6 C5 90; C8 C5 -150 >;"
        "C9 C8 -90 =; C10 C8 150"
    )
    for x, flip in ((1.25, False), (4.0, True)):
        Mol(c, (x, 1.0), spec, "C6-C1", b=0.42, hi="O C1=O", flip=flip, width=1.2)
    c.segment((2.625, 2.1), (2.625, 1.28), color="muted", width=1.2, dash="dashed")
    c.segment((2.625, 0.72), (2.625, -1.15), color="muted", width=1.2, dash="dashed")
    # a nose, seen from the side
    c.spline(
        [(2.57, 1.24), (2.56, 1.13), (2.49, 0.99), (2.43, 0.90), (2.47, 0.83), (2.57, 0.83), (2.62, 0.78)],
        color="ink",
        width=1.3,
    )
    c.spline([(2.60, 0.98), (2.67, 0.94), (2.66, 0.86), (2.60, 0.85)], color="ink", width=1.0)
    c.spline([(2.51, 0.865), (2.545, 0.885), (2.58, 0.87)], color="ink", width=1.0)
    # a sprig of spearmint: pairs of leaves on a stem
    stem = [(0.72, -0.72), (1.0, -0.62), (1.3, -0.57), (1.62, -0.6)]
    c.spline(stem, color="plastid", width=1.4)
    for x, y, size in ((0.86, -0.67, 0.27), (1.12, -0.595, 0.24), (1.36, -0.57, 0.2)):
        for up in (1, -1):
            leaf(c, (x, y), 58 * up + 4, size)
    leaf(c, (1.6, -0.6), -4, 0.24)
    # caraway: curved seeds with ribs
    for x, y, turn in (
        (3.62, -0.55, 20),
        (3.93, -0.46, -25),
        (4.25, -0.56, 12),
        (3.78, -0.77, -8),
        (4.12, -0.8, 30),
        (4.45, -0.77, -30),
    ):
        seed(c, (x, y), turn)
    c.text((1.25, -1.0), "spearmint", pos="below")
    c.text((4.0, -1.0), "caraway", pos="below")
