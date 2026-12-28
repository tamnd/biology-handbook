"""F2, Chapter 2, fig:summary-table. The chapter in one picture: the position of an element fixes how it treats its
outer electrons. The left column gives, the right block takes or shares, the last column is full and aloof; the
trends run across and down, and the elements of life sit in the small top corner.
"""

from _f2_02 import draw_table, w
from _f2_kit import lines
from bhb.figlib import figure, tint

CELL = 0.22


@figure("f2-02-summary-table", size=(w(0.95), 2.6),
        alt="A simple outline of the periodic table as a grid, marked three ways. Diagonal arrows show the trends:"
            " across to the right, atoms smaller, higher ionisation energy, more electronegative; down, the reverse."
            " The far left column is labelled gives electrons, forms positive ions. The upper right block, next to the"
            " last column, is labelled takes or shares electrons. The last column is labelled full outer shell,"
            " unreactive. A few squares in the top corner are shaded and labelled the elements of life.")
def summary_table(c):
    wide, high = 18 * CELL, 7 * CELL
    fills = {}
    for row in range(1, 8):                      # the giving column and the full, aloof column
        fills[(row, 1)] = tint("accent", 0.6)
        fills[(row, 18)] = tint("ink", 0.75)
    for row in (2, 3):                           # the taking or sharing block
        for col in (15, 16, 17):
            fills[(row, col)] = tint("accent", 0.45)
    for cell in ((1, 1), (2, 14), (2, 15), (2, 16)):   # the elements of life
        fills[cell] = tint("accent", 0.1)
    draw_table(c, 0.0, 0.0, cell=CELL, fills=fills)

    # trend arrows
    c.arrow((0.0, 0.42), (wide, 0.42), color="ink", width=0.9)
    c.text((wide / 2, 0.44), "smaller, harder to ionise, more electronegative", pos="above")
    c.arrow((-0.14, 0.0), (-0.14, -high), color="ink", width=0.9)
    lines(c, (-0.18, -high / 2), r"larger,\\easier\\to ionise", pos="left", align="right")

    # labels for the regions
    c.text((14.5 * CELL, -0.02), "elements of life", pos="above", color="accent")
    c.segment((14.5 * CELL, -0.02), (14.5 * CELL, -CELL), color="accent", width=0.6)
    lines(c, (CELL / 2, -high - 0.02), r"gives electrons,\\forms positive ions", pos="below")
    c.text((11.9 * CELL, -1.6 * CELL), "takes or shares electrons", pos="left")
    c.arrow((12.65 * CELL, -2.45 * CELL), (13.95 * CELL, -2.45 * CELL), color="ink", width=0.7)
    lines(c, (17.5 * CELL, -high - 0.02), r"full shell,\\unreactive", pos="below")
