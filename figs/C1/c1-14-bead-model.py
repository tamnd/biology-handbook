"""C1, Chapter 14, fig:bead-model. The lab bead model: a coin toss picks one member of each pair for the gamete.

Our own schematic drawing, not to scale. The lab uses red beads and blue beads as a physical model, red for the
mother's chromosome and blue for the father's (the lab's own colours, not the blue and green the chapter draws
chromosomes in). The coin sets which member of each pair joins the gamete, and the swap makes a part-coloured string.
"""

from _c1_kit import inches
from bhb.figlib import figure
from _c1_14 import CODE, pale, w  # noqa: F401

ALT = ("Three bead strings in pairs, a long red and long blue, a medium pair and a short pair, laid in a row. A coin"
       " beside each pair shows heads or tails. Above, the three members chosen by the coins form one gamete, with one"
       " string drawn part red and part blue to show a swap.")

RED, BLUE = "#BE123C", "#1D4ED8"      # the lab's bead colours: red the mother's, blue the father's
STEP = 0.38


def string(c, x, y0, n, color, swap_to=None, swap_at=None):
    """A bead string of n beads from y0 upward. With swap_to the beads from swap_at up take the other colour."""
    for i in range(n):
        col = swap_to if (swap_at is not None and i >= swap_at) else color
        c.circle((x, y0 + i * STEP), 0.16, fill=pale(col, 0.35), color=col, width=1.0)


@figure("c1-14-bead-model", size=(w(0.85), 2.9), alt=ALT)
def bead_model(c):
    inches(c, w(0.85), 2.9)

    def string(x, y, colors):
        c.segment((x, y - 0.05), (x, y + 0.13 * (len(colors) - 1) + 0.05), color="ink", width=0.8)
        for i, col in enumerate(colors):
            c.circle((x, y + 0.13 * i), 0.06, fill=pale(col, 0.35), color=col, width=1.0)
    y = 0.42
    for x, n, face, u in ((0.42, 6, "H", 1.65), (1.87, 4, "T", 2.19), (3.32, 3, "H", 2.73)):
        string(x, y, [RED] * n)
        string(x + 0.24, y, [BLUE] * n)
        c.circle((x + 0.66, y + 0.18), 0.16, color="ink", width=1.1)
        c.label((x + 0.66, y + 0.18), face, pos="center")
        q = x if face == "H" else x + 0.24
        c.arrow((q, y + 0.13 * n + 0.02), (u, 1.68))
    string(1.65, 1.8, [BLUE] * 2 + [RED] * 4)
    string(2.19, 1.8, [BLUE] * 4)
    string(2.73, 1.8, [RED] * 3)
    c.text((1.45, 2.1), "one gamete", pos="left")
    c.text((2.18, 0.12), "heads: red to top, tails: blue to top", pos="center")
