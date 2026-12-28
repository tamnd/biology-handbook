"""C1, Chapter 13, fig:summary-cycle. The whole chapter on one loop, for self-testing with the labels covered. A
growing cell at G1, a chromosome becoming a joined X at S, a check mark at G2, and M broken into five small panels
across the top. A pinch at the end splits the cell in two, each starting a new G1. The three checkpoint gates are
marked in the rust-red accent. A drawing of our own, schematic, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_13 import CELL, CHROMO, FOLLOW, PHASE, arc_line, chromatid, gate, nucleus, pair, polar, ring_wedge, stage


CODE = "C1"


@figure("c1-13-summary-cycle", size=(5.08, 3.55),
        alt="The cell cycle drawn as one loop for self-testing. At G1 on the right, a small cell growing into a "
            "bigger one. At S at the bottom, a single chromosome becoming a joined X. At G2 on the left, a check mark. "
            "Across the top, M is broken into five small panels: prophase, prometaphase, metaphase, anaphase, "
            "telophase. A pinch at the top right splits the cell into two, each starting a new G1. Three rust-red "
            "gates mark the checkpoints: near the end of G1, at the end of G2, and inside M.")
def summary_cycle(c):
    inches(c, 5.08, 3.55)
    m, r0, r1 = (2.45, 1.0), 0.42, 0.72
    arcs = {"G1": (-60, 62), "S": (-150, -60), "G2": (-242, -150), "M": (62, 118)}
    # M opens into its five stages above.
    c.polygon([polar(m, r1, 118), polar(m, r1, 90), polar(m, r1, 62), (4.6, 2.36), (0.05, 2.36)], fill=tint(FOLLOW, 0.9), color=None)
    for name, (low, high) in arcs.items():
        ring_wedge(c, m, r0, r1, low, high, PHASE[name])
        c.text(polar(m, 0.57, (low + high) / 2), name, pos="center")
    c.path(arc_line(m, 0.32, 150, -150), color="muted", arrow="->")
    names = (("pro", "prophase"), ("prometa", "prometaphase"), ("meta", "metaphase"), ("ana", "anaphase"), ("telo", "telophase"))
    for k, (name, words) in enumerate(names):
        x = 0.46 + 0.97 * k + (0.06 if k == 4 else 0)
        stage(c, (x, 2.78), 0.36, name, width=1.0)
        c.text((x, 3.3), words, pos="center", size="footnotesize")
    # The split at the end of M, and the new cells that grow in G1.
    x = 4.4
    c.arrow((x, 2.36), (x, 2.12), color="ink")
    stage(c, (x, 1.86), 0.33, "two", width=1.0)
    c.arrow((x, 1.58), (x - 0.12, 1.36), color="ink")
    for u, r in ((3.6, 0.16), (4.3, 0.27)):
        c.circle((u, 1.0), r, color="ink", width=1.0, fill=CELL)
        nucleus(c, (u, 1.0), r * 0.48, width=0.8)
    c.arrow((3.8, 1.0), (4.0, 1.0), color="ink")
    # S: one rod becomes a joined pair. G2: checked.
    chromatid(c, [(3.0, 0.06), (3.0, 0.18), (3.0, 0.3)], 0.05, CHROMO)
    c.arrow((3.1, 0.18), (3.3, 0.18), color="ink")
    pair(c, (3.42, 0.18), 0.24, 0, CHROMO, 0.05, open=0.025)
    c.path([(1.28, 1.03), (1.37, 0.92), (1.55, 1.18)], color="plastid", width=2.6)
    for a in (-54, 123, 90):
        gate(c, polar(m, r1 + 0.02, a))
    gate(c, (0.14, 0.12))
    c.text((0.27, 0.12), "checkpoint", pos="right", gap=0)
