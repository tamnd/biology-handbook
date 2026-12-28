"""C1, Chapter 15, fig:hand-and-web. The same tissue, two fates. In a human hand the cells between the finger rays die
and the fingers come free. In a duck's foot the cells between the toes live and the web stays. Our own schematic, not
to scale."""


from _c1_kit import inches, lines
from bhb.figlib import figure

from _c1_15 import CYTO, DEATH, KEY, limb, w


@figure("c1-15-hand-and-web", size=(w(0.85), 3.3), alt="Two rows. The top row is a human hand: first a flat plate in which the tissue between the finger"
            " rays is marked as cells that die, then, after an arrow, a hand with free fingers. The bottom row is"
            " a duck's foot: first a flat plate in which the same tissue is marked as cells that live, then a foot"
            " with a web between the toes.")
def hand_and_web(c):
    inches(c, w(0.85), 3.3)
    for y, kind, col, words, name, end in ((2.24, "hand", DEATH, r"cells\\die", "human hand", r"free\\fingers"),
                                           (0.6, "duck", CYTO, r"cells\\live", "duck's foot", r"a web\\stays")):
        c.text((0.0, y + 0.86), name, pos="right", gap=0)
        limb(c, (1.05, y), 0.72, 0.97 if kind == "hand" else 0.95, kind, band=col, rays=True)
        c.arrow((1.98, y + 0.2), (2.42, y + 0.2), width=1.2)
        lines(c, (2.2, y + 0.24), words, pos="above", color=KEY)
        limb(c, (3.15, y), 0.72, 0.0 if kind == "hand" else 0.93, kind, band=None if kind == "hand" else col)
        lines(c, (3.86, y + 0.2), end, pos="right", align="left")
