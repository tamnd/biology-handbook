"""F1, Chapter 13, fig:summary. The chapter in one picture: two numbers kept apart, the genome size and the gene

count, carried from a human genome through the onion test to the answer that the extra DNA is filler, not genes.
"""

from _f1_13 import CODE, dna_strip, onion, person, w  # noqa: F401
from bhb.figlib import figure

CX = [1.9, 5.5, 9.1, 12.7]
HW, HH = 1.55, 2.3
YC = 3.2


def _box(c, cx):
    c.rounded_rect(cx - HW, YC - HH, cx + HW, YC + HH, 0.25, color="ink", width=1.0, fill="white")


@figure("f1-13-summary", size=(w(0.8), 2.4), aspect="auto",
        alt="Four boxes left to right joined by arrows. The first, the size, shows a strip of DNA and reads about"
            " 3.2 billion base pairs. The second, the genes, shows a few marked blocks on a strip and reads about"
            " 20000 genes, about one per cent. The third, the onion test, shows an onion beside a human and reads"
            " five times more DNA, same genes. The fourth, the answer, shows a strip mostly shaded with a few"
            " genes and reads the extra is filler, not genes. Two numbers kept apart, the size and the gene count,"
            " carried from a human genome through the onion test to the answer that the extra DNA is filler.")
def summary(c):
    for cx in CX:
        _box(c, cx)
    for a, b in zip(CX[:-1], CX[1:]):
        c.path([(a + HW + 0.05, YC), (b - HW - 0.05, YC)], color="ink", width=1.0, arrow="->")

    # Box 1: the size.
    c.text((CX[0], YC + HH - 0.45), "the size", pos="below", size="footnotesize")
    dna_strip(c, CX[0] - 1.1, CX[0] + 1.1, YC + 0.6)
    c.text((CX[0], YC - 0.4), "~3.2 billion", pos="below", size="footnotesize")
    c.text((CX[0], YC - 0.9), "base pairs", pos="below", size="footnotesize", color="mutedtext")

    # Box 2: the genes.
    c.text((CX[1], YC + HH - 0.45), "the genes", pos="below", size="footnotesize")
    dna_strip(c, CX[1] - 1.1, CX[1] + 1.1, YC + 0.6, genes=((0.1, 0.2), (0.45, 0.55), (0.78, 0.88)))
    c.text((CX[1], YC - 0.4), "~20000 genes", pos="below", size="footnotesize")
    c.text((CX[1], YC - 0.9), "~1 in 100 codes", pos="below", size="footnotesize", color="mutedtext")

    # Box 3: the onion test.
    c.text((CX[2], YC + HH - 0.45), "the onion test", pos="below", size="footnotesize")
    person(c, CX[2] - 0.7, YC + 0.8, s=0.42)
    onion(c, CX[2] + 0.7, YC + 0.75, s=0.5)
    c.text((CX[2], YC - 0.5), "5x more DNA,", pos="below", size="footnotesize")
    c.text((CX[2], YC - 1.0), "same genes", pos="below", size="footnotesize", color="mutedtext")

    # Box 4: the answer.
    c.text((CX[3], YC + HH - 0.45), "the answer", pos="below", size="footnotesize")
    dna_strip(c, CX[3] - 1.1, CX[3] + 1.1, YC + 0.6, genes=((0.2, 0.28), (0.66, 0.74)), shade=True)
    c.text((CX[3], YC - 0.4), "the extra is", pos="below", size="footnotesize")
    c.text((CX[3], YC - 0.9), "filler, not genes", pos="below", size="footnotesize", color="mutedtext")
