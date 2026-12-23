"""F2, Chapter 2, fig:summary-table. The chapter in one picture: the position of an element fixes how it treats its
outer electrons. The left column gives, the right block takes or shares, the last column is full and aloof; the
trends run across and down, and the elements of life sit in the small top corner.
"""

from _f2_02 import CODE, draw_table, w  # noqa: F401
from bhb.figlib import figure, tint

CELL = 0.26


@figure("f2-02-summary-table", size=(w(0.95), 3.1), aspect="auto",
        alt="A simple outline of the periodic table as a grid, marked three ways. Diagonal arrows show the trends:"
            " across to the right, atoms smaller, higher ionisation energy, more electronegative; down, the reverse."
            " The far left column is labelled gives electrons, forms positive ions. The upper right block, next to the"
            " last column, is labelled takes or shares electrons. The last column is labelled full outer shell,"
            " unreactive. A few squares in the top corner are shaded and labelled the elements of life.")
def summary_table(c):
    W = 17 * CELL
    Hh = 6 * CELL
    fills = {}
    for row in range(1, 8):                      # the giving column
        fills[(row, 1)] = tint("accent", 0.6)
    for row in range(1, 8):                      # the full, aloof column
        fills[(row, 18)] = tint("accent", 0.85)
    for row in (2, 3):                           # the taking or sharing block
        for col in (15, 16, 17):
            fills[(row, col)] = tint("accent", 0.45)
    for cell in ((1, 1), (2, 14), (2, 15), (2, 16)):   # the elements of life
        fills[cell] = tint("accent", 0.2)
    draw_table(c, 0.0, 0.0, cell=CELL, fills=fills)

    # trend arrows
    c.arrow((0.0, 0.5), (W + CELL, 0.5), color="ink", width=0.9)
    c.text((W / 2, 0.58), "smaller, harder to ionise, more electronegative", pos="above",
           size="footnotesize", math=False)
    c.arrow((-0.45, 0.0), (-0.45, -Hh - CELL), color="ink", width=0.9)
    c.text((-0.55, -Hh / 2), "larger, easier", pos="left", size="footnotesize", math=False)
    c.text((-0.55, -Hh / 2 - 0.3), "to ionise", pos="left", size="footnotesize", math=False)

    # labels for the regions
    c.text((CELL / 2, -Hh - CELL - 0.15), "gives electrons", pos="below", size="footnotesize", math=False)
    c.text((17 * CELL + CELL / 2, -Hh - CELL - 0.15), "full shell", pos="below", size="footnotesize", math=False)
    c.text((16 * CELL, -3.4 * CELL - 0.1), "takes or shares", pos="below", size="footnotesize", math=False)
    c.text((8 * CELL, 0.95), "the elements of life sit in the top corner", pos="above",
           size="footnotesize", color="mutedtext", math=False)
