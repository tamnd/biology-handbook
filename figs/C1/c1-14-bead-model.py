"""C1, Chapter 14, fig:bead-model. The lab bead model: a coin toss picks one member of each pair for the gamete.

Our own schematic drawing, not to scale. The lab uses red beads and blue beads as a physical model, red for the
mother's chromosome and blue for the father's (the lab's own colours, not the blue and teal the chapter draws
chromosomes in). The coin sets which member of each pair joins the gamete, and the swap makes a part-coloured string.
"""

from _c1_14 import CODE, pale, w  # noqa: F401
from bhb.figlib import figure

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


def coin(c, x, y, face):
    c.circle((x, y), 0.4, color="ink", width=1.2)
    c.label((x, y), face, pos="center")


@figure("c1-14-bead-model", size=(w(0.85), 3.4), alt=ALT)
def bead_model(c):
    # Three pairs laid in a row, each a red string and a blue string, with a coin beside it.
    for x, n, face in [(1.5, 6, "H"), (5.0, 4, "T"), (8.5, 3, "H")]:
        string(c, x, 0.3, n, RED)
        string(c, x + 0.7, 0.3, n, BLUE)
        coin(c, x + 1.9, 1.1, face)

    # The gamete above: the member each coin chose. Heads picks red, tails picks blue. The long one carries a swap,
    # so it is red at the top (the coin said heads) with a short blue piece at the bottom.
    for i in range(6):
        col = BLUE if i < 2 else RED
        c.circle((5.0, 5.0 + i * STEP), 0.16, fill=pale(col, 0.35), color=col, width=1.0)
    string(c, 6.2, 5.0, 4, BLUE)
    string(c, 7.4, 5.0, 3, RED)
    c.text((6.2, 8.3), "one gamete", pos="above")

    c.arrow((1.85, 2.9), (5.0, 4.6))
    c.arrow((5.35, 2.1), (6.2, 4.6))
    c.arrow((8.85, 1.7), (7.4, 4.6))

    c.text((6.0, -0.7), "heads: red to top, tails: blue to top", pos="below")
