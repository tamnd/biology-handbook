"""C1, Chapter 16, fig:fate-tree. One egg branches to the specialised cells, through the three germ layers. Schematic,
not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure

from _c1_16 import COMMIT, PLAIN, cell, egg, flat, gut, muscle, nerve, red, w

CODE = "C1"


def branch(c, p, q, width):
    c.segment(p, q, color="muted", width=width)


@figure("c1-16-fate-tree", size=(w(0.95), 3.0), alt="A tree from one egg on the left. The first splits make a ball of identical plain cells. Three branches "
            "lead to the germ layers ectoderm, mesoderm and endoderm. Each branches to drawn cells on the right: a "
            "nerve cell and a skin cell from ectoderm, a muscle cell and a red blood cell from mesoderm, and a gut "
            "cell from endoderm. Branches thin and cells grow more different from left to right.")
def fate_tree(c):
    inches(c, w(0.95), 3.0)
    y0 = 1.45
    ball = (1.35, y0)

    def branch(p, q, width):
        t = np.linspace(0, 1, 16)
        e = t * t * (3 - 2 * t)
        c.path([(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * v) for u, v in zip(t, e, strict=True)], color="muted",
               width=width)
    c.arrow((0.72, y0), (1.02, y0), width=1.3)
    egg(c, (0.36, y0), 0.31)
    c.text((0.36, y0 - 0.33), "one egg", pos="below")
    for a, b in ((0, 0), (1, 0), (-1, 0), (0.5, 0.87), (-0.5, 0.87), (0.5, -0.87), (-0.5, -0.87)):
        cell(c, (ball[0] + 0.17 * a, ball[1] + 0.17 * b), 0.09, PLAIN, f"ball{a}{b}", k=0.93)
    layers = ((2.4, "ectoderm", "above"), (1.3, "mesoderm", "above"), (0.42, "endoderm", "below"))
    tips = ((2.65, 0, lambda p: nerve(c, p, 0.0085, axon=26, turn=-25), "nerve cell"),
            (2.05, 0, lambda p: flat(c, p, 0.0105), "skin cell"),
            (1.52, 1, lambda p: muscle(c, p, 0.0048, long=88, nuclei=4), "muscle cell"),
            (1.02, 1, lambda p: red(c, p, 0.03), "red blood cell"),
            (0.42, 2, lambda p: gut(c, p, 0.0135), "gut cell"))
    x1, x2 = 2.42, 3.6
    for y, _, _ in layers:
        branch((ball[0] + 0.3, y0), (x1 - 0.16, y), 2.2)
    for y, k, draw, name in tips:
        branch((x1 + 0.16, layers[k][0]), (x2 - 0.24, y), 1.0)
        draw((x2, y))
        c.text((x2 + 0.32, y), name, pos="right")
    for y, name, pos in layers:
        cell(c, (x1, y), 0.15, COMMIT, name)
        c.text((x1, y + (0.17 if pos == "above" else -0.17)), name, pos=pos, color=COMMIT)
    lines(c, (0.0, 0.2), r"the real tree has\\hundreds of tips", pos="right", align="left", color="mutedtext")
