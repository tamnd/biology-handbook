"""F6, Chapter 8, fig:f6-08-dna-in-one-picture (01-a-genome-in-a-text-file.md). Two strands, four codons, three amino acids."""

from _f6_08 import PARTNER, TABLE, bead, bracket, row, say, stop, w
from bhb.figlib import figure

W, H = w(1), 2.75
DNA, SIZE = "ATGGCTTGGTAA", 0.315


@figure("f6-08-dna-in-one-picture", size=(W, H), aspect="equal",
        alt="Two strands of DNA drawn as two rows of twelve letters. The upper row reads A T G G C T T G G T A A from the 5' end on the left to the 3' end on the right. The lower row has the partner of each letter, T A C C G A A C C A "
            "T T, and runs from the 3' end on the left to the 5' end on the right. Four brackets under the rows mark groups of three. Arrows lead from the first three groups to three joined beads with the letters M, A and W, and from "
            "the last group, TAA, to the word stop.")
def picture(c):
    c.view(0, W, 0, H)
    left = (W - 12 * SIZE) / 2
    up, down = 2.12, 1.66
    c.arrow((left, 2.52), (left + 0.95, 2.52), width=1.4)
    say(c, left + 1.02, 2.52, "the direction of reading", pos="right")
    for i in range(12):
        v = left + (i + 0.5) * SIZE
        c.segment((v, down + SIZE / 2), (v, up - SIZE / 2), color="muted", width=1.6)
    row(c, left, up, DNA, SIZE, ("5'", "3'"))
    row(c, left, down, "".join(PARTNER[s] for s in DNA), SIZE, ("3'", "5'"))
    y = 0.62
    mids = []
    for k in range(4):
        x0 = left + 3 * k * SIZE
        bracket(c, x0, x0 + 3 * SIZE, down - SIZE / 2 - 0.05, 0.08)
        mids.append(x0 + 1.5 * SIZE)
    c.segment((mids[0], y), (mids[2], y), color="ink", width=2.0)
    for k, m in enumerate(mids):
        c.arrow((m, down - SIZE / 2 - 0.17), (m, y + 0.26), width=1.3)
        meaning = TABLE[DNA[3 * k:3 * k + 3]]
        if meaning == "*":
            stop(c, m, y, 0.25, "stop")
        else:
            bead(c, m, y, 0.20, meaning)
    say(c, mids[1], 0.20, "three links of a protein")
