"""F6, Chapter 8, fig:f6-08-three-frames (04-three-letters-at-a-time.md). The first letters of the gene J in three frames."""

from _f6_08 import TABLE, bead, bracket, genome, head, row, stop, w
from bhb.figlib import figure

W, H = w(1), 3.20
SIZE = 0.262


@figure("f6-08-three-frames", size=(W, H), aspect="equal",
        alt="The same fifteen letters of DNA, A T G G G T A A A G G A A G C, in three rows. In frame one the cuts are ATG GGT AAA GGA AGC, with the letters M G K G S under them. In frame two one letter is left over at the start, and the "
            "cuts are TGG GTA AAG GAA, with W V K E. In frame three two letters are left over, and the cuts are GGG TAA AGG AAG, with G, a stop sign, R and K.")
def frames(c):
    c.view(0, W, 0, H)
    dna = genome()[15504:15519]
    assert dna == "ATGGGTAAAGGAAGC"
    left = 1.16
    for shift in range(3):
        y = H - 0.24 - 1.05 * shift
        head(c, 0.06, y, f"frame {shift + 1}", pos="right")
        row(c, left, y, dna, SIZE)
        for i in range(shift, len(dna) - 2, 3):
            x0 = left + i * SIZE
            bracket(c, x0, x0 + 3 * SIZE, y - SIZE / 2 - 0.05, 0.08, 1.3)
            m, meaning = x0 + 1.5 * SIZE, TABLE[dna[i:i + 3]]
            if meaning == "*":
                stop(c, m, y - 0.46, 0.155, "*")
            else:
                bead(c, m, y - 0.46, 0.14, meaning)
