"""G1, Chapter 6, fig:opening-plate. Two white sweet peas crossed give an all-purple first generation, and the

purple plants crossed among themselves give a second generation of nine purple to seven white. Two whites make a
purple, and the purple then splits in a ratio that is not the plain nine to three to three to one [@bateson1908].
"""

from _g1_06 import CODE, PURPLE, WHITE, petal_flower, w  # noqa: F401
from bhb.figlib import figure

# the sixteen offspring of the second generation, nine purple and seven white, as a four by four block
_F2 = [
    [True, True, True, False],
    [True, True, False, True],
    [False, True, True, False],
    [True, False, False, False],
]


@figure("g1-06-opening-plate", size=(w(1), 3.1), aspect="equal",
        alt="Three rows of sweet pea flowers joined by lines that run from parents down to offspring. The top row has"
            " two parents: on the left a white flower, on the right a white flower, with a cross sign between them."
            " The middle row is the first generation, three flowers, every one purple. The bottom row is the second"
            " generation, sixteen small flowers in a block: nine of them purple and seven white. Labels read white,"
            " white, all purple, and nine purple to seven white.")
def opening_plate(c):
    top, mid = 6.4, 4.2
    petal_flower(c, 4.0, top, r=0.4, fill=WHITE)
    petal_flower(c, 8.0, top, r=0.4, fill=WHITE)
    c.text((6.0, top), "x", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.0, top - 0.75), "white", pos="center", size="footnotesize", color="mutedtext")
    c.text((8.0, top - 0.75), "white", pos="center", size="footnotesize", color="mutedtext")
    f1 = [3.3, 6.0, 8.7]
    for x in f1:
        petal_flower(c, x, mid, r=0.34, fill=PURPLE)
    c.text((10.3, mid), "all purple", pos="left", size="footnotesize", color="mutedtext")

    # the second generation, a four by four block
    x0, y0, dx = 3.6, 2.2, 0.82
    for i, row in enumerate(_F2):
        for j, purple in enumerate(row):
            petal_flower(c, x0 + j * dx, y0 - i * dx, r=0.22, fill=PURPLE if purple else WHITE)
    c.text((6.0, y0 - 3 * dx - 0.7), "9 purple : 7 white", pos="center", size="footnotesize", color="ink")

    # the lines that join parents to offspring
    lw, col = 0.8, "muted"
    c.segment((4.0, top - 0.95), (8.0, top - 0.95), color=col, width=lw)
    c.segment((6.0, top - 0.95), (6.0, mid + 0.65), color=col, width=lw)
    c.segment((f1[0], mid + 0.65), (f1[-1], mid + 0.65), color=col, width=lw)
    for x in f1:
        c.segment((x, mid + 0.65), (x, mid + 0.42), color=col, width=lw)
    c.segment((6.0, mid - 0.55), (6.0, y0 + dx * 0.5 + 0.45), color=col, width=lw)
