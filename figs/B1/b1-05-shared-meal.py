"""B1, Chapter 5, fig:b1-05-shared-meal (section 5). The ethanol eater by itself, and with the methane maker beside it."""

from _b1_05 import GREY, PALE, line, pair, rod, say, w
from bhb.figlib import figure

W, H = w(1), 3.5
PANELS = 2
PILE = ((2.30, 0.24), (2.46, 0.10), (2.30, -0.06), (2.50, -0.14), (2.66, 0.02), (2.64, 0.22), (2.82, 0.14), (2.84, -0.08), (2.66, -0.24), (2.36, -0.26), (2.98, 0.02), (2.48, 0.34),
        (2.84, 0.32), (2.86, -0.26), (3.02, -0.16), (3.02, 0.20))
FEW = ((2.26, 0.12), (2.44, -0.03), (2.70, 0.08), (2.60, -0.16))


def eater(c):
    """The rod that takes ethanol apart, with ethanol at the left and acetate below."""
    c.view(-0.02, 5.27, -0.76, 0.76)
    c.polygon(rod(1.58, 0, 1.02, 0.56), fill=GREY, color="ink", width=1.1)
    say(c, 0.04, 0, "ethanol", pos="right")
    c.arrow((0.66, 0), (1.03, 0), width=1.4)
    c.arrow((1.58, -0.32), (1.58, -0.54), width=1.4)
    say(c, 1.58, -0.66, "acetate")


@figure("b1-05-shared-meal", size=(W, H), aspect="equal", panels=PANELS, cols=1,
        alt="Two panels. In panel a, a grey rod takes in ethanol and gives off acetate, and many pairs of dots, the hydrogen, crowd around its right end. A cross "
            "lies on the arrow of ethanol. In panel b the same rod has a longer and thinner rod beside it. A few pairs of dots cross the gap. Carbon dioxide goes "
            "into the thin rod, and methane comes out.")
def meal(a, b):
    eater(a)
    for u in (-0.09, 0.09):
        line(a, (0.83 - 0.09, u), (0.83 + 0.09, -u), color="accent", width=2.0)
    for x, y in PILE:
        pair(a, x, y)
    say(a, 3.24, 0.02, "hydrogen piles up", pos="right")
    a.caption = "without a partner"
    eater(b)
    c = b
    c.polygon(rod(3.66, 0, 1.36, 0.36), fill=PALE, color="ink", width=1.1)
    for x, y in FEW:
        pair(c, x, y)
    c.arrow((2.24, -0.32), (2.84, -0.32), width=1.4)
    say(c, 2.54, -0.50, "hydrogen")
    c.arrow((3.66, 0.48), (3.66, 0.22), width=1.4)
    say(c, 3.66, 0.62, "carbon dioxide")
    c.arrow((4.38, 0), (4.66, 0), width=1.4)
    say(c, 4.70, 0, "methane", pos="right")
    b.caption = "with a partner"
