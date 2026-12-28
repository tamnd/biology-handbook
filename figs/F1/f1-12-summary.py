"""F1, Chapter 12, fig:summary. The chapter in one picture: one rule, doubling, carried from the two-day question
through the runaway sum of 132 doublings to the limit that always stops it.
"""

import math

from _f1_12 import CODE, bacterium, w  # noqa: F401
from _f1_shapes import earth
from bhb.figlib import figure


BOXES = [(0.62, "the rule", ("double $n$ times:", "multiply by $2^n$")), (1.97, "the question", ("one cell to the", "mass of the Earth")),
         (3.32, "the sum", ("132 doublings", "about 44 hours")), (4.67, "the limit", ("a flask stops", "at about 40", "doublings"))]


@figure("f1-12-summary", size=(w(1), 1.95), aspect="equal",
        alt="Four panels in a row joined by arrows, each a worked step from the chapter. The first panel, the"
            " rule, reads number equals start times two to the n. The second, the question, shows a bacterium"
            " and a globe and reads one cell to the mass of the Earth. The third, the sum, reads 132 doublings,"
            " about 44 hours. The fourth, the limit, shows an S-shaped curve levelling at a dashed line and"
            " reads a flask stops at about 40 doublings, carrying capacity. The picture shows one rule,"
            " doubling, carried from a question through a runaway sum to the limit that always stops it.")
def summary(c):
    # the unit of the canvas is one inch
    for x, title, lines in BOXES:
        c.rounded_rect(x - 0.58, 0.05, x + 0.58, 1.9, 0.08, color="ink", width=1.0, fill="white")
        c.text((x, 1.76), "\\strut " + title, pos="center", size="footnotesize")
        for k, line in enumerate(lines):
            c.text((x, 0.58 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize", color="mutedtext")
        if x < 4:
            c.segment((x + 0.59, 0.98), (x + 0.76, 0.98), color="ink", width=1.0, arrow="->")
    c.text((0.62, 1.2), r"$N = N_0 \times 2^n$", pos="center")
    bacterium(c, 1.61, 1.2, s=0.13)
    earth(c, 2.27, 1.2, 0.22)
    c.text((3.32, 1.2), r"$2^{132} \approx 5 \times 10^{39}$", pos="center", size="footnotesize")
    # an S-shaped curve that levels at the carrying capacity
    c.segment((4.2, 1.56), (5.14, 1.56), color="muted", width=0.8, dash="dashed")
    c.path([(4.2 + 0.94 * i / 40, 0.86 + 0.69 / (1 + math.exp(-10 * (i / 40 - 0.5)))) for i in range(41)], color="ink",
           width=1.3)
