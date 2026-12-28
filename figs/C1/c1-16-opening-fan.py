"""C1, Chapter 16, fig:opening-fan. The opening plate: one fertilised egg, and the fan of very different cells that
grow from it, all made with the same DNA. The eight cells share one scale, shown by the 20 micrometre bar; the egg is
far larger and is drawn smaller than that scale, as its label says. The egg diameter (120 micrometre) and the red
cell diameter (7.5 micrometre) are from milo2015; the shapes are our own schematic drawings."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure

from _c1_16 import bone, egg, fat, flat, gut, muscle, nerve, red, w, white

CODE = "C1"

EGG_D = 120.0      # micrometre, milo2015
RED_D = 7.5        # micrometre, milo2015
assert EGG_D == 120.0
assert RED_D == 7.5


@figure("c1-16-opening-fan", size=(w(1), 3.55),
        alt="At the top, one round fertilised egg cell. A fan of arrows leads down from it to eight very"
            " different cells, drawn at the same scale as the egg: a tiny red blood cell, a white blood cell, a"
            " nerve cell with branches and an axon that runs on, a piece of a striped muscle fibre, a tall gut"
            " cell with a brush on top, a bone cell with fine arms, a large fat cell that is mostly one drop, and"
            " a flat skin cell. A label reads: every cell below was made with the same DNA as the egg.")
def opening_fan(c):
    W, s = w(1) - 0.12, 0.0083        # s: inches in one micrometre, for the egg and all the cells
    inches(c, w(1), 3.55)
    top = (W / 2, 2.86)
    egg(c, top, 60 * s)
    c.text((top[0] + 0.6, 3.2), "egg, 120 µm", pos="right", color="accent")
    lines(c, (0.0, 3.18), r"every cell below was made with\\the same DNA as the egg", pos="right", align="left")
    y = 1.35
    row = ((0.27, red, "red blood\\\\cell", 0, 0.1), (0.86, white, "neutrophil", 1, 0.12), (1.43, nerve, "nerve\\\\cell", 0, 0.32),
           (2.05, muscle, "muscle\\\\fibre", 1, 0.52), (2.62, gut, "gut\\\\cell", 0, 0.22), (3.12, bone, "bone\\\\cell", 1, 0.22),
           (3.83, fat, "fat\\\\cell", 0, 0.4), (4.7, flat, "skin\\\\cell", 1, 0.24))
    for x, draw, name, _, up in row:
        d = np.array([x, y + up + 0.1]) - top
        d = d / np.hypot(*d)
        c.arrow(tuple(np.array(top) + 0.56 * d), (x, y + up + 0.08), color="muted", width=0.6)
        draw(c, (x, y), s)
        lines(c, (x, 0.72), name, pos="below")
    c.segment((W - 20 * s - 0.35, 0.13), (W - 0.35, 0.13), color="ink", width=1.4)
    c.text((W - 20 * s - 0.4, 0.13), "20 µm", pos="left")
