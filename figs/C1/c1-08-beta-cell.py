"""C1, Chapter 8, fig:beta-cell. A slice of the pancreas: a round islet of Langerhans among the larger, darker cells
that make digestive juice. The beta cells inside the islet carry grains, drawn as small dots. An arrow points to one
beta cell, enlarged, which carries over to the next figures. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_08 import BLOOD, CYTO, MEMBRANE, golgi, grain, lead, nucleus, ribosomes, rough_er


CODE = "C1"


@figure("c1-08-beta-cell", size=(3.95, 2.75),
        alt="A rounded cell with a large nucleus. Near the nucleus a folded network is studded with dots. Beside it a "
            "stack of flat sacs. The rest of the cell is full of dark round grains, and a few touch the membrane next "
            "to a thin blood vessel.")
def beta_cell(c):
    inches(c, 3.95, 2.75)
    # The blood vessel at the right, and the cell.
    c.polygon([(3.1, 0.0), (3.36, 0.0), (3.36, 2.63), (3.1, 2.63)], fill=tint(BLOOD, 0.75), color=None)
    for x in (3.1, 3.36):
        c.segment((x, 0), (x, 2.63), color=BLOOD, width=1.0)
    at = np.array([2.02, 1.32])
    cell = shape.place(shape.blob(1.05, 1.2, rough=0.03, rs=shape.rng("beta"), power=2.4), at)
    c.polygon(cell, fill=CYTO, color=MEMBRANE, width=1.6)
    core = (1.72, 1.72)
    nucleus(c, core, 0.4)
    rough_er(c, core, 0.52, 0.15, 2, -140, 8)
    golgi(c, (1.72, 0.78), 0.55, 0.3, n=4, angle=180, bow=0.06)
    # The grains: many inside, a few at the membrane beside the vessel.
    taken = [np.array([core[0], core[1], 0.84]), np.array([1.72, 0.78, 0.42])]
    rs = np.random.RandomState(4)
    door = [(2.99, 1.72), (3.0, 1.28), (2.96, 0.86)]
    spots = [np.array(p) for p in door]
    for _ in range(6000):
        p = at + rs.uniform(-1.2, 1.2, 2)
        far = shape.inside(shape.offset(cell, -0.13), [p])[0]
        free = all(np.hypot(p[0] - x, p[1] - y) > r for x, y, r in taken)
        if far and free and all(np.hypot(*(p - q)) > 0.185 for q in spots):
            spots.append(p)
    for p in spots:
        grain(c, p, 0.075)
    low = min(spots, key=lambda p: np.hypot(p[0] - 1.6, p[1] - 0.2))
    for p, q, words in (((0.98, 2.2), (1.45, 1.95), "nucleus"),
                        ((0.98, 1.5), (1.22, 1.29), r"endoplasmic\\reticulum\\with ribosomes"),
                        ((0.98, 0.72), (1.5, 0.78), r"Golgi\\apparatus"),
                        ((0.98, 0.18), low, r"insulin grain")):
        lead(c, p, q)
        lines(c, p, words, pos="left", align="right", gap=1.5)
    lines(c, (3.4, 1.32), r"blood\\vessel", pos="right", align="left", gap=1.5)
