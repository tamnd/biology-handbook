"""F3, Chapter 13, fig:f3-13-bases. The two purines and the three pyrimidines."""

from _f3_13 import base
from _f3_kit import CODE, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-bases", size=(5.29, 3.6),
        alt="Five flat bases in two groups, drawn with every double bond. Above, headed purines, two fused-ring"
            " systems: adenine, with an N H 2 group, and guanine, with an N H 2 group and a double-bonded oxygen."
            " Below, headed pyrimidines, three single six-membered rings with two nitrogens each: cytosine with an"
            " N H 2 and one oxygen, thymine with two oxygens and a methyl group, and uracil like thymine but with"
            " no methyl. A note reads DNA uses A, G, C and T; RNA uses U in place of T.")
def bases(c):
    inch(c)
    b = 0.25
    c.text((0.05, 1.35), "purines", pos="right", gap=0, color="accent")
    base(c, (1.75, 0.85), "A", b)
    base(c, (4.0, 0.85), "G", b)
    c.text((1.55, 0.2), "adenine (A)", pos="center")
    c.text((3.55, 0.2), "guanine (G)", pos="center")
    c.segment((0.05, 0.02), (5.25, 0.02), color="muted", width=0.7)
    c.text((0.05, -0.15), "pyrimidines", pos="right", gap=0, color="accent")
    for x, k, name in ((1.25, "C", "cytosine (C)"), (2.85, "T", "thymine (T)"), (4.4, "U", "uracil (U)")):
        base(c, (x, -0.8), k, b)
        c.text((x, -1.44), name, pos="center")
    c.text((2.63, -1.7), "DNA uses A, G, C and T; RNA uses U in place of T", pos="center")
