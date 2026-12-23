"""G1, Chapter 6, fig:dominant-epistasis. Summer squash. Gene W in its dominant form makes a blocker that switches

the colour step off, so any plant with a W is white. Only a w w plant runs the colour step, and there gene Y sets
yellow (Y_) or green (y y). The dihybrid cross W w Y y by W w Y y splits twelve white to three yellow to one green.
"""

from _g1_06 import CODE, GREEN, WHITE, YELLOW, blob, combine, square, w  # noqa: F401
from bhb.figlib import figure

_GAMETES = ["WY", "Wy", "wY", "wy"]


@figure("g1-06-dominant-epistasis", size=(w(1), 3.4), aspect="equal",
        alt="On the left, a pathway: gene W in its dominant form makes a blocker that switches the colour step off;"
            " below it the colour step, run when the plant is w w, with gene Y setting yellow or green. A note says any"
            " W makes the fruit white. On the right, a four by four Punnett square for W w Y y crossed with W w Y y,"
            " the sixteen cells labelled with their genotypes. The nine cells with W and Y and the three cells that are"
            " W with y y are all filled white and marked white, twelve in all; the three cells that are w w with Y are"
            " filled yellow and marked yellow; the one w w y y cell is filled green and marked green. Below, the counts"
            " read twelve white to three yellow to one green.")
def dominant_epistasis(c):
    # left: the colour step, with gene W's blocker crossing it out
    xs = [0.5, 2.5]
    y = 1.7
    blob(c, xs[0], y, r=0.26, fill="white", label=["colourless"])
    blob(c, xs[1], y, r=0.26, fill=YELLOW, label=["yellow or", "green"])
    c.arrow((xs[0] + 0.32, y), (xs[1] - 0.32, y), color="muted", width=1.0)
    xm = (xs[0] + xs[1]) / 2
    c.text((xm, y + 0.42), "gene Y", pos="center", size="footnotesize", color="mutedtext")
    c.text((xm, y + 0.18), "$Y\\_$ yellow, $yy$ green", pos="center", size="footnotesize", color="mutedtext",
           math=True)
    # the blocker from gene W, a down arrow ending in a cross on the step
    c.text((xm, y + 1.25), "gene W: blocker", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((xm, y + 1.05), (xm, y + 0.16), color="accent", width=1.0)
    c.segment((xm - 0.12, y - 0.12), (xm + 0.12, y + 0.12), color="accent", width=1.2)
    c.segment((xm - 0.12, y + 0.12), (xm + 0.12, y - 0.12), color="accent", width=1.2)
    c.text((xm, 0.2), "any $W$: white", pos="center", size="footnotesize", color="mutedtext", math=True)

    # right: the square
    contents, fills = [], {}
    for i, side in enumerate(_GAMETES):
        row = []
        for j, top in enumerate(_GAMETES):
            g = combine(top, side)
            row.append(g)
            if "W" in g[:2]:
                fills[(i, j)] = WHITE
            elif "Y" in g[2:]:
                fills[(i, j)] = YELLOW
            else:
                fills[(i, j)] = GREEN
        contents.append(row)
    labels = [" ".join(gm) for gm in _GAMETES]
    square(c, x0=3.9, ytop=3.3, cell=0.58, top=labels, side=labels, contents=contents, fills=fills)
    c.text((5.1, 0.4), "12 white : 3 yellow : 1 green", pos="center", size="footnotesize", color="mutedtext")
