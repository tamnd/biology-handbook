"""E1, Chapter 12, fig:e1-12-two-genes (05-two-changes-and-a-bad-cross.md). Two harmless changes in two populations and
the untested pair in the hybrid. A schematic drawing."""

from _e1_12 import CODE, FAINT, PALE, box, disc, sheet, w, wedge, words  # noqa: F401
from bhb.figlib import figure


def genotype(c, x, y, text, fill="white", half=0.95):
    box(c, x - half, y - 0.4, x + half, y + 0.4, fill=fill)
    words(c, x, y, text)


@figure("e1-12-two-genes", size=(w(1), 8.6 / 2.54), aspect="equal",
        alt="A drawing in four rows. At the top one box with the genotype AA BB, marked healthy. Two arrows lead down to"
            " two boxes. In the left column the box changes from AA BB to aa BB, with a wedge as the mark of the new"
            " allele a, and the word healthy. In the right column the box changes from AA BB to AA bb, with a disc as"
            " the mark of the new allele b, and the word healthy. From both sides arrows lead to one box at the bottom"
            " with the genotype Aa Bb. In it a filled wedge and a filled disc that do not fit stand for the alleles a"
            " and b, with the words never tested together, hybrid ill.")
def two_genes(c):
    sheet(c, 13.4, 8.6)
    mid = 6.7
    words(c, mid, 8.35, "one species")
    genotype(c, mid, 7.65, r"$AA\,BB$")
    words(c, mid + 1.1, 7.65, "healthy", pos="right")
    for s, name, new, mark in ((-1, "first population", r"$aa\,BB$", wedge), (1, "second population", r"$AA\,bb$", disc)):
        x = mid + s * 4.0
        c.arrow((mid + s * 0.5, 7.18), (x - s * 0.6, 6.2), color="ink", width=1.1)
        words(c, x + s * 1.1, 6.35 + 0.35, name)
        genotype(c, x, 5.7, r"$AA\,BB$")
        c.arrow((x, 5.24), (x, 4.42), color="ink", width=1.1)
        words(c, x + s * 0.25, 4.83, "one change", pos="right" if s > 0 else "left")
        genotype(c, x, 3.95, new, fill=FAINT)
        mark(c, x + s * 1.35, 3.95, 0.2)
        words(c, x + s * 1.7, 3.95, "healthy", pos="right" if s > 0 else "left")
        c.arrow((x - s * 0.4, 3.48), (mid + s * 2.15, 1.75), color="ink", width=1.1)
    box(c, mid - 2.05, 0.75, mid + 2.05, 2.15, fill=PALE, width=1.1)
    words(c, mid, 1.82, r"$Aa\,Bb$")
    wedge(c, mid - 0.3, 1.2, 0.24)
    disc(c, mid + 0.3, 1.2, 0.24)
    words(c, mid, 2.48, "the hybrid")
    words(c, mid, 0.42, "never tested together: hybrid ill")
