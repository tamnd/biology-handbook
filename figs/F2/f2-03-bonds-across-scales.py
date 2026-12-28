"""F2, Chapter 3, fig:bonds-across-scales. A ladder of bond energy: how far a bond sits above the heat jiggle decides
whether it holds or breaks."""

import math

from _f2_03 import w
from _f2_kit import lines
from bhb.figlib import figure

SY = 0.78               # inches per decade


def Y(v):
    return math.log10(v) * SY


@figure("f2-03-bonds-across-scales", size=(w(1), 3.0),
        alt="A vertical ladder of bond energy in kilojoules per mole, climbing by factors of ten from about one up to"
            " about one thousand. Near the bottom, at about 2.5, a line marked the jiggle of heat at body warmth. A"
            " little above, at a few to tens, a band marked weak forces, hydrogen bonds. Near the top, at a few"
            " hundred to a thousand, a band marked strong bonds, covalent and ionic, with H-H at 436, Na-Cl at 787"
            " and the triple bond of nitrogen at 945 marked on it. An arrow on the right shows that bonds near the"
            " heat line are made and broken all the time, while bonds far above it hold fast.")
def bonds_across_scales(c):
    # the axis, with a tick and a number at each power of ten
    c.arrow((0.0, Y(1) - 0.08), (0.0, Y(1000) + 0.2), color="ink", width=0.6)
    c.text((-0.3, Y(1000) + 0.22), "bond energy (kJ/mol)", pos="above right", gap=0)
    for v in (1, 10, 100, 1000):
        c.tick((0.0, Y(v)), (1, 0))
        c.label((-0.03, Y(v)), str(v), pos="left", tick=True)
    # the two bands
    for a, b, k in ((4, 40, 0.85), (200, 1000, 0.72)):
        c.region([(0.3, Y(a)), (1.6, Y(a)), (1.6, Y(b)), (0.3, Y(b))], color="ink", k=k)
    c.text((0.95, (Y(4) + Y(40)) / 2), "weak forces")
    lines(c, (0.95, Y(200) - 0.03), r"strong bonds:\\covalent, ionic", pos="below")
    # named bonds, with a short leader where two values sit close
    named = [(436, Y(436) - 0.1, r"\text{H--H } 436"), (787, Y(787) - 0.05, r"\text{Na--Cl } 787"),
             (945, Y(945) + 0.08, r"\mathrm{N}\equiv\mathrm{N}\ 945")]
    for v, ly, lab in named:
        c.point((1.35, Y(v)), color="ink", r=1.7)
        c.segment((1.35, Y(v)), (1.72, ly), color="muted", width=0.5)
        c.label((1.73, ly), lab, pos="right")
    # the heat line
    c.segment((0.0, Y(2.5)), (2.6, Y(2.5)), color="accent", width=1.0, dash="dashed")
    c.label((2.63, Y(2.5)), r"\text{heat jiggle, } 2.5", pos="right", color="accent")
    # what the height means
    c.arrow((3.2, Y(4)), (3.2, Y(900)), color="ink", width=0.8)
    c.text((3.28, Y(300)), "higher = holds faster", pos="right")
    lines(c, (3.28, Y(9)), r"near the line:\\made and broken", pos="right", align="left")
