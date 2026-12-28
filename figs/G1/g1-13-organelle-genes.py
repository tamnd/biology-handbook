"""G1, Chapter 13, fig:organelle-genes. Where the genes sit in a cell. Most are in the nucleus, on the chromosomes,

but the mitochondria and the chloroplasts each hold a small loop of their own DNA. A gene on such a loop does not
follow the chromosomes through meiosis, so it does not follow Mendel's rules [@sager1954].
"""

import math

from _g1_13 import CODE, LEAF, MITO, chrom, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import tint


def organelle(c, x, y, colour, s=1.0):
    pts = [(x + 0.42 * s * math.cos(math.radians(t)), y + 0.24 * s * math.sin(math.radians(t)))
           for t in range(0, 360, 30)]
    c.spline(pts, color="ink", width=1.0, closed=True, fill=tint(colour, 0.6))
    loop = [(x + 0.2 * s * math.cos(math.radians(t)), y + 0.12 * s * math.sin(math.radians(t)))
            for t in range(0, 360, 40)]
    c.spline(loop, color=colour, width=1.1 if s < 2 else 1.6, closed=True)


@figure("g1-13-organelle-genes", size=(w(0.8), 3.3), aspect="equal",
        alt="A single cell drawn in cutaway. In the middle is the nucleus, holding paired rod chromosomes. Scattered"
            " in the cytoplasm around it are several mitochondria and chloroplasts, each drawn with a small closed"
            " loop of DNA inside. A call-out magnifies one mitochondrion to show its loop. A label reads: most genes"
            " sit in the nucleus, but the mitochondria and chloroplasts hold a few of their own.")
def organelle_genes(c):
    cx, cy = 2.8, 3.8
    # the call-out: two lines from one mitochondrion to the same one drawn large
    big = (7.1, 4.75)
    c.circle((cx, cy), 2.6, color="ink", width=1.3, fill="white")
    # the nucleus with paired chromosomes
    c.circle((cx, cy), 1.0, color="muted", width=1.1, fill=tint("dna", 0.82))
    for dx in (-0.5, 0.0, 0.5):
        chrom(c, cx + dx - 0.1, cy, length=0.7)
        chrom(c, cx + dx + 0.1, cy, length=0.7)
    c.text((cx, cy - 1.05), "nucleus", pos="below", size="footnotesize", color="mutedtext")
    # mitochondria and chloroplasts in the cytoplasm
    organelle(c, 1.2, 5.0, LEAF)
    organelle(c, 2.6, 5.7, MITO)
    organelle(c, 4.3, 4.95, MITO)
    organelle(c, 1.1, 2.6, MITO)
    organelle(c, 4.5, 2.7, LEAF)
    c.segment((4.35, 5.19), (6.9, 5.4), color="muted", width=0.8)
    c.segment((4.35, 4.71), (6.9, 4.1), color="muted", width=0.8)
    organelle(c, *big, MITO, s=2.8)
    c.text((big[0], big[1] + 0.75), "mitochondrion", pos="above", size="footnotesize", color="mutedtext")
    c.text((big[0], big[1] - 0.75), "its own DNA", pos="below", size="footnotesize", color="mutedtext")
    c.segment((4.92, 2.68), (5.95, 2.55), color="muted", width=0.8)
    c.text((6.0, 2.53), "chloroplast", pos="right", size="footnotesize", color="mutedtext")

    c.text((4.2, 0.85), "most genes sit in the nucleus, but the mitochondria", pos="center", size="footnotesize")
    c.text((4.2, 0.45), "and chloroplasts hold a few of their own", pos="center", size="footnotesize")
