"""C1, Chapter 11, fig:chapter-map. The map of Holding on: a tall epithelial cell with the four joins down its side,
each leading to its section. A drawing of our own, not to scale."""

from _c1_11 import KERATIN, MATRIX, MEMBRANE, PORE, REACH

from bhb.figlib import figure, tint

CODE = "C1"

# The four joins, top of the cell to base, with the section each leads to.
JOINS = [("seal", 30.0, "2", "the seal"), ("hold", 24.0, "3", "rivets and cables"),
         ("share", 17.0, "4", "doors between cells"), ("anchor", 9.0, "5", "anchored to the ground")]


@figure("c1-11-chapter-map", size=(4.7, 3.3), aspect="equal",
        alt="A tall epithelial cell on the left with four joins marked down its side. From the top, an arrow leads "
            "from the seal to a box for Section 2, from the rivets and cables to Section 3, from the pore between "
            "cells to Section 4, and from the anchor at the base to Section 5. A separate box below, the plant wall, "
            "is Section 6, and the lab hangs beneath it.")
def chapter_map(c):
    # the tall cell
    cx0, cx1, cy0, cy1 = 1.5, 8.5, 4.0, 34.0
    c.rounded_rect(cx0, cy0, cx1, cy1, 1.0, fill=tint(MEMBRANE, 0.85), color=MEMBRANE, width=1.1)
    c.segment((cx0 - 0.4, cy0 - 0.4), (cx1 + 0.4, cy0 - 0.4), color=MATRIX, width=2.0)   # the mat under the cell
    bx = 17.0
    for word, y, sec, title in JOINS:
        colour = {"seal": REACH, "hold": REACH, "share": PORE, "anchor": MATRIX}[word]
        c.circle((cx1, y), 0.9, fill=tint(colour, 0.4), color=colour, width=1.0)         # the join on the cell side
        c.arrow((cx1 + 1.1, y), (bx - 0.3, y), color="muted", width=0.9)
        c.rounded_rect(bx, y - 1.9, bx + 23.0, y + 1.9, 0.6, fill="white", color="ink", width=0.8)
        c.label((bx + 1.3, y), rf"\mathbf{{{sec}}}", pos="center", color="accent")
        c.text((bx + 2.8, y), rf"\text{{{word}: {title}}}", pos="right", color="ink")
    # a hint of a keratin cable inside the cell
    c.curve([(cx0 + 1.2, 9.0), (cx1 - 1.5, 16.0), (cx0 + 1.4, 23.0)], color=KERATIN, width=1.6, smooth=True)
    # the plant wall box, Section 6, and the lab beneath
    c.rounded_rect(bx, 1.0, bx + 23.0, 4.0, 0.6, fill=tint(MATRIX, 0.7), color="ink", width=0.8)
    c.label((bx + 1.3, 2.5), r"\mathbf{6}", pos="center", color="accent")
    c.text((bx + 2.8, 2.5), r"\text{the plant wall}", pos="right", color="ink")
    c.rounded_rect(bx + 5.0, -3.4, bx + 18.0, -0.6, 0.6, fill="white", color="muted", width=0.8)
    c.text((bx + 11.5, -2.0), r"\text{the lab}", pos="center", color="mutedtext")
    c.arrow((bx + 11.5, 0.9), (bx + 11.5, -0.4), color="muted", width=0.9)
