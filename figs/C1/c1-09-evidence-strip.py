"""C1, Chapter 9, fig:evidence-strip (04-once-free-bacteria.md). Four panels, each one sign of a bacterial past: its
own ring of DNA, a double skin, bacterial-sized ribosomes, and division by splitting. Four separate signs that point
one way together. Not to scale."""

import numpy as np

from _c1_kit import inches, lines, rod
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_09 import DNA, FLOW, INNER, OUTER, RIBO, dna_ring, ribosomes, rod


CODE = "C1"


@figure("c1-09-evidence-strip", size=(5.3, 1.75),
        alt="A strip of four panels, each a sign of a bacterial past. Panel one: a small DNA ring, labelled its own "
            "genes. Panel two: a body with two membranes, the inner one shaded, labelled a double skin. Panel three: "
            "a small grain beside a larger one, labelled bacterial ribosomes. Panel four: one body pinching into two, "
            "labelled division by splitting.")
def evidence_strip(c):
    inches(c, 5.3, 1.75)
    xs = [0.65 + 1.295 * k for k in range(4)]
    y = 1.1
    for x, words in zip(xs, (r"its own genes", r"a double skin", r"bacterial\\ribosomes", r"division\\by splitting")):
        c.rounded_rect(x - 0.6, y - 0.5, x + 0.6, y + 0.5, 0.06, color="light", width=0.8)
        lines(c, (x, y - 0.54), words, pos="below", gap=1.0)
    # 1. A ring of DNA, with its genes as blocks.
    dna_ring(c, (xs[0], y), 0.3, width=1.4)
    # 2. Two membranes; the inner one is shaded.
    rod(c, (xs[1], y), 0.92, 0.56, color=OUTER, fill=tint(OUTER, 0.85), width=1.7)
    rod(c, (xs[1], y), 0.74, 0.38, fill=tint(INNER, 0.75), width=1.4)
    # 3. Two ribosomes: each has a small part on a large one.
    for dx, r, words in ((-0.27, 0.225, "cell's"), (0.3, 0.165, "its own")):
        at = np.array([xs[2] + dx, y - 0.08])
        c.polygon(shape.place(shape.blob(r, 0.72 * r, 0.02, shape.rng("big")), at - [0, 0.35 * r]), fill=tint(RIBO, 0.45), color=RIBO, width=1.0)
        c.polygon(shape.place(shape.blob(0.8 * r, 0.42 * r, 0.03, shape.rng("small")), at + [0, 0.72 * r]), fill=tint(RIBO, 0.75), color=RIBO, width=1.0)
        c.text((at[0], y + 0.3), words, pos="center", size="footnotesize")
    # 4. One body with a waist.
    x = np.linspace(-0.44, 0.44, 61)
    u = np.clip((np.abs(x) - 0.26) / 0.18, 0, 1)
    wide = 0.4 * np.sqrt(np.maximum(1 - u ** 2, 0)) * (1 - 0.72 * np.exp(-(x / 0.09) ** 2))
    top = np.stack([xs[3] + x, y + wide / 2], axis=1)
    c.polygon(np.vstack([top, (top * [1, -1] + [0, 2 * y])[::-1]]), fill=tint(INNER, 0.8), color=INNER, width=1.4)
    for s in (-1, 1):
        dna_ring(c, (xs[3] + s * 0.25, y), 0.09, width=0.9)
        c.arrow((xs[3], y + s * 0.36), (xs[3], y + s * 0.12), color=FLOW, width=1.0)
