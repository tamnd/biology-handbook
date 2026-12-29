"""F6, Chapter 11, fig:f6-11-draw-again (04-samples-from-a-list.md). The first resample of the seed 11, draw by draw."""

from _f6_11 import PCG, SAMPLE, box, code, head, penguin, resample, w
from bhb.figlib import figure, tint

W, H = w(1), 3.05
WIDE, TALL = 0.50, 0.28
X = [0.40 + i * WIDE for i in range(10)]
UP, DOWN = 1.72, 0.40


@figure("f6-11-draw-again", size=(W, H), aspect="equal",
        alt="Two rows of ten boxes. The upper row is the sample, with an index from 0 to 9 above each box and a penguin that is larger when it is heavier. The masses are 4700, 5250, 5800, 5300, 5300, 4200, 5550, 4650, 4600 and 4400. The lower row is the first "
            "resample: 4400, 5550, 4400, 4600, 5300, 4400, 4700, 4200, 5800 and 5250. Three thick red arrows lead from the box with index 9 to three boxes below. The boxes with the indexes 4 and 7 are dashed and have no arrow.")
def draw_again(c):
    c.view(0, W, 0, H)
    drawn = resample(PCG(11))
    assert drawn == [9, 6, 9, 8, 3, 9, 0, 5, 2, 1]
    head(c, 0.12, 2.92, "the sample", pos="right")
    for i, x in enumerate(X):
        mass = SAMPLE[i]
        out = i not in drawn
        penguin(c, "Gentoo", x, UP + 0.42, 0.32 + 0.30 * (mass - 4200) / 1600, k=0.6)
        code(c, x, UP + 0.27, str(i), color="accent" if i == 9 else "ink")
        box(c, x, UP, WIDE, TALL, str(mass), fill=tint("accent", 0.75) if i == 9 else "white", dash="dashed" if out else "solid", color="muted" if out else "ink")
    for j, i in enumerate(drawn):
        if i != 9:
            c.arrow((X[i], UP - TALL / 2 - 0.02), (X[j], DOWN + TALL / 2 + 0.03), color="muted", width=0.9)
    for j, i in enumerate(drawn):
        if i == 9:
            c.arrow((X[i], UP - TALL / 2 - 0.02), (X[j], DOWN + TALL / 2 + 0.03), color="accent", width=1.7)
    for j, i in enumerate(drawn):
        box(c, X[j], DOWN, WIDE, TALL, str(SAMPLE[i]), fill=tint("accent", 0.75) if i == 9 else "white")
    head(c, 0.12, 0.11, "the first resample", pos="right")
