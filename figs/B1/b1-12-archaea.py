"""B1, Chapter 12, fig:b1-12-archaea (section 1). Three archaea and a bacterium at one scale: a micrometre is 0.44 inch."""

from _b1_12 import CODE, bar, oval, rod, say, square_cell, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 1.95
UM = 0.44
COCCUS = tint("signal", 0.62)


@figure("b1-12-archaea", size=(W, H), aspect="equal",
        alt="Four cells at one scale with a bar of 2 micrometres. A thin square with small light bubbles along its edges, from salt. A lumpy ball, from hot rock. "
            "A chain of three short oval cells, from a cow. In grey, for comparison, a rod of Escherichia coli 2.4 micrometres long.")
def archaea(c):
    c.view(0, W, 0, H)
    y, t = 1.22, 0.46
    square_cell(c, 0.78, y, 2.5 * UM, 7, width=1.1)
    say(c, 0.78, t, "from salt")
    ball = sh.blob(0.62 * UM, 0.58 * UM, 0.10, sh.rng("lumpy"), n=40)
    c.spline(ball + (2.03, y), closed=True, fill=COCCUS, color="ink", width=1.1)
    c.polygon(sh.blob(0.34 * UM, 0.26 * UM, 0.2, sh.rng("dna"), n=40) + (2.01, y), fill=tint("dna", 0.62), color=None)
    say(c, 2.03, t, "from hot rock")
    for k in range(3):
        x = 3.20 + (k - 1) * 1.10 * UM
        v = y + (0.02, -0.02, 0.03)[k]
        c.polygon(sh.place(sh.blob(0.56 * UM, 0.36 * UM, 0, n=48, power=2.4), (x, v), (5, -3, 7)[k]), fill=COCCUS, color="ink", width=1.1)
        c.polygon(oval(x, v, 0.30 * UM, 0.16 * UM, angle=(5, -3, 7)[k]), fill=tint("dna", 0.62), color=None)
    say(c, 3.20, t, "from a cow")
    rod(c, 4.56, y, 2.4 * UM, 0.9 * UM, 18, fill=tint("ink", 0.72), width=1.1, dna=True)
    say(c, 4.56, t, "a bacterium")
    bar(c, 0.78, 0.24, 2 * UM, "2 µm")
