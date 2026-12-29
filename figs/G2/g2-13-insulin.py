"""G2, Chapter 13, fig:g2-13-insulin (section 6), with mech:g2-13-insulin. Two strains make the two chains of human insulin, and chemistry joins them."""

import numpy as np

from _g2_13 import inch, ring, rod, say
from bhb.figlib import BACK, FILL, MAIN, MARK, figure, tint

PANELS = 5  # the five numbered steps in one drawing
W, H = 5.29, 3.55
A = "GIVEQCCTSICSLYQLENYCN"
B = "FVNQHLCGSHLVEALYLVCGERGFFYTPKT"
COL = {"A": "series1", "B": "series2"}
assert len(A) == 21 and len(B) == 30


@figure("g2-13-insulin", size=(W, H),
        alt="Above, two cells with rounded ends. The left one holds a ring with a blue piece, the gene for chain A, and the right one a ring with an orange piece, the gene for chain B. An arrow leads down from each cell, with the words break the cells, cut off the chain, purify, mix. "
            "Below, chain A as a row of 21 blue beads with letters, and chain B as a row of 30 orange beads. Two red lines join the rows, and a third red line joins two beads inside chain A. Circles with the numbers 1 to 5 mark the steps.")
def insulin(c):
    inch(c, W, H)
    for x, k in ((1.30, "A"), (3.99, "B")):
        rod(c, x, 2.82, 1.90, 0.94, width=1.2)
        s = 0.07 if k == "A" else 0.10
        ring(c, x - 0.42, 2.82, 0.28, gene=[((-0.30, -0.02), "wall"), ((-0.02, -0.02 + 2 * s), COL[k])], thick=5.0)
        for dy in (0.18, 0.0, -0.18):
            c.path([(x + 0.12, 2.82 + dy), (x + 0.44, 2.82 + dy)], color="wall", width=3.0, layer=FILL)
            c.path([(x + 0.44, 2.82 + dy), (x + 0.44 + 2.2 * s, 2.82 + dy)], color=COL[k], width=3.0, layer=FILL)
        say(c, x, 3.42, f"strain with the gene for chain {k}")
        c.arrow((x, 2.30), (x, 1.92), color="ink", width=1.6)
    step = 0.168
    xb = 0.16
    xa = xb + 2 * step
    ya, yb = 1.32, 0.50
    pa = [(xa + k * step, ya) for k in range(21)]
    pb = [(xb + k * step, yb) for k in range(30)]
    for pts, word, col in ((pa, A, "series1"), (pb, B, "series2")):
        c.path([pts[0], pts[-1]], color=col, width=1.2, layer=BACK)
        for p, s in zip(pts, word):
            c.circle(p, 0.082, fill=tint(col, 0.75), color=col, width=0.7, layer=FILL)
            c.text(p, s)
    red = dict(color="series5", width=2.0, layer=MAIN)
    for i, j in ((7, 7), (20, 19)):
        assert A[i - 1] == B[j - 1] == "C"
        p, q = pa[i - 1], pb[j - 1]
        c.segment((p[0], p[1] - 0.085), (q[0], q[1] + 0.085), **red)
    assert A[5] == A[10] == "C"
    p, q = pa[5], pa[10]
    c.path([(p[0], ya + 0.085), (p[0], ya + 0.20), (q[0], ya + 0.20), (q[0], ya + 0.085)], **red)
    say(c, pa[-1][0] + 0.20, ya, "chain A, 21", pos="right", gap=0)
    say(c, pb[-1][0] + 0.10, yb - 0.24, "chain B, 30", pos="left", gap=0)
    say(c, 2.0, 0.91, "sulfur bridge", pos="center")
    say(c, 2.65, 2.18, "break the cells, cut off")
    say(c, 2.65, 1.98, "the chain, purify, mix")
    for x, y, word in ((1.18, 3.10, "1"), (0.88, 2.82, "2"), (1.98, 2.82, "3"), (1.08, 2.13, "4"), (2.62, 0.91, "5")):
        c.circle((x, y), 0.105, fill="white", color="ink", width=0.8, layer=MARK)
        c.text((x, y), word)
