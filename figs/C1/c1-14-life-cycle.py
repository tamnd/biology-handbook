"""C1, Chapter 14, fig:life-cycle. The human life cycle as a ring. Our own schematic drawing, not to scale.

Meiosis halves the number and fertilisation doubles it, so the count returns to 46 each generation. The halving step
is drawn in the accent, because it is the one step this chapter is about.
"""

import math

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_14 import CODE, FATHER, MOTHER, cell, crowd, w  # noqa: F401

ALT = ("A ring. A diploid body cell with 46 chromosomes undergoes meiosis to give haploid gametes with 23. An egg and"
       " a sperm, each 23, join at fertilisation to give a diploid zygote with 46. The zygote grows by mitosis into a"
       " body, which makes new gametes. Meiosis halves the number and fertilisation doubles it.")


@figure("c1-14-life-cycle", size=(w(0.8), 3.4), alt=ALT)
def life_cycle(c):
    W, H = w(0.8), 3.4
    inches(c, W, H)
    m, r = np.array([2.02, 1.68]), 1.12

    def arc(a, b, color):
        c.path([tuple(m + r * np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])) for t in np.linspace(a, b, 24)],
               arrow="->", color=color, width=1.3)
    body, zygote = (m[0], m[1] + r), (m[0] - 0.98, m[1] - 0.62)
    egg, sperm = (m[0] + 1.08, m[1] - 0.18), (m[0] + 0.72, m[1] - 0.92)
    for at, n in ((body, "body"), (zygote, "zygote")):
        cell(c, at, 0.43)
        crowd(c, at, 0.35, (MOTHER, FATHER), n)
    for at, col in ((egg, MOTHER), (sperm, FATHER)):
        cell(c, at, 0.32)
        crowd(c, at, 0.24, (col,), col)
    arc(66, 10, "accent")
    arc(273, 236, "ink")
    arc(188, 114, "ink")
    lines(c, (body[0] + 0.48, body[1] + 0.1), r"body cell\\diploid, 46", pos="right", align="left")
    lines(c, (3.06, 2.36), r"meiosis\\halves", pos="right", align="left", color="accent")
    c.text((egg[0] + 0.34, egg[1]), "egg, 23", pos="right")
    c.text((sperm[0] + 0.34, sperm[1] - 0.05), "sperm, 23", pos="right")
    lines(c, (m[0] - 0.12, m[1] - 0.72), r"fertilisation\\doubles", pos="above")
    lines(c, (zygote[0], zygote[1] - 0.45), r"zygote\\diploid, 46", pos="below")
    lines(c, (1.0, 2.42), r"growth\\by mitosis", pos="left", align="right")
