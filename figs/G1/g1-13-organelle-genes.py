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
    c.spline(loop, color=colour, width=1.1, closed=True)


@figure("g1-13-organelle-genes", size=(w(0.8), 3.2), aspect="equal",
        alt="A single cell drawn in cutaway. In the middle is the nucleus, holding paired rod chromosomes. Scattered"
            " in the cytoplasm around it are several mitochondria and chloroplasts, each drawn with a small closed"
            " loop of DNA inside. A call-out magnifies one mitochondrion to show its loop. A label reads: most genes"
            " sit in the nucleus, but the mitochondria and chloroplasts hold a few of their own.")
def organelle_genes(c):
    c.circle((3.4, 3.9), 2.9, color="ink", width=1.3, fill="white")
    # the nucleus with paired chromosomes
    c.circle((3.4, 3.9), 1.15, color="muted", width=1.1, fill=tint("dna", 0.82))
    for dx in (-0.45, 0.0, 0.45):
        chrom(c, 3.4 + dx - 0.07, 3.9, length=0.7)
        chrom(c, 3.4 + dx + 0.07, 3.9, length=0.7)
    c.text((3.4, 2.55), "nucleus", pos="below", size="footnotesize", color="mutedtext")
    # mitochondria and chloroplasts in the cytoplasm
    organelle(c, 1.9, 5.7, MITO)
    organelle(c, 5.0, 5.6, LEAF)
    organelle(c, 5.4, 2.6, MITO)
    organelle(c, 1.7, 2.3, LEAF)
    # the call-out magnifying one mitochondrion
    c.segment((1.9, 5.7), (0.9, 6.9), color="light", width=0.7)
    org_x, org_y = 1.3, 6.9
    pts = [(org_x + 0.7 * math.cos(math.radians(t)), org_y + 0.4 * math.sin(math.radians(t)))
           for t in range(0, 360, 20)]
    c.spline(pts, color="ink", width=1.0, closed=True, fill=tint(MITO, 0.6))
    loop = [(org_x + 0.34 * math.cos(math.radians(t)), org_y + 0.2 * math.sin(math.radians(t)))
            for t in range(0, 360, 20)]
    c.spline(loop, color=MITO, width=1.3, closed=True)
    c.text((org_x + 0.9, org_y), "its own DNA", pos="right", size="footnotesize", color="mutedtext")

    c.text((3.4, 0.55), "most genes sit in the nucleus, but the mitochondria", pos="center", size="footnotesize")
    c.text((3.4, 0.15), "and chloroplasts hold a few of their own", pos="center", size="footnotesize")
