"""C1, Chapter 12, fig:amplification-cascade. A funnel of four rows that grows wider downward, so one signal becomes a
hundred million. Row 1, one lit receptor. Row 2, several G proteins it switches on. Row 3, one adenylyl cyclase making
many rings of cyclic AMP. Row 4, many kinase molecules, each tagging many target enzymes, which each change many sugar
molecules. The running count grows from 1 to about ten to the eighth. A drawing of our own, not to scale.

Numbers: the example factors of ex:amplify, 10 x 1000 x 100 x 100 = 10^8; the overall about 10^8 is the rule of thumb
of alberts2023."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import tint
from _c1_12 import GPROTEIN, MESSENGER, RECEPTOR, RESPONSE, bilayer, dot, pocket, ring, seven, tag, target


CODE = "C1"

ROWS = (7.5, 5.0, 2.5, 0.0)     # the y of each row, top to bottom


@figure("c1-12-amplification-cascade", size=(5.3, 3.4),
        alt="A funnel drawn as five rows that grow wider downward. Top row, one lit receptor. Second row, about"
            " ten G proteins switched on by that one receptor. Third row, many small rings of cyclic AMP. Fourth"
            " row, target enzymes, each with a phosphate tag. Fifth row, a flood of sugar molecules. Numbers"
            " beside the rows grow from one to a hundred million, with the factor of each step between them.")
def amplification_cascade(c):
    inches(c, 5.3, 3.4)
    m = 1.95
    ys = (2.85, 2.2, 1.55, 0.95, 0.3)
    c.polygon([(m - 0.36, 3.2), (m + 0.36, 3.2), (m + 1.9, 0.08), (m - 1.9, 0.08)], fill=tint("ink", 0.95), color=None)
    # One lit receptor.
    y = ys[0]
    bilayer(c, m - 0.75, m + 0.75, y, 0.2, [(m - 0.21, m + 0.21)])
    seven(c, m, y, high=0.42, step=0.056, wide=0.048, lit=True)
    dot(c, pocket(m, y, 0.42), 0.05)
    # Ten G proteins, then the rings, then the tagged enzymes, then the sugar.
    for k in range(10):
        c.circle((m + (k - 4.5) * 0.17, ys[1]), 0.062, fill=tint(GPROTEIN, 0.45), color=GPROTEIN, width=0.8)
    rs = shape.rng("flood")
    for k in range(28):
        ring(c, (m + (k - 13.5) * 0.078, ys[2] + (0.065 if k % 2 else -0.065)), 0.03, 1.0)
    for k in range(9):
        x = m + (k - 4) * 0.31
        target(c, (x, ys[3]), 0.09, 0.07)
        tag(c, (x + 0.06, ys[3] + 0.08), 0.055)
    for row in range(4):
        for k in range(46 + row):
            c.circle((m + (k - (45 + row) / 2) * 0.073 + 0.02 * rs.rand(), ys[4] + 0.11 - 0.07 * row + 0.01 * rs.rand()), 0.022, fill=tint(RESPONSE, 0.2), color=None)
    for y, n, words, col in zip(ys, ("1", r"\sim 10", r"\sim 10^{4}", r"\sim 10^{6}", r"\sim 10^{8}"),
                                (r"receptor", "G proteins", "cyclic AMP", r"tagged\\enzymes", r"sugar\\molecules"),
                                (RECEPTOR, GPROTEIN, MESSENGER, "ink", RESPONSE)):
        c.label((4.38, y), n, pos="left", color="accent", gap=0)
        lines(c, (4.46, y), words, pos="right", align="left", color=col, gap=0)
    for a, b, words in zip(ys, ys[1:], (r"\times 10", r"\times 1000", r"\times 100", r"\times 100")):
        c.arrow((4.22, a - 0.15), (4.22, b + 0.15), color="muted")
        c.label((4.14, (a + b) / 2), words, pos="left", color="muted", gap=0)
