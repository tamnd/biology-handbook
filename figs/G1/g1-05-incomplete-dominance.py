"""G1, Chapter 5, fig:incomplete-dominance. The second-generation cross of two pink snapdragons, drawn as a Punnett

square. Each pink parent makes gametes C to the R and C to the W in equal numbers, so the square gives one red to two
pink to one white: the three genotypes keep the same one to two to one as the three looks [@correns1900].
"""

from _g1_05 import CODE, PINK, RED, WHITE, petal_flower, punnett, w  # noqa: F401
from bhb.figlib import figure

COLOUR = {("R", "R"): RED, ("W", "W"): WHITE}


@figure("g1-05-incomplete-dominance", size=(w(0.62), 3.25), aspect="equal",
        alt="A Punnett square for a cross of two pink snapdragons. Across the top and down the left side are the two"
            " gametes, C to the R and C to the W, each in half the gametes. The four cells hold, top left a red"
            " flower for C-R C-R, top right and bottom left a pink flower for C-R C-W, and bottom right a white"
            " flower for C-W C-W. A line below reads one red to two pink to one white.")
def incomplete_dominance(c):
    petal_flower(c, 3.9, 7.05, r=0.22, fill=PINK)
    c.text((4.7, 7.0), "x", pos="center", size="footnotesize", color="mutedtext")
    petal_flower(c, 5.5, 7.05, r=0.22, fill=PINK)

    def body(c, cx, cy, i, j):
        a, b = ("R" if i == 0 else "W"), ("R" if j == 0 else "W")
        petal_flower(c, cx, cy + 0.26, r=0.34, fill=COLOUR.get((a, b), PINK))
        c.text((cx, cy - 0.48), f"C^{{{a}}}C^{{{b}}}", pos="center", size="footnotesize", math=True)

    punnett(c, x0=2.9, y0=1.4, cell=2.2, top=[r"C^{R}", r"C^{W}"], side=[r"C^{R}", r"C^{W}"], body=body)
    c.text((4.7, 0.65), "1 red : 2 pink : 1 white", pos="center", size="footnotesize", color="ink")
