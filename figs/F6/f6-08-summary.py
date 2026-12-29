"""F6, Chapter 8, fig:f6-08-summary (summary.md). The chapter on one picture."""

from _f6_08 import DARK, bead, bracket, die, genes, genome, open_frames, other, rect, row, say, stop, text_sheet, w
from bhb.figlib import figure

W, H = w(1), 3.50
N = 48502


@figure("f6-08-summary", size=(W, H), aspect="equal",
        alt="One picture of the chapter. At the top left a sheet with letters. An arrow leads to two rows of letters with arrows in opposite directions, and from there to a row of letters with brackets of three. At the lower right six "
            "lines carry dark and white boxes. To the left of them a die stands for the shuffled text. At the lower left an open question mark stands beside three small pictures, a chain of beads, a shadow and a die.")
def summary(c):
    c.view(0, W, 0, H)
    top = 3.34
    # the file
    text_sheet(c, 0.12, 2.18, 0.72, 0.92, 6)
    say(c, 0.48, top, "a file")
    c.arrow((0.92, 2.64), (1.30, 2.64), width=1.4)
    # the two strands
    s, left = 0.215, 1.46
    row(c, left, 2.76, "ATGGC", s)
    row(c, left, 2.51, "TACCG", s)
    c.arrow((left, 2.96), (left + 5 * s, 2.96), width=1.2)
    c.arrow((left + 5 * s, 2.31), (left, 2.31), width=1.2)
    say(c, left + 2.5 * s, top, "two strands")
    c.arrow((2.72, 2.64), (3.10, 2.64), width=1.4)
    # threes
    left = 3.26
    row(c, left, 2.80, "ATGGCTTAA", s)
    say(c, left + 4.5 * s, top, "read in threes")
    for k, letter in enumerate("MA*"):
        x0 = left + 3 * k * s
        bracket(c, x0, x0 + 3 * s, 2.65, 0.08, 1.3)
        if letter == "*":
            stop(c, x0 + 1.5 * s, 2.36, 0.15)
        else:
            bead(c, x0 + 1.5 * s, 2.36, 0.14, letter)
    c.arrow((left + 4.5 * s, 2.14), (left + 4.5 * s, 1.86), width=1.4)
    # the map of open frames
    x0, x1 = 3.02, W - 0.08
    ends = {("+", last) for q, _, last, _ in genes() if q == "+"} | {("-", first) for q, first, _, _ in genes() if q == "-"}
    for k in range(6):
        y = 1.36 - 0.17 * k - (0.07 if k > 2 else 0)
        c.segment((x0, y), (x1, y), color="muted", width=0.7)
        text = genome() if k < 3 else other(genome())
        for start, codons in open_frames(text, k % 3, 150):
            a, b = start + 1, start + 3 * codons + 3
            hit = ("+", b) in ends
            if k > 2:
                a, b = N + 1 - b, N + 1 - a
                hit = ("-", a) in ends
            u, v = (x0 + (x1 - x0) * z / N for z in (a, b))
            rect(c, u, y - 0.05, v, y + 0.05, fill=DARK if hit else "white", color="ink", width=0.7)
    say(c, (x0 + x1) / 2, 1.62, "long open frames")
    # the shuffled text
    die(c, 2.20, 0.98, 0.42)
    c.arrow((2.62, 0.98), (2.92, 0.98), width=1.4)
    say(c, 2.24, 1.62, "shuffled text")
    say(c, 2.24, 0.46, "how many by")
    say(c, 2.24, 0.27, "chance?")
    # three explanations of an open frame
    c.rounded_rect(0.06, 0.12, 1.50, 1.80, 0.08, color="muted", width=0.9, dash="dashed")
    c.text((0.32, 0.95), r"\strut\Huge\textbf{?}")
    c.segment((0.76, 1.46), (1.24, 1.46), width=1.8)
    for i in range(3):
        bead(c, 0.76 + 0.24 * i, 1.46, 0.10)
    rect(c, 0.72, 0.98, 1.28, 1.09, fill=DARK, color="ink", width=0.8)
    rect(c, 0.80, 0.80, 1.20, 0.91, fill="white", color="ink", width=0.8)
    die(c, 0.94, 0.40, 0.25, k=0.8)
