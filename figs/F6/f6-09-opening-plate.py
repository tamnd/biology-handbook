"""F6, Chapter 9, fig:f6-09-opening-plate (index.md). Read 64 of the data set, its letters 112 to 139, with the chance of a
wrong letter above each, and the same place in the genome of phage lambda."""

from _f6_09 import DOUBT, FAINT, cell, chance, code, genome, lead, phage, reads, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.30
FIRST, LAST = 112, 139
START = 44033  # the letter of the genome where the read begins, counted from 1
S = 0.158


@figure("f6-09-opening-plate", size=(W, H), aspect="equal",
        alt="At the top left a virus with a six-cornered head and a long tail, phage lambda. Beside it a long thin bar, one read of 154 letters, with a marked window near its right end. Two lines open the window to a row of 28 letter "
            "boxes, letters 112 to 139. A red column stands on each letter, its height the chance that this letter is wrong. The columns are low at the start and higher further on. Below runs the row of the genome with the same letters, "
            "but at letters 120 and 136 the two rows differ: the read has T where the genome has A and G. Both boxes are marked.")
def plate(c):
    c.view(0, W, 0, H)
    letters, scores = reads()[63]
    piece = genome()[START - 1:START - 1 + len(letters)]
    wrong = [i + 1 for i in range(len(letters)) if letters[i] != piece[i]]
    assert wrong == [120, 136] and abs(sum(map(chance, scores)) - 1.84) < 0.005
    phage(c, 0.42, 2.86, 0.72)
    say(c, 0.72, 3.08, "phage lambda", pos="right")
    # the whole read
    x0, x1, y = 1.30, W - 0.20, 2.62
    step = (x1 - x0) / 154
    rect(c, x0, y - 0.05, x1, y + 0.05, fill="white", width=0.9)
    a, b = x0 + (FIRST - 1) * step, x0 + LAST * step
    rect(c, a, y - 0.05, b, y + 0.05, fill=FAINT, color="accent", width=1.0)
    say(c, x1, 2.84, "one read, 154 letters", pos="left")
    # the window
    left = (W - 28 * S) / 2 + 0.28
    row, base = 0.92, 1.05
    lead(c, (a, y - 0.06), (left, 2.10))
    lead(c, (b, y - 0.06), (left + 28 * S, 2.10))
    tall = 24.0  # inches for a chance of 1
    c.segment((left - 0.02, base), (left + 28 * S + 0.02, base), color="ink", width=0.6)
    for k, i in enumerate(range(FIRST, LAST + 1)):
        x = left + (k + 0.5) * S
        h = chance(scores[i - 1]) * tall
        bad = i in wrong
        rect(c, x - 0.052, base, x + 0.052, base + h, fill="accent" if bad else DOUBT, color="accent", width=0.5)
        cell(c, x, row, S, letters[i - 1], fill=FAINT if bad else "white", color="ink", width=0.6)
        cell(c, x, 0.56, S, piece[i - 1], fill=FAINT if bad else tint("dna", 0.86), color="ink", width=0.6)
        if bad:
            c.segment((x, 0.65), (x, 0.83), color="accent", width=1.6)
            code(c, x, 0.32, str(i), color="accent")
    say(c, left - 0.06, row, "read", pos="left")
    say(c, left - 0.06, 0.56, "virus", pos="left")
    say(c, left, 1.90, "chance of a wrong letter", pos="right", color="accent")
    say(c, W / 2, 0.10, "where the read is wrong", color="accent")
