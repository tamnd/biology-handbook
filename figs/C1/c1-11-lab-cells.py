"""C1, Chapter 11, fig:lab-cells. Two fields under the microscope: the cold cup keeps the cells joined in sheets,
the baking soda cup frees them as singles. Drawings of our own; a real slide would be the learner's own."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_11 import MATRIX

CODE = "C1"

FIELD = "plastid"      # the onion cells, the green of the plant parts


@figure("c1-11-lab-cells", size=(4.25, 2.4), alt="Two round fields under the microscope. Left, from the cold cup: cells joined edge to edge in sheets and "
            "clumps, with few single cells. Right, from the baking soda cup: mostly single rounded cells floating "
            "apart, with a few pairs.")
def lab_cells(c):
    inches(c, 4.25, 2.4)
    for x in (1.05, 3.08):
        c.circle((x, 1.28), 0.95, fill=tint("ink", 0.97), color="muted", width=1.2)
    rs = shape.rng("onion-cells")

    def sheet(at, rows, turn):
        """A piece of tissue: rows of long cells that share their walls."""
        t = np.radians(turn)
        spin = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        for j, n in enumerate(rows):
            for i in range(n):
                x = (i - n / 2) * 0.3 + 0.15 * (j % 2)
                y = (j - len(rows) / 2) * 0.17
                p = np.array([(x, y), (x + 0.15, y - 0.03), (x + 0.3, y), (x + 0.3, y + 0.17), (x + 0.15, y + 0.14), (x, y + 0.17)]) @ spin.T + at
                c.polygon(p, fill=tint(MATRIX, 0.78), color=MATRIX, width=1.2)
                q = np.array([x + 0.08 + 0.13 * rs.rand(), y + 0.07]) @ spin.T + at
                c.circle(tuple(q), 0.022, fill="dna", color=None)
    sheet((0.95, 1.6), (3, 4, 3, 2), 12)
    sheet((1.08, 0.84), (2, 3, 2), -15)

    def single(x, y, a, r=0.12):
        c.polygon(shape.place(shape.blob(1.25 * r, 0.95 * r, power=2.4), (x, y), a), fill=tint("accent", 0.72), color="accent", width=1.2)
        c.circle((x + 0.04, y + 0.03), 0.022, fill="dna", color=None)
    for x, y, a in ((2.48, 1.55, 20), (2.72, 1.92, 70), (3.12, 1.98, 0), (3.5, 1.82, -40), (2.92, 1.58, 100), (3.8, 1.42, 80), (2.42, 1.12, 80), (2.8, 1.2, -20),
                    (3.72, 0.95, 0), (2.68, 0.76, 30), (3.05, 0.52, -10), (3.45, 0.66, 45)):
        single(x, y, a)
    for x, y in ((3.22, 1.42), (3.12, 0.92)):      # two pairs that still hold on
        single(x, y, 0)
        single(x + 0.235, y + 0.03, 10)
    c.text((1.05, 0.25), "cold: still in sheets", pos="below", gap=0)
    c.text((3.08, 0.25), "soda: mostly singles", pos="below", color="accent", gap=0)
