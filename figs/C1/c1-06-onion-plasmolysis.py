"""C1, Chapter 6, fig:onion-plasmolysis. Red onion skin cells before and after salt water. Left, in plain water, the red living part fills each cell to the wall. Right, in salt water, it has pulled away from the wall into a shrunken ball: the cell is plasmolysed, the wall unbroken. We could not confirm an open licence for a suitable micrograph on the download day, so this pair is our own drawing in the chapter colours, with the red vacuole pigment drawn as a dissolved solute. Not a photograph, and not to scale."""

import numpy as np

from bhb.figlib import figure, tint
from _c1_06 import MEMBRANE, water


CODE = "C1"

WALL = "wall"      # the cell wall, olive, as in Chapter 5
RED = "signal"      # the red pigment in the vacuole of a red onion


def skin(c, plasmolysed):
    """A patch of onion skin: long boxes in rows, each with its wall and its red contents."""
    c.view(0, 2.02, 0, 2.06)
    rng = np.random.default_rng(4)
    for row in range(3):
        for k in range(2):
            x0 = 0.03 + 0.98 * k
            cell(c, x0, 0.03 + 0.6 * row, 0.98, 0.6, plasmolysed, rng)


def cell(c, x, y, w, h, plasmolysed, rng):
    c.rounded_rect(x, y, x + w, y + h, 0.05, fill=None, color=WALL, width=2.4)
    if plasmolysed:
        a, b, cx, cy = 0.3, 0.17, x + w / 2 + rng.uniform(-0.07, 0.07), y + h / 2 + rng.uniform(-0.04, 0.04)
        t = np.linspace(0, 2 * np.pi, 14, endpoint=False)
        k = 1 + rng.uniform(-0.06, 0.06, 14)
        c.spline([(cx + a * p * np.cos(q), cy + b * p * np.sin(q)) for p, q in zip(k, t)], closed=True, fill=tint(RED, 0.5),
                 color=MEMBRANE, width=1.2)
    else:
        c.rounded_rect(x + 0.03, y + 0.03, x + w - 0.03, y + h - 0.03, 0.04, fill=tint(RED, 0.5), color=MEMBRANE, width=1.2)


@figure("c1-06-onion-plasmolysis", size=(4.24, 2.35), panels=2,
        alt="Two drawings of red onion skin cells side by side. Left, in plain water: each box-shaped cell is"
            " filled to its wall with even red colour. Right, in salt water: in each cell the red part has shrunk"
            " into a rounded blob near the middle, with a clear colourless gap between it and the wall.")
def onion_plasmolysis(plain, salt):
    skin(plain, plasmolysed=False)
    plain.caption = "plain water: fills to the wall"
    skin(salt, plasmolysed=True)
    salt.point((1.86, 1.35), color="accent", r=1.3)
    salt.segment((1.86, 1.35), (1.7, 1.9), color="accent", width=0.8)
    salt.text((1.7, 1.9), "gap", pos="above", gap=1, color="accent")
    salt.caption = "salt water: pulled from the wall"
