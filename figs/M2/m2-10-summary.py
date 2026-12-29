"""M2, Chapter 10, fig:m2-10-summary. The path on one page: one carbon out, two NADPH filled, five carbons to use or swap."""

from _m2_10 import FAT, both, carbon, chain, inch, lines, pile, square
from bhb.figlib import figure, tint


@figure("m2-10-summary", size=(5.29, 3.0),
        alt="Glucose 6-phosphate at the left. An arrow with two full squares, NADPH, and a disc with the number one that leaves as"
            " carbon dioxide leads to a pentose with five carbons. From the pentose one arrow goes to ribose for RNA and DNA, and"
            " a double arrow, the swaps, goes back to sugars of six and three carbons. The squares lead to two uses: fat and the"
            " shield against peroxide.")
def draw(c):
    inch(c)
    chain(c, 0.45, 1.66, range(1, 7), step=0.225)
    lines(c, (0.45, -0.02), "glucose|6-phosphate")
    chain(c, 2.40, 1.435, range(2, 7), step=0.225)
    c.text((2.40, 0.08), "pentose", pos="center")
    c.arrow((0.72, 0.95), (2.14, 0.95), color="ink", width=1.8)
    # carbon 1 leaves
    carbon(c, (1.24, 0.50), 1, dark=True)
    c.spline([(1.02, 0.92), (1.20, 0.84), (1.24, 0.64)], color="muted", width=1.2, arrow="->")
    c.label((1.34, 0.50), r"\mathrm{CO_2}", pos="right", gap=1)
    # two NADPH and their uses
    square(c, (1.36, 1.44), cut=True, r=0.08, word=None)
    square(c, (1.60, 1.44), cut=True, r=0.08, word="right")
    c.spline([(1.30, 1.00), (1.44, 1.10), (1.48, 1.30)], color="muted", width=1.2, arrow="->")
    c.arrow((1.42, 1.58), (1.16, 2.00), color="ink", width=1.2)
    c.arrow((1.60, 1.58), (2.02, 2.00), color="ink", width=1.2)
    for x, y, r in ((0.98, 2.22, 0.13), (1.16, 2.32, 0.09), (1.14, 2.14, 0.07)):
        c.circle((x, y), r, fill=tint(FAT, 0.6), color=FAT, width=0.9)
    c.text((0.80, 2.24), "fat", pos="left", gap=2)
    c.spline([(1.98, 2.36), (2.12, 2.42), (2.26, 2.36), (2.25, 2.17), (2.12, 2.04), (1.99, 2.17)], closed=True, color="ink", width=1.0,
             fill=tint("ink", 0.8))
    lines(c, (2.32, 2.24), "shield against|peroxide", pos="right", gap=2, align="left")
    # what becomes of the five carbons
    c.arrow((2.62, 1.20), (3.42, 1.52), color="ink", width=1.4)
    lines(c, (3.46, 1.62), "ribose, for|RNA and DNA", pos="right", gap=2, align="left")
    both(c, (2.62, 0.62), (3.52, 0.62), width=1.4)
    c.text((3.07, 0.72), "swaps", pos="above", gap=1)
    pile(c, 3.82, -0.12, 6, r=0.085, step=0.18)
    pile(c, 4.12, -0.12, 3, r=0.085, step=0.18)
    lines(c, (4.30, 0.30), "back to|glycolysis", pos="right", gap=2, align="left")
