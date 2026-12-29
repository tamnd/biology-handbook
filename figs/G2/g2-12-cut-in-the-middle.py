"""G2, Chapter 12, fig:g2-12-cut-in-the-middle. The guide let-7 on a target that pairs along its whole length, and on one that does not."""

from _g2_12 import FIVE, PAIR, THREE, inch, letters
from bhb.figlib import figure

GUIDE = "UGAGGUAGUAGGUUGUAUAGUU"  # let-7, 5' to 3'
STEP = 0.2


@figure(
    "g2-12-cut-in-the-middle",
    size=(5.29, 3.3),
    alt=(
        "Two duplexes of letters. In both the target runs from 5' at the left to 3' at the right, and the guide let-7 runs below it from 3' to 5'. "
        "Panel a: all 22 letters pair, and an arrow marks the cut between the target letters opposite guide letters 10 and 11. "
        "Panel b: the three target letters opposite guide letters 9, 10 and 11 do not pair and stand off, and there is no cut."
    ))
def cut_in_the_middle(c):
    inch(c)
    n = len(GUIDE)
    x0 = 0.52

    def at(g):
        return x0 + (n - g) * STEP  # the place of guide letter g (1 at the right)

    for k, (y, words) in enumerate(((3.17, "all letters pair, and the target is cut"), (1.52, "three letters in the middle do not pair, and there is no cut"))):
        c.text((0, y), r"\strut\textbf{(" + "ab"[k] + ")}~" + words, pos="right", gap=0)
        base = y - 0.98
        target = [PAIR[b] for b in GUIDE]
        if k:
            for g, b in ((9, "U"), (10, "C"), (11, "G")):  # guide 9 U, 10 A, 11 G
                target[g - 1] = b
        for g in range(1, n + 1):
            open_ = k and g in (9, 10, 11)
            letters(c, at(g), base + 0.34 + (0.13 if open_ else 0), target[g - 1], r=0.09)
            letters(c, at(g), base + 0.24 - (0.0 if open_ else 0), GUIDE[g - 1], r=0.09, up=False)
            if not open_:
                c.segment((at(g), base + 0.245), (at(g), base + 0.335), width=0.9)
        for yy, a, b in ((base + 0.43, FIVE, THREE), (base + 0.14, THREE, FIVE)):
            c.text((at(n) - 0.09, yy), a, pos="left", gap=3)
            c.text((at(1) + 0.09, yy), b, pos="right", gap=3)
        for g in (1, 10, 11, 22):
            c.text((at(g), base - 0.03), str(g), pos="below", gap=1.5)
        c.text((at(16), base - 0.03), "guide", pos="below", gap=1.5)
        if not k:
            m = (at(10) + at(11)) / 2
            c.arrow((m, base + 0.86), (m, base + 0.57), color="ink", width=1.4)
            c.text((m, base + 0.76), "cut", pos="right", gap=4)
