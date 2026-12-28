"""F1, Chapter 13, fig:summary. The chapter in one picture: two numbers kept apart, the genome size and the gene
count, carried from a human genome through the onion test to the answer that the extra DNA is filler, not genes.
"""

from _f1_13 import CODE, dna_strip, onion, w  # noqa: F401
from _f1_shapes import person
from bhb.figlib import figure


BOXES = [(0.62, "the size", ("about 3.2 billion", "base pairs")), (1.97, "the genes", ("about 20000 genes,", "about 1 per cent")),
         (3.32, "the onion test", ("5 times more DNA,", "3 times the genes")), (4.67, "the answer", ("the extra", "is filler,", "not genes"))]


@figure("f1-13-summary", size=(w(1), 1.95), aspect="equal",
        alt="Four panels in a row joined by arrows, each a worked step from the chapter. The first, the size,"
            " shows a strip of DNA and reads about 3.2 billion base pairs. The second, the genes, shows a few"
            " marked blocks on the strip and reads about 20000 genes, about one per cent. The third, the onion"
            " test, shows an onion beside a human and reads five times more DNA, three times the genes. The"
            " fourth, the answer, shows a strip mostly shaded with a few genes and reads the extra is filler, not genes. The"
            " picture shows two numbers kept apart, the size and the gene count, carried from a human genome"
            " through the onion test to the answer that the extra DNA is filler.")
def summary(c):
    # the unit of the canvas is one inch
    for x, title, lines in BOXES:
        c.rounded_rect(x - 0.58, 0.05, x + 0.58, 1.9, 0.08, color="ink", width=1.0, fill="white")
        c.text((x, 1.76), "\\strut " + title, pos="center", size="footnotesize")
        for k, line in enumerate(lines):
            c.text((x, 0.58 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize", color="mutedtext")
        if x < 4:
            c.segment((x + 0.59, 0.98), (x + 0.76, 0.98), color="ink", width=1.0, arrow="->")
    dna_strip(c, 0.17, 1.07, 1.22, h=0.1)
    dna_strip(c, 1.52, 2.42, 1.22, h=0.1, genes=((0.1, 0.17), (0.45, 0.52), (0.78, 0.85)))
    person(c, 3.03, 0.93, 0.62)
    onion(c, 3.58, 1.24, 0.6)
    dna_strip(c, 4.22, 5.12, 1.22, h=0.1, genes=((0.2, 0.26), (0.66, 0.72)), shade=True)
