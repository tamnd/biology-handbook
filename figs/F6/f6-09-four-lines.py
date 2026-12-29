"""F6, Chapter 9, fig:f6-09-four-lines (02-four-lines-for-each-read.md). The first 20 letters of read 64 in the form of FASTQ."""

from _f6_09 import GLASS, LETTER, cell, code, head, reads, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.60
N, S = 20, 0.172
Y = (2.24, 1.66, 1.16, 0.66)


@figure("f6-09-four-lines", size=(W, H), aspect="equal",
        alt="Four rows on a light sheet, numbered 1 to 4 on the left and named on the right. Row 1, name: @SRR22857920.64 64/2. Row 2, letters: twenty boxes with G C T G C A T T C T G C G G T A A G C A. Row 3, plus: one plus sign. Row 4, one sign "
            "for each letter: twenty boxes with > > A 1 A 1 D F F F @ B 1 A E 1 F 1 A 1. A frame joins the fourth letter, G, with the fourth sign, 1.")
def four(c):
    c.view(0, W, 0, H)
    letters, scores = reads()[63]
    left = 0.42
    right = left + N * S
    rect(c, 0.06, 0.40, right + 0.10, 2.50, fill=GLASS, color=None)
    for k, y in enumerate(Y):
        head(c, 0.22, y, str(k + 1))
    code(c, left, Y[0], "@SRR22857920.{}64 64/2", pos="right")
    code(c, left + 0.5 * S, Y[2], "+")
    for k in range(N):
        x = left + (k + 0.5) * S
        l = letters[k]
        cell(c, x, Y[1], S, l, fill=tint(LETTER[l], 0.75), width=0.7)
        cell(c, x, Y[3], S, sign(scores[k]), width=0.7)
    x = left + 3.5 * S
    rect(c, x - 0.097, Y[3] - 0.135, x + 0.097, Y[1] + 0.135, fill=None, width=1.6)
    for y, words in zip(Y, ("its name", "the letters", "a plus sign", "one sign each")):
        say(c, right + 0.18, y, words, pos="right")
    say(c, x, 0.20, "letter 4 and its sign")


def sign(score):
    s = chr(score + 33)
    return {">": r"\textgreater{}", "<": r"\textless{}"}.get(s, s)
