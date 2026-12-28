"""C1, Chapter 11, fig:chapter-map. The map of Holding on: a tall epithelial cell with the four joins down its side,
each leading to its section. A drawing of our own, not to scale."""


from _c1_kit import inches
from bhb.figlib import figure
from _c1_11 import REACH, box, cell, foot, lead, loop, mat, pore, zip_seal

CODE = "C1"

# The four joins, top of the cell to base, with the section each leads to.
JOINS = [("seal", 30.0, "2", "the seal"), ("hold", 24.0, "3", "rivets and cables"),
         ("share", 17.0, "4", "doors between cells"), ("anchor", 9.0, "5", "anchored to the ground")]


@figure("c1-11-chapter-map", size=(4.8, 2.75), aspect="equal",
        alt="A tall epithelial cell on the left with four joins marked down its side. Arrows lead from each join"
            " to a box. From the top: the seal leads to Section 2, the rivets and cables to Section 3, the pore"
            " between cells to Section 4, and the anchor at the base to Section 5. A separate box at the bottom,"
            " the plant wall, is Section 6, and a dashed arrow leads on to the lab.")
def chapter_map(c):
    inches(c, 4.8, 2.75)
    mat(c, 0.0, 0.95, 0.42, 0.52)
    cell(c, 0.1, 0.6, 0.8, 2.55, nucleus=0.13)
    x = 0.8
    zip_seal(c, x, x + 0.1, 2.24, 2.48)
    for y in (1.92, 1.8):
        c.segment((x - 0.08, y), (x + 0.09, y), color=REACH, width=1.7)
    loop(c, (x - 0.07, 1.86), -1, 0.3, 0.2)
    pore(c, x, x, 1.4, high=0.2, past=0.1, molecule=0)
    foot(c, 0.45, 0.63, 0.45)
    for y, words, n, q in ((2.36, "the seal", 2, x + 0.12), (1.86, "rivets and cables", 3, x + 0.12), (1.36, "doors between cells", 4, x + 0.13),
                           (0.86, "anchored to the ground", 5, None)):
        c.rounded_rect(1.75, y - 0.17, 3.55, y + 0.17, 0.07, color="ink", width=0.9)
        c.text((2.65, y), words, pos="center")
        c.text((1.7, y + 0.05), str(n), pos="above left", color="accent", gap=0.5)
        if q:
            c.arrow((q, y if n != 4 else 1.4), (1.73, y), color="muted")
    c.arrow((0.62, 0.55), (1.73, 0.82), color="muted")
    c.rounded_rect(1.75, 0.03, 2.9, 0.37, 0.07, color="ink", width=0.9)
    c.text((2.325, 0.2), "the plant wall", pos="center")
    c.text((1.7, 0.25), "6", pos="above left", color="accent", gap=0.5)
    c.rounded_rect(3.5, 0.03, 4.62, 0.37, 0.07, color="ink", width=0.9)
    c.text((4.06, 0.2), "the lab", pos="center")
    c.text((3.45, 0.25), "7", pos="above left", color="accent", gap=0.5)
    c.arrow((2.92, 0.2), (3.48, 0.2), color="muted", dash="dashed")
