"""C1, Chapter 9, fig:evidence-strip (04-once-free-bacteria.md). Four panels, each one sign of a bacterial past: its
own ring of DNA, a double skin, bacterial-sized ribosomes, and division by splitting. Four separate signs that point
one way together. Not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import DNA, INNER, OUTER, RIBO, dna_ring

CODE = "C1"


@figure("c1-09-evidence-strip", size=(5.3, 1.9),
        alt="A strip of four panels, each a sign of a bacterial past. Panel one: a small DNA ring, labelled its own "
            "genes. Panel two: a body with two membranes, the inner one shaded, labelled a double skin. Panel three: "
            "a small grain beside a larger one, labelled bacterial ribosomes. Panel four: one body pinching into two, "
            "labelled division by splitting.")
def evidence_strip(c):
    pw = 2.0
    xs = [0.0, pw, 2 * pw, 3 * pw]
    cy = 0.0
    for x in xs:
        c.rounded_rect(x - 0.92, cy - 0.85, x + 0.92, cy + 0.85, 0.08, color="light", width=0.8)
    # 1 its own genes
    dna_ring(c, (xs[0], cy + 0.1), 0.42)
    c.text((xs[0], cy - 0.95), "its own genes", pos="below")
    # 2 a double skin
    c.rounded_rect(xs[1] - 0.5, cy - 0.35, xs[1] + 0.5, cy + 0.55, 0.3, color=OUTER, width=1.6)
    c.rounded_rect(xs[1] - 0.4, cy - 0.25, xs[1] + 0.4, cy + 0.45, 0.24, color=INNER, width=1.4,
                   fill=tint(INNER, 0.8))
    c.text((xs[1], cy - 0.95), "a double skin", pos="below")
    # 3 bacterial ribosomes
    c.circle((xs[2] - 0.35, cy + 0.1), 0.34, fill=tint(RIBO, 0.5), color=RIBO, width=1.2)
    c.circle((xs[2] + 0.4, cy + 0.1), 0.16, fill=tint(RIBO, 0.5), color=RIBO, width=1.0)
    c.text((xs[2] - 0.35, cy + 0.1), "cell", pos="center")
    c.text((xs[2] + 0.4, cy + 0.42), "theirs", pos="above")
    c.text((xs[2], cy - 0.95), "bacterial ribosomes", pos="below")
    # 4 division by splitting
    c.rounded_rect(xs[3] - 0.55, cy - 0.3, xs[3] + 0.55, cy + 0.5, 0.3, color=INNER, width=1.4,
                   fill=tint(INNER, 0.85))
    c.segment((xs[3], cy - 0.3), (xs[3], cy + 0.5), color=OUTER, width=1.4, dash="dashed")
    c.arc((xs[3], cy + 0.1), 0.2, 250, 290, color=OUTER, width=1.2)
    c.text((xs[3], cy - 0.95), "division by splitting", pos="below")
