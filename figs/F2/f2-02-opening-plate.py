"""F2, Chapter 2, fig:opening-plate. The periodic table coloured by the role each element plays in a living body:
four light elements as the bulk of the body, a few more as bulk minerals, a scatter of trace elements, and the rest
left grey. The colours are tints of the one accent, strongest for the bulk. Roles from Chemistry 2e (flowers2019).
"""

from _f2_02 import POS, draw_table, table_cells, w
from bhb.figlib import figure, tint

BULK = ["O", "C", "H", "N"]
MINERAL = ["Na", "Mg", "P", "S", "Cl", "K", "Ca"]
TRACE = ["Fe", "Zn", "Cu", "I", "Mn", "Co", "Se", "Mo"]


@figure("f2-02-opening-plate", size=(w(1), 3.0), aspect="equal",
        alt="A periodic table drawn as a grid of small square tiles, with a symbol in each tile that life uses. The"
            " tiles are coloured by role in life. Four tiles, carbon, hydrogen, oxygen and nitrogen, are in the"
            " strongest colour and marked as the bulk of a body. A second colour marks sodium, potassium, chlorine,"
            " calcium, magnesium, phosphorus and sulfur as elements the body needs in gram amounts. A third, paler"
            " colour marks iron, zinc, iodine and a few more as trace elements. Most of the table is left grey, as"
            " elements life does not use. A short key below names the three roles.")
def opening_plate(c):
    cell = 0.3
    fills, symbols = {}, {}
    for sym in BULK:
        fills[POS[sym]] = tint("accent", 0.15)
        symbols[POS[sym]] = sym
    for sym in MINERAL:
        fills[POS[sym]] = tint("accent", 0.5)
        symbols[POS[sym]] = sym
    for sym in TRACE:
        fills[POS[sym]] = tint("accent", 0.75)
        symbols[POS[sym]] = sym
    for spot in table_cells():
        fills.setdefault(spot, tint("ink", 0.88))
    draw_table(c, 0.0, 0.0, cell=cell, fills=fills, symbols=symbols)
    # the key, below the grid
    ky = -7 * cell - 0.35
    kx = 0.3
    for label, k in (("bulk of the body", 0.15), ("needed in grams", 0.5), ("trace, in milligrams", 0.75),
                     ("not used by life", None)):
        fill = tint("accent", k) if k is not None else tint("ink", 0.88)
        c.polygon([(kx, ky), (kx + cell, ky), (kx + cell, ky - cell), (kx, ky - cell)],
                  fill=fill, color="muted", width=0.5)
        c.text((kx + cell + 0.08, ky - cell / 2), label, pos="right", size="footnotesize", math=False)
        kx += cell + 1.55
        if kx > 3.3:
            kx = 0.3
            ky -= cell + 0.25
