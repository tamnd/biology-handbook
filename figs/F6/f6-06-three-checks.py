"""F6, Chapter 6, fig:f6-06-three-checks (07-tests-across-scales.md). Wrong letters left in 10 million copied ones.

From Kunkel 2009: the choice of the letter fails about once in 10,000 letters, proofreading lowers this 10 to 100 times,
and the repair of mismatches lowers it another 100 to 1,000 times. For 10 million letters: 1,000; 10 to 100; 0.01 to 1.
"""

import numpy as np

from _f6_06 import head, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
Y0, UP = 0.62, 0.335          # the height of 0.01, and one power of ten


def level(v):
    return Y0 + UP * (np.log10(v) + 2)


def strands(c, x0, x1, y, new_to, skip=(), bad=None):
    """Two strands of DNA with their pairs; the lower one is the new one and reaches to new_to."""
    c.segment((x0, y + 0.13), (x1, y + 0.13), color="dna", width=2.2)
    c.segment((x0, y - 0.13), (new_to, y - 0.13), color=tint("dna", 0.35), width=2.2)
    for u in np.arange(x0 + 0.06, x1, 0.105):
        c.segment((u, y + 0.13), (u, y + 0.015), color="dna", width=1.6)
        if u < new_to and not any(abs(u - s) < 0.05 for s in skip):
            c.segment((u, y - 0.13), (u, y - 0.015), color=tint("dna", 0.35), width=1.6)


def enzyme(c, x, y, a, b, name, fill):
    c.polygon(sh.blob(a, b, 0.05, sh.rng(name, 5), power=2.4) + (x, y), fill=fill, color="protein", width=1.0)


def wrong(c, x, y0, y1):
    c.segment((x, y0), (x, y1), color="accent", width=2.8)


@figure("f6-06-three-checks", size=(W, H), aspect="equal",
        alt="Three steps down from left to right on a scale of powers of ten, for the wrong letters left in 10 million copied ones. After the choice of the letter there are about 1,000. After proofreading there are 10 to 100. After the repair "
            "of mismatches there are at most 1, and in the best case 1 in 100 copies of this length. A small drawing over each step shows the enzyme on the strand, a letter that is cut out, and a repair protein on the finished strand.")
def three_checks(c):
    c.view(0, W, 0, H)
    left = 0.78
    for v, name in ((1000, "1,000"), (100, "100"), (10, "10"), (1, "1"), (0.1, "0.1"), (0.01, "0.01")):
        c.segment((left, level(v)), (W - 0.05, level(v)), color="light", width=0.6)
        c.segment((left - 0.04, level(v)), (left, level(v)), color="ink", width=0.7)
        say(c, left - 0.06, level(v), name, pos="left")
    c.segment((left, Y0 - 0.06), (left, level(1000) + 0.10), color="ink", width=0.7)
    say(c, 0.10, level(1000) + 0.20, "wrong letters left", pos="right")
    edge = [left + 0.06, 2.30, 3.80, W - 0.05]
    mids = [(a + b) / 2 for a, b in zip(edge, edge[1:], strict=False)]
    spans = [(1000, 1000), (10, 100), (0.01, 1)]
    for i, (lo, hi) in enumerate(spans):
        a, b = edge[i] + 0.05, edge[i + 1] - 0.05
        y0, y1 = level(lo), level(hi)
        if lo == hi:
            c.segment((a, y0), (b, y0), color="accent", width=4.0)
        else:
            c.rounded_rect(a, y0, b, y1, 0.03, fill=tint("accent", 0.72), color="accent", width=1.2)
    for i in (0, 1):
        x = edge[i + 1]
        c.arrow((x, level(spans[i][0]) - 0.04), (x, level(spans[i + 1][1]) + 0.03), width=1.1)
    # 1: the enzyme that adds letters
    x, y = mids[0], level(1000) + 0.52
    enzyme(c, x + 0.18, y, 0.36, 0.33, "polymerase", tint("protein", 0.80))
    strands(c, edge[0] + 0.30, edge[1] - 0.02, y, x + 0.22)
    wrong(c, x + 0.186, y - 0.13, y - 0.015)
    # 2: the last letter is cut out
    x, y = mids[1], level(100) + 0.62
    enzyme(c, x + 0.12, y, 0.36, 0.33, "polymerase", tint("protein", 0.80))
    strands(c, edge[1] + 0.10, edge[2] - 0.08, y, x + 0.05)
    wrong(c, x + 0.36, y - 0.52, y - 0.40)
    c.path([(x + 0.29, y - 0.52), (x + 0.43, y - 0.52)], color="accent", width=2.2)
    c.arrow((x + 0.13, y - 0.17), (x + 0.27, y - 0.42), color="accent", width=1.2)
    # 3: a repair protein finds a bump in the finished strand
    x, y = mids[2], level(1) + 0.62
    c.polygon(sh.blob(0.27, 0.30, 0.05, sh.rng("clamp", 3), power=2.4) + (x, y), fill=tint("signal", 0.75), color="signal", width=1.0)
    strands(c, edge[2] + 0.10, edge[3] - 0.08, y, edge[3] - 0.08, skip=(x,))
    wrong(c, x, y - 0.13, y - 0.03)
    for m, words in zip(mids, ("choice of the letter", "proofreading", "mismatch repair"), strict=True):
        say(c, m, 0.24, words)
