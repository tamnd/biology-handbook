"""M2, Chapter 13, fig:m2-13-two-cycles. The urea cycle and the way that brings aspartate back."""

from _m2_13 import MATRIX, bar, bend, inch, lines, nitro, ornithine, turn
from _m2_map import coin, square
from bhb.figlib import BACK, figure

EDGE = 1.92


@figure(
    "m2-13-two-cycles",
    size=(5.35, 3.6),
    alt=(
        "A ring that crosses the border between a shaded matrix and a white cytosol, with ornithine, citrulline,"
        " argininosuccinate and arginine. Ammonium enters in the matrix, urea leaves in the cytosol. Beside it fumarate"
        " becomes malate, oxaloacetate and aspartate, which goes back into the ring. A dashed arrow leads from malate to"
        " the citric acid cycle."
    ))
def cycles(c):
    inch(c)
    c.path([(0, EDGE), (5.25, EDGE), (5.25, 3.45), (0, 3.45)], closed=True, fill=MATRIX, color=None, layer=BACK)
    c.segment((0, EDGE), (5.25, EDGE), color="membrane", width=2.6, layer=1)
    c.text((0.06, 3.33), r"\textbf{matrix}", pos="right", gap=0)
    c.text((0.06, 0.05), r"\textbf{cytosol}", pos="right", gap=0)
    # the ring
    ornithine(c, 0.30, 2.28, step=0.09)
    c.text((0.48, 2.46), "ornithine")
    ornithine(c, 1.83, 2.28, 1, step=0.09)
    c.text((2.0, 2.10), "citrulline")
    ornithine(c, 0.12, 1.0, 2, step=0.09)
    c.text((0.4, 0.80), "arginine")
    _, _, s = ornithine(c, 1.62, 1.0, 2, step=0.09)
    bar(c, s[0] + 0.147, 1.0, 4, step=0.09)
    c.text((2.14, 0.80), "argininosuccinate")
    bend(c, (0.84, 2.32), (1.70, 2.32), 0.1, width=1.5)
    c.arrow((2.0, 1.98), (2.0, 1.3), width=1.5)
    bend(c, (1.51, 1.0), (0.94, 1.0), 0.0, width=1.5)
    c.arrow((0.46, 1.26), (0.46, 2.14), width=1.5)
    # what enters in the matrix
    nitro(c, (0.98, 3.05))
    c.text((1.11, 3.05), "ammonium", pos="right", gap=0)
    c.text((1.11, 2.83), "bicarbonate", pos="right", gap=0)
    bend(c, (1.02, 2.92), (1.32, 2.48), -0.07, width=1.1)
    coin(c, (1.5, 2.58), word=None)
    coin(c, (1.68, 2.58), word="right")
    # urea leaves
    bend(c, (0.5, 1.42), (0.96, 1.62), 0.06, width=1.1)
    nitro(c, (1.14, 1.62))
    nitro(c, (1.32, 1.62), True)
    c.text((1.23, 1.42), "urea")
    # fumarate and the way back
    bend(c, (1.26, 0.97), (1.72, 0.42), 0.14, width=1.1)
    bar(c, 1.86, 0.34, 4)
    c.text((2.02, 0.14), "fumarate")
    c.arrow((2.34, 0.34), (3.3, 0.34), width=1.1)
    bar(c, 3.46, 0.34, 4)
    c.text((3.62, 0.14), "malate")
    c.arrow((3.62, 0.46), (3.62, 0.94), width=1.1)
    square(c, (3.86, 0.56), full=False, word="right")
    square(c, (3.86, 0.86), full=True, word="right")
    bend(c, (3.77, 0.56), (3.77, 0.86), 0.06, width=0.9)
    bar(c, 3.46, 1.06, 4)
    c.text((3.88, 1.06), "oxaloacetate", pos="right", gap=0)
    c.arrow((3.62, 1.18), (3.62, 1.5), width=1.1)
    nitro(c, (4.02, 1.36), True)
    c.text((4.16, 1.36), "from glutamate", pos="right", gap=0)
    c.arrow((3.90, 1.36), (3.68, 1.36), width=0.9)
    bar(c, 3.36, 1.64, 4)
    nitro(c, (3.36 - 0.147, 1.64), True)
    c.text((3.76, 1.70), "aspartate", pos="right", gap=0)
    c.arrow((3.06, 1.64), (2.08, 1.64), width=1.1)
    coin(c, (2.3, 1.40), word="right")
    # malate can enter the matrix
    c.path([(3.88, 0.30), (5.14, 0.30), (5.14, 2.76), (4.84, 2.76)], color="muted", dash="densely dashed", arrow="->", width=1.1)
    turn(c, 4.36, 2.76, 0.42, 140, -200, color="muted", width=1.3)
    lines(c, (4.36, 2.76), "citric|acid|cycle")
