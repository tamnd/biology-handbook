"""F6, Chapter 3, fig:f6-03-walk-along-dna (03-a-walk-along-dna.md). Six rounds of the loop of c03walk: the finger i and
the box gc after each round."""

from _f6_03 import box, code, head, strand, w
from bhb.figlib import figure

PANELS = 6
W, H = w(1), 2.90
PW, PH = W / 3, 1.45
DNA, SIZE = "ATGCGA", 0.18


@figure("f6-03-walk-along-dna", size=(W, H), aspect="equal",
        alt="Six panels. Each shows the same strand of DNA as a row of six letters, A T G C G A, from the 5' end on the left to the 3' end on the right, with a pointer named i under one letter and a box gc beside it. In panel one the "
            "pointer is at index 0 under A and gc holds 0. In panel two at index 1 under T, gc holds 0. In panel three at index 2 under G, gc holds 1. In panel four at index 3 under C, gc holds 2. In panel five at index 4 under G, "
            "gc holds 3. In panel six at index 5 under A, gc holds 3.")
def walk(c):
    c.view(0, W, 0, H)
    gc = 0
    for i, letter in enumerate(DNA):
        x0, y0 = (i % 3) * PW, H - PH * (1 + i // 3)
        if i % 3:
            c.segment((x0, y0 + 0.12), (x0, y0 + PH - 0.10), color="light", width=0.6)
        hit = letter in "GC"
        gc += hit
        left = x0 + (PW - 6 * SIZE) / 2
        head(c, left - 0.10, y0 + 1.24, f"round {i + 1}", pos="right")
        code(c, x0 + 1.19, y0 + 1.24, "gc")
        box(c, x0 + 1.45, y0 + 1.24, 0.26, 0.24, str(gc), fill="series5!18" if hit else "white", k=1.5 if hit else 1.0)
        xs = strand(c, left, y0 + 0.66, DNA, SIZE)
        v = xs[i]
        c.polygon([(v - SIZE / 2, y0 + 0.66), (v + SIZE / 2, y0 + 0.66), (v + SIZE / 2, y0 + 0.66 + SIZE), (v - SIZE / 2, y0 + 0.66 + SIZE)], color="ink", width=2.2)
        c.arrow((v, y0 + 0.38), (v, y0 + 0.63), width=1.6)
        code(c, min(max(v, x0 + 0.42), x0 + PW - 0.42), y0 + 0.26, f"i = {i}")
