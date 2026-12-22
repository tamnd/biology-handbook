"""C1, Chapter 9, fig:mtdna-ring (04-once-free-bacteria.md). Two loops of DNA at the same scale. The small one is the
human mitochondrial ring, with its 37 genes drawn as coloured blocks (13 for protein, 22 for tRNA, 2 for rRNA). The
large one is the tobacco chloroplast ring, about 9.4 times the circumference. The numbers and the ratio are read from
numbers.yaml and asserted. A free bacterium keeps its DNA as a ring like these; the nucleus keeps long threads."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import DNA, numbers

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

COUNTS = [("protein", "protein", PROTEIN), ("tRNA", "rna", TRNA), ("rRNA", "signal", RRNA)]


def gene_blocks(c, center, r):
    cats = sum(([col] * n for _, col, n in COUNTS), [])
    cx, cy = center
    for i, col in enumerate(cats):
        a = np.radians(90 - i * 360 / len(cats))
        p = (cx + r * np.cos(a), cy + r * np.sin(a))
        q = (cx + (r + 0.07) * np.cos(a), cy + (r + 0.07) * np.sin(a))
        c.segment(p, q, color=col, width=2.0)


@figure("c1-09-mtdna-ring", size=(4.28, 3.25),
        alt="Two rings of DNA side by side at the same scale. The left ring is small and labelled human mitochondrion, "
            "16,569 base pairs, 37 genes; its genes are drawn as 37 coloured blocks around the ring. The right ring is "
            "about nine times larger and labelled tobacco chloroplast, 155,844 base pairs. A note says a free "
            "bacterium keeps its DNA as a ring like these, while the nucleus keeps long threads.")
def mtdna_ring(c):
    r_small = 0.2
    r_big = r_small * RATIO
    small = (0.0, 0.0)
    big = (r_small + r_big + 1.0, 0.0)
    c.circle(small, r_small, color=DNA, width=1.6)
    gene_blocks(c, small, r_small)
    c.text((small[0], -r_small - 0.34), "human mitochondrion", pos="below")
    c.label((small[0], -r_small - 0.6), r"16{,}569\ \mathrm{bp}", pos="below")
    c.text((small[0], -r_small - 0.86), "37 genes", pos="below")
    c.circle(big, r_big, color=DNA, width=1.8)
    c.label(big, r"155{,}844\ \mathrm{bp}", pos="center")
    c.text((big[0], -r_big - 0.4), "tobacco chloroplast", pos="below")
    c.text((big[0], -r_big - 0.66), r"about 9.4 times around", pos="below")
    kx, ky = small[0] - 0.1, r_big - 0.1
    for j, (name, col, n) in enumerate(COUNTS):
        y = ky - j * 0.34
        c.segment((kx, y), (kx + 0.22, y), color=col, width=2.4)
        c.text((kx + 0.3, y), f"{name} x {n}", pos="right")
    c.text((big[0], r_big + 0.5), "a bacterium keeps a ring; the nucleus keeps long threads", pos="above",
           color="muted")
