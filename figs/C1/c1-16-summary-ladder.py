"""C1, Chapter 16, fig:summary-ladder. The chapter on one page: on the left, the ladder of potency with its two
arrows; on the right, the blood family, one slow stem cell feeding many fast mature cells; between them, the one
sentence that ties the book together. Schematic, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint

from _c1_16 import COMMIT, MATURE, STEM, cell, loop, w

CODE = "C1"


@figure("c1-16-summary-ladder", size=(w(0.95), 2.95), alt="On the left, the ladder of potency from totipotent egg at the top down to a specialised cell at the"
            " bottom, with a downward arrow labelled differentiation and an upward arrow labelled reprogramming."
            " On the right, the blood family tree growing from one slow stem cell to millions of fast-made mature"
            " cells. A line at the foot reads: same DNA, different genes switched on.")
def summary_ladder(c):
    inches(c, w(0.95), 2.95)
    x = 1.05
    for k, (name, col) in enumerate((("totipotent", "accent"), ("pluripotent", STEM), ("multipotent", STEM), ("specialised", MATURE))):
        y, half = 2.62 - 0.56 * k, 0.56 - 0.03 * k
        c.rounded_rect(x - half, y - 0.15, x + half, y + 0.15, 0.06, color=col, width=1.0, fill=tint(col, 0.86))
        c.text((x, y), name, pos="center")
    c.arrow((0.32, 2.78), (0.32, 0.78), width=1.4)
    c.arrow((1.78, 0.78), (1.78, 2.78), color="muted", width=1.1, dash="dashed")
    c.text((0.0, 0.6), "differentiation", pos="right", gap=0)
    c.text((2.05, 0.6), "reprogramming", pos="center", color="mutedtext")
    root = (2.55, 1.88)
    x1, x2, x3 = 3.1, 3.6, 4.1
    ends = np.linspace(2.72, 1.04, 8)
    mid = ends.reshape(4, 2).mean(axis=1)
    first = mid.reshape(2, 2).mean(axis=1)
    for i in range(2):
        c.segment((root[0] + 0.2, root[1]), (x1 - 0.12, first[i]), color="muted", width=1.2)
    for i in range(4):
        c.segment((x1 + 0.12, first[i // 2]), (x2 - 0.1, mid[i]), color="muted", width=0.9)
    for i in range(8):
        c.segment((x2 + 0.1, mid[i // 2]), (x3 - 0.08, ends[i]), color="muted", width=0.6)
        cell(c, (x3, ends[i]), 0.085, MATURE, f"end{i}")
    for i in range(4):
        cell(c, (x2, mid[i]), 0.1, COMMIT, f"mid{i}")
    for i in range(2):
        cell(c, (x1, first[i]), 0.12, COMMIT, f"first{i}")
    cell(c, root, 0.2, STEM, "root")
    loop(c, root, 0.2)
    lines(c, (root[0] - 0.02, root[1] - 0.22), r"one slow\\stem cell", pos="below", color=STEM)
    lines(c, (x3 + 0.12, 1.88), r"millions,\\made fast", pos="right", align="left", color=MATURE)
    c.text((2.45, 0.12), "same DNA, different genes switched on", pos="center", color="accent")
