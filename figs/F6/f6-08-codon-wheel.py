"""F6, Chapter 8, fig:f6-08-codon-wheel (04-three-letters-at-a-time.md). The standard genetic code as a wheel and as a map.

The order of the letters is T, C, A, G in each ring, clockwise from the top, as in the program of the chapter."""

import numpy as np

from _f6_08 import CASE, GLASS, LETTER, TABLE, code, head, rect, w
from bhb.figlib import figure, tint

W, H = w(1), 3.42
CX, CY = 1.70, 1.71
R = [0.0, 0.44, 0.83, 1.31, 1.66]
ORDER = "TCAG"


def field(c, r0, r1, a, b, **kw):
    """A field of a ring between the shares a and b of the turn, clockwise from the top."""
    t = np.pi / 2 - 2 * np.pi * np.linspace(a, b, max(3, int(90 * (b - a)) + 2))
    outer = np.stack([CX + r1 * np.cos(t), CY + r1 * np.sin(t)], axis=1)
    inner = np.stack([CX + r0 * np.cos(t[::-1]), CY + r0 * np.sin(t[::-1])], axis=1) if r0 else np.array([(CX, CY)])
    c.polygon(np.vstack([outer, inner]), **kw)


def spot(r, a):
    t = np.pi / 2 - 2 * np.pi * a
    return CX + r * np.cos(t), CY + r * np.sin(t)


@figure("f6-08-codon-wheel", size=(W, H), aspect="equal",
        alt="On the left a wheel with four rings. The inner ring has the four letters T, C, A, G for the first place of a codon, the second ring has sixteen fields for the second place, and the third ring has 64 fields for the third place. "
            "The outer ring gives the letter of the amino acid, or a star for stop. The path A, T, G to the letter M is marked. On the right a card with two columns, named table, with the rows TTT F, TTC F, TTA L, ATG M and TAA star, "
            "and dots for the rest.")
def wheel(c):
    c.view(0, W, 0, H)
    codons = [a + b + d for a in ORDER for b in ORDER for d in ORDER]
    for i, a in enumerate(ORDER):
        field(c, 0, R[1], i / 4, (i + 1) / 4, fill=tint(LETTER[a], 0.68), color="ink", width=0.9)
        head(c, *spot(0.27, (i + 0.5) / 4), a)
        for j, b in enumerate(ORDER):
            k = 4 * i + j
            field(c, R[1], R[2], k / 16, (k + 1) / 16, fill=tint(LETTER[b], 0.72), color="ink", width=0.8)
            code(c, *spot((R[1] + R[2]) / 2, (k + 0.5) / 16), b)
    for k, codon in enumerate(codons):
        field(c, R[2], R[3], k / 64, (k + 1) / 64, fill=tint(LETTER[codon[2]], 0.76), color="ink", width=0.4)
        code(c, *spot(1.17, (k + 0.5) / 64), codon[2])
    first = 0
    for k in range(1, 65):
        if k == 64 or TABLE[codons[k]] != TABLE[codons[first]] or k % 16 == 0:
            meaning = TABLE[codons[first]]
            field(c, R[3], R[4], first / 64, k / 64, fill=CASE if meaning == "*" else "white", color="ink", width=0.8)
            head(c, *spot((R[3] + R[4]) / 2, (first + k) / 128), meaning)
            first = k
    # the path of ATG
    i, j, k = ORDER.index("A"), ORDER.index("T"), ORDER.index("G")
    m = 16 * i + 4 * j + k
    field(c, 0, R[1], i / 4, (i + 1) / 4, color="ink", width=2.2)
    field(c, R[1], R[2], (4 * i + j) / 16, (4 * i + j + 1) / 16, color="ink", width=2.2)
    field(c, R[2], R[3], m / 64, (m + 1) / 64, color="ink", width=2.0)
    field(c, R[3], R[4], m / 64, (m + 1) / 64, color="ink", width=2.2)
    # the map as a card
    x0, x1, tall, top = 3.74, 5.10, 0.29, 2.66
    code(c, (x0 + x1) / 2, top + 0.17, "table")
    mid = x0 + 0.80
    rows = ["TTT", "TTC", "TTA", "...", "ATG", "...", "TAA", "..."]
    for r, codon in enumerate(rows):
        y = top - (r + 1) * tall
        rect(c, x0, y, mid, y + tall, fill=GLASS, color="ink", width=0.8)
        rect(c, mid, y, x1, y + tall, fill="white", color="ink", width=0.8)
        if codon == "...":
            for u in (-0.09, 0.0, 0.09):
                c.circle(((x0 + mid) / 2 + u, y + tall / 2), 0.014, n=16, fill="ink", color="ink", width=0.3)
            continue
        code(c, (x0 + mid) / 2, y + tall / 2, codon)
        code(c, (mid + x1) / 2, y + tall / 2, TABLE[codon])
        if codon == "ATG":
            rect(c, x0, y, x1, y + tall, color="ink", width=2.2)
