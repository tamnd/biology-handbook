"""F6, Chapter 3, fig:f6-03-one-step-too-many (06-one-step-too-many.md). Letters 1 to 6 and indexes 0 to 5 on one strand."""

from _f6_03 import box, code, say, strand, w
from bhb.figlib import figure

W, H = w(1), 1.95
DNA, SIZE = "ATGCGA", 0.40


@figure("f6-03-one-step-too-many", size=(W, H), aspect="equal",
        alt="A strand of DNA as a row of six boxes with the letters A T G C G A, the 5' end on the left and the 3' end on the right. Above the boxes stand the numbers 1 to 6, marked letter, for people. Below the boxes stand the numbers 0 to "
            "5, marked index, in Go. After the last box follows an empty dashed box with the index 6 below it, marked no letter here.")
def step(c):
    c.view(0, W, 0, H)
    x, y = 1.50, 0.82
    xs = strand(c, x, y, DNA, SIZE)
    for i, v in enumerate(xs):
        say(c, v, y + SIZE + 0.17, str(i + 1))
        code(c, v, y - 0.17, str(i))
    say(c, 0.08, y + SIZE + 0.17, "letter, for people", pos="right")
    say(c, 0.08, y - 0.17, "index, in Go", pos="right")
    gx = x + 6 * SIZE + 0.72
    box(c, gx, y + SIZE / 2, SIZE, SIZE, color="series5", dash="dashed")
    code(c, gx, y - 0.17, "6", color="series5")
    say(c, gx, y + SIZE + 0.17, "no letter here", color="series5")
    c.arrow((xs[-1], y - 0.33), (gx, y - 0.33), color="series5", width=1.4)
    say(c, (xs[-1] + gx) / 2, y - 0.52, "one step too many", color="series5")
