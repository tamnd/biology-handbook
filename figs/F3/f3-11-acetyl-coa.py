"""F3, Chapter 11, fig:f3-11-acetyl-coa. The acetyl group on the sulphur of coenzyme A."""

import math

import numpy as np
from _f3_11 import acyl
from _f3_kit import CODE, inch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-11-acetyl-coa", size=(4.86, 1.9),
        alt="A molecule drawn left to right. On the left, an acetyl group CH3-C with a double-bonded oxygen. It"
            " is joined through a sulphur atom to a long chain drawn as a simplified ribbon ending in a labelled"
            " blob marked coenzyme A, CoA. The sulphur-to-carbonyl bond is drawn in the accent colour and labelled"
            " the thioester bond, the reactive handle. A note reads the acetyl group rides on coenzyme A as a"
            " thioester, ready to be handed off.")
def acetyl_coa(c):
    inch(c)
    b = 0.42
    m = acyl(c, (0.75, 0), "S", b, chain="H3C", hi="X C-X")
    q = m["X"]
    xs = np.linspace(q[0] + 0.12, 3.05, 60)
    c.curve([(x, q[1] + 0.07 * math.sin((x - xs[0]) * 14)) for x in xs], color="ink", width=1.6)
    c.rounded_rect(3.05, q[1] - 0.3, 4.4, q[1] + 0.3, 0.14, fill=tint("dna", 0.8), color="ink", width=1.0)
    c.text((3.72, q[1]), "coenzyme A", pos="center")
    c.segment((1.0, -0.2), (1.25, -0.56), color="accent", width=0.8)
    c.text((1.3, -0.62), "the thioester bond, the reactive handle", pos="right", gap=0, color="accent")
    c.text((0.65, 0.68), "the acetyl group", pos="center", color="dna")
    c.text((2.2, -0.95), "the acetyl group rides on coenzyme A, ready to be handed off", pos="center", color="muted")
