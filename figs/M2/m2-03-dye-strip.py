"""M2, Chapter 3, fig:m2-03-dye-strip. One round of succinate dehydrogenase, with the dye that takes the electrons."""

from _m2_03 import ACID, RED, Mol, blob, diamond, dye, inch
from bhb.figlib import figure

PANELS = 4
X = 1.20


def enzyme(c, full):
    inch(c)
    c.path([(0.0, 0.0), (2.40, 1.62)], color=None)
    blob(c, X, 0.42, w=1.30, h=0.84)
    diamond(c, (X, 0.42), full=full, r=0.10, word="below")


def acid(c, y, double=False, red=True, x=X):
    """Succinate, or fumarate with double=True: its two middle carbons stand at x - 0.14 and x + 0.14."""
    a = 0.145
    spec = f"C2 {x - a},{y}; C3 {x + a},{y}; C1:-OOC {x - a - 0.27},{y + 0.10}; C4:COO- {x + a + 0.27},{y + 0.10}"
    ways = "C1-C2 C3-C4 " + ("C2=C3" if double else "C2-C3")
    if double:
        spec += f"; H2:H {x - a},{y + 0.27}; H3:H {x + a},{y - 0.27}"
        ways += " C2-H2 C3-H3"
    else:
        spec += f"; H2:H {x - a},{y + 0.27}; H3:H {x + a},{y + 0.27}; H4:H {x - a},{y - 0.25}; H5:H {x + a},{y - 0.25}"
        ways += " C2-H2 C3-H3 C2-H4 C3-H5"
    return Mol(c, (0, 0), spec, rings=ways, b=1.0, base=ACID, tone=RED, hi="H4 H5 C2-H4 C3-H5")


def pair(c):
    for x in (X - 0.13, X + 0.13):
        c.label((x, 0.60), r"\smash{\mathrm{H}}\vphantom{H}", pos="center", color=RED)


@figure("m2-03-dye-strip", size=(5.29, 3.6), panels=PANELS, cols=2, share=True,
        alt="Four panels, each with a plum enzyme that holds a diamond, the FAD. One: succinate with two red hydrogens lies"
            " next to an open diamond. Two: the hydrogens are on the diamond, now full, and the chain has a double bond."
            " Three: fumarate has left. Four: a dye has turned from blue to colourless, and the diamond is open again.")
def draw(one, two, three, four):
    enzyme(one, False)
    acid(one, 1.14)
    one.text((X, 1.55), "succinate", pos="above", color=ACID, gap=0)
    one.caption = "succinate sits down"

    enzyme(two, True)
    pair(two)
    acid(two, 1.18, double=True)
    two.text((X, 1.55), "fumarate", pos="above", color=ACID, gap=0)
    two.caption = "FAD takes them"

    enzyme(three, True)
    pair(three)
    acid(three, 1.27, double=True, x=0.95)
    three.arrow((1.78, 1.08), (2.08, 1.42), color="muted", width=1.1)
    three.caption = "fumarate leaves"

    enzyme(four, False)
    dye(four, (0.42, 1.25))
    dye(four, (1.98, 1.25), full=True)
    four.spline([(0.55, 1.10), (0.85, 0.86), (X, 0.78), (1.55, 0.86), (1.85, 1.10)], color="ink", width=1.1, arrow="->")
    four.text((0.42, 1.38), "blue", pos="above", gap=0)
    four.text((1.98, 1.38), "colourless", pos="above", gap=0)
    four.caption = "the dye takes the electrons"
