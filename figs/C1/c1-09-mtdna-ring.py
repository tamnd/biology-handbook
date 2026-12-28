"""C1, Chapter 9, fig:mtdna-ring (04-once-free-bacteria.md). Two loops of DNA at the same scale. The small one is the
human mitochondrial ring, with its 37 genes drawn as coloured blocks (13 for protein, 22 for tRNA, 2 for rRNA). The
large one is the tobacco chloroplast ring, about 9.4 times the circumference. The numbers and the ratio are read from
numbers.yaml and asserted. A free bacterium keeps its DNA as a ring like these; the nucleus keeps long threads."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_09 import DNA, chloroplast, numbers


CODE = "C1"

N = numbers("human-mtdna-length", "human-mtdna-genes", "tobacco-chloroplast-genome")
MT_BP = N["human-mtdna-length"]["value"]
MT_GENES = N["human-mtdna-genes"]["value"]
CP_BP = N["tobacco-chloroplast-genome"]["value"]
RATIO = round(CP_BP / MT_BP, 1)
assert (MT_BP, MT_GENES, CP_BP) == (16569, 37, 155844)
assert RATIO == 9.4, RATIO

PROTEIN, TRNA, RRNA = 13, 22, 2
assert PROTEIN + TRNA + RRNA == MT_GENES

# The genes in their order round the human ring (anderson1981): t for a tRNA, r for an rRNA, p for a protein.
ORDER = "trtrtptttptttttpttptppptptpptttpptptt"
KIND = {"p": "protein", "t": "rna", "r": "signal"}
assert [ORDER.count(k) for k in "ptr"] == [PROTEIN, TRNA, RRNA], ORDER


@figure("c1-09-mtdna-ring", size=(4.35, 3.05),
        alt="Two rings of DNA side by side at the same scale. The left ring is small and labelled human"
            " mitochondrion, 16,569 base pairs, 37 genes; an enlarged copy above it shows its genes as 37 coloured"
            " blocks around the ring. The right ring is about nine times larger and labelled tobacco chloroplast,"
            " 155,844 base pairs. A note says a free bacterium keeps its DNA as a ring like these, while the"
            " nucleus keeps long threads.")
def mtdna_ring(c):
    inches(c, 4.35, 3.05)
    big, small, view = (2.98, 1.78), (0.92, 1.4), (0.92, 2.3)
    r_big = 1.1
    r_small = r_big / RATIO
    # The large ring and the small ring, to the same scale.
    c.circle(big, r_big, color=DNA, width=1.8)
    c.circle(small, r_small, fill="white", color=DNA, width=1.8)
    lines(c, (big[0], big[1] + 0.32), r"tobacco\\chloroplast")
    c.label((big[0], big[1] + 0.02), r"155{,}844\ \mathrm{bp}", pos="center")
    lines(c, (big[0], big[1] - 0.33), r"about 9.4 times\\around")
    lines(c, (small[0], small[1] - r_small), r"human\\mitochondrion", pos="below", gap=1.0)
    c.label((small[0], 0.88), r"16{,}569\ \mathrm{bp}", pos="below", gap=1.0)
    # The small ring enlarged, with its genes in their order round the ring.
    r = 0.5
    for s in (-1, 1):
        c.segment((small[0] + s * r_small, small[1]), (view[0] + s * 0.94 * r, view[1] - 0.34 * r), color="muted", width=0.5)
    c.circle(view, r, fill="white", color=DNA, width=1.0)
    for i, kind in enumerate(ORDER):
        a = np.radians([90 - (i + k) * 360 / MT_GENES for k in (0.12, 0.5, 0.88)])
        q = [(view[0] + p * np.cos(t), view[1] + p * np.sin(t)) for p, way in ((r - 0.045, a), (r + 0.045, a[::-1])) for t in way]
        c.polygon(q, fill=KIND[kind], color=None)
    lines(c, view, r"37 genes,\\enlarged")
    for x, kind, words in ((0.1, "p", "13 for protein"), (1.55, "t", "22 for tRNA"), (2.85, "r", "2 for rRNA")):
        c.polygon([(x, 0.4), (x + 0.12, 0.4), (x + 0.12, 0.52), (x, 0.52)], fill=KIND[kind], color=None)
        c.text((x + 0.14, 0.46), words, pos="right", gap=1.5)
    c.text((2.115, 0.12), "a bacterium keeps a ring; the nucleus keeps long threads", pos="center", color="muted", size="footnotesize")
