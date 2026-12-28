"""F3, Chapter 15, fig:f3-15-membrane-bilayer. One membrane lipid, the sheet of two layers, and a closed sheet."""

import math

import numpy as np
from _f3_15 import lipid
from _f3_kit import CODE, inch, lines  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-15-membrane-bilayer",
    size=(5.02, 2.5),
    alt="On the left, one phospholipid drawn as a round head labelled a charged head, mixes with water,"
    " joined to two wavy tails labelled two greasy tails, water pushes them away. In the middle, many of"
    " these molecules arranged in a double row: the heads point up and down to the shaded water above and"
    " below, and the tails meet in the middle away from water; this is labelled the bilayer, two molecules"
    " thick. On the right, a small closed ring of the same double row, labelled a closed bilayer, a cell"
    " membrane. A caption reads the shape of the lipid, not a special bond, builds the sheet.")
def membrane_bilayer(c):
    inch(c)
    lipid(c, (0.22, 0.62), s=2.3, n=8, width=1.2)
    lines(c, (0.47, 0.62), "a charged head:|mixes with water", pos="right", align="left", gap=0)
    lines(c, (0.47, 0.0), "two greasy tails:|water pushes|them away", pos="right", align="left", gap=0)
    x0, x1 = 1.92, 3.42
    for y0, y1 in ((0.52, 0.95), (-0.95, -0.52)):
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=tint("water", 0.8), closed=True, layer=BACK)
    for i in range(9):
        x = x0 + 0.09 + 0.165 * i
        lipid(c, (x, 0.45), 90, s=1.0, n=7)
        lipid(c, (x, -0.45), 270, s=1.0, n=7)
    for y in (0.76, -0.76):
        c.text(((x0 + x1) / 2, y), "water", pos="center", color="water")
    lines(c, ((x0 + x1) / 2, -1.02), "the bilayer:|two molecules thick", pos="below", gap=0)
    o = np.array([4.35, 0.0])
    for r, n, s in ((0.62, 26, 1), (0.235, 10, -1)):
        for k in range(n):
            a = 360 * k / n
            lipid(
                c,
                o + r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]),
                a if s > 0 else a + 180,
                s=0.72,
                n=5,
            )
    lines(c, (4.35, -1.02), "a closed bilayer:|a cell membrane", pos="below", gap=0)
    c.text((2.5, -1.48), "the shape of the lipid, not a special bond, builds the sheet", pos="center", color="muted")
