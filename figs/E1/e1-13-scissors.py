"""E1, Chapter 13, fig:e1-13-scissors (03-clades-and-sister-groups.md). A group that comes off with one cut is a clade; lizard and
crocodile without the hen need two cuts."""

from _e1_13 import SHADE, animal, caterpillar, say, scissors, w
from bhb.figlib import figure

W, H = w(1), 3.6
NAMES = ["trout", "lungfish", "frog", "mouse", "lizard", "crocodile", "hen"]
SIZES = [0.46, 0.50, 0.32, 0.38, 0.46, 0.46, 0.32]
XS = [0.66 + 0.70 * k for k in range(7)]


def panel(c, y0, letter):
    top, slope = y0 + 1.03, 0.46
    say(c, 0.02, y0 + 1.60, f"({letter})", pos="right")
    nodes = caterpillar(c, XS, top, slope, stem=0.08)
    for x, n, s in zip(XS, NAMES, SIZES, strict=True):
        animal(c, n, x, top + 0.31, s)
        say(c, x, top + 0.15, n)
    return top, slope, nodes


@figure("e1-13-scissors", size=(W, H), aspect="equal",
        alt="Two panels with the same tree of trout, lungfish, frog, mouse, lizard, crocodile and hen. In panel a one "
            "pair of scissors cuts the line below the node of crocodile and hen, and a shaded area holds these two tips: "
            "a clade. In panel b a shaded area holds lizard and crocodile but not hen. Two cut marks are needed to get "
            "this group: one below the node of lizard, crocodile and hen, and one on the line to the hen.")
def scissors_figure(c):
    c.view(0, W, 0, H)
    y0 = 1.86
    c.rounded_rect(XS[5] - 0.295, y0 + 0.845, XS[6] + 0.27, y0 + 1.70, 0.12, color=None, width=0, fill=SHADE)
    top, slope, n = panel(c, y0, "a")
    m = (n[-1][0] - 0.17, n[-1][1] - 0.17 * slope)
    scissors(c, m[0] + 0.02, m[1] - 0.02, 0.36, angle=115, color="accent")
    y0 = 0.02
    c.rounded_rect(XS[4] - 0.31, y0 + 0.92, XS[5] + 0.32, y0 + 1.70, 0.12, color=None, width=0, fill=SHADE)
    top, slope, n = panel(c, y0, "b")
    m = (n[-2][0] - 0.17, n[-2][1] - 0.17 * slope)
    scissors(c, m[0] + 0.02, m[1] - 0.02, 0.36, angle=115, color="accent")
    m = (XS[6] - 0.16, top - 0.16 * slope)
    scissors(c, m[0] + 0.02, m[1] - 0.02, 0.36, angle=115, color="accent")
