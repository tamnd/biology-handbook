"""G1, Chapter 5, fig:opening-plate. Incomplete dominance in the snapdragon: a red parent crossed with a white one

gives an all-pink first generation, and the pink plants crossed among themselves give a second generation of one red
to two pink to one white. The heterozygote is in between, and red and white both return whole [@correns1900].
"""

from _g1_05 import CODE, PINK, RED, WHITE, petal_flower, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-05-opening-plate", size=(w(1), 2.8), aspect="equal",
        alt="Three rows of snapdragon flowers joined by lines that run from parents down to offspring. The top row"
            " has two parents: on the left a red flower, on the right a white flower, with a cross sign between them."
            " The middle row is the first generation, three flowers, every one pink, halfway between red and white."
            " The bottom row is the second generation, four flowers: one red, two pink and one white, so the red and"
            " the white have come back whole. Labels read red, white, all pink, and one red to two pink to one"
            " white.")
def opening_plate(c):
    top, mid, bot = 5.4, 3.3, 1.1
    petal_flower(c, 4.0, top, r=0.4, fill=RED)
    petal_flower(c, 8.0, top, r=0.4, fill=WHITE)
    c.text((6.0, top), "x", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.0, top - 0.75), "red", pos="center", size="footnotesize", color="mutedtext")
    c.text((8.0, top - 0.75), "white", pos="center", size="footnotesize", color="mutedtext")
    f1 = [3.3, 6.0, 8.7]
    for x in f1:
        petal_flower(c, x, mid, r=0.36, fill=PINK)
    c.text((10.3, mid), "all pink", pos="left", size="footnotesize", color="mutedtext")
    f2 = [(2.4, RED), (5.0, PINK), (7.6, PINK), (10.2, WHITE)]
    for x, col in f2:
        petal_flower(c, x, bot, r=0.34, fill=col)
    c.text((6.3, bot - 0.75), "1 red : 2 pink : 1 white", pos="center", size="footnotesize", color="ink")
    lw, col = 0.8, "muted"
    c.segment((4.0, top - 0.95), (8.0, top - 0.95), color=col, width=lw)
    c.segment((6.0, top - 0.95), (6.0, mid + 0.7), color=col, width=lw)
    c.segment((f1[0], mid + 0.7), (f1[-1], mid + 0.7), color=col, width=lw)
    for x in f1:
        c.segment((x, mid + 0.7), (x, mid + 0.45), color=col, width=lw)
    c.segment((6.0, mid - 0.6), (6.0, bot + 0.7), color=col, width=lw)
    c.segment((f2[0][0], bot + 0.7), (f2[-1][0], bot + 0.7), color=col, width=lw)
    for x, _ in f2:
        c.segment((x, bot + 0.7), (x, bot + 0.45), color=col, width=lw)
