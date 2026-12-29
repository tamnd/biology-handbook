"""F6, Chapter 8, fig:f6-08-reverse-strip (03-the-other-strand-by-program.md). Six rounds of the loop of reverseComplement in
c08reverse: the finger i on the row dna, and the row other after each round."""

from _f6_08 import LETTER, PARTNER, box, code, head, w
from bhb.figlib import figure, tint

PANELS = 6
W, H = w(1), 3.30
PW, PH = W / 3, 1.65
DNA, SIZE = "ATGCA", 0.215


@figure("f6-08-reverse-strip", size=(W, H), aspect="equal",
        alt="Six panels. Each shows a row of five boxes with the letters A T G C A, and under it a second row of five boxes named other, with the numbers 0 to 4. In panel one a finger points to the first letter, A, and T is written into "
            "box 4. In panel two it points to T, and A is written into box 3. In panel three G gives C in box 2. In panel four C gives G in box 1. In panel five the last A gives T in box 0. In panel six there is no finger, and the "
            "lower row reads T G C A T.")
def strip(c):
    c.view(0, W, 0, H)
    filled = {}
    n = len(DNA)
    for p in range(PANELS):
        x0, y0 = (p % 3) * PW, H - PH * (1 + p // 3)
        if p % 3:
            c.segment((x0, y0 + 0.14), (x0, y0 + PH - 0.12), color="light", width=0.6)
        left = x0 + 0.56
        xs = [left + (i + 0.5) * SIZE for i in range(n)]
        yd, yo = y0 + 1.06, y0 + 0.44
        head(c, x0 + 0.10, y0 + 1.48, str(p + 1), pos="right")
        code(c, left - 0.07, yd, "dna", pos="left")
        code(c, left - 0.07, yo, "other", pos="left")
        if p < n:
            filled[n - 1 - p] = PARTNER[DNA[p]]
        for i in range(n):
            box(c, xs[i], yd, SIZE, DNA[i], tint(LETTER[DNA[i]], 0.72), 2.0 if i == p else 0.8)
            letter = filled.get(i, "")
            box(c, xs[i], yo, SIZE, letter, tint(LETTER[letter], 0.72) if letter else "white", 2.0 if p < n and i == n - 1 - p else 0.8)
            code(c, xs[i], yo - 0.215, str(i), color="muted")
        if p < n:
            code(c, xs[p], y0 + 1.48, f"i={p}")
            c.arrow((xs[p], y0 + 1.38), (xs[p], yd + SIZE / 2 + 0.015), width=1.4)
            a, b = (xs[p], yd - SIZE / 2 - 0.02), (xs[n - 1 - p], yo + SIZE / 2 + 0.02)
            c.arrow(a, b, width=1.1)
