"""F2, Chapter 3, fig:bonds-across-scales. A ladder of bond energy: how far a bond sits above the heat jiggle decides
whether it holds or breaks."""

import math

from _f2_03 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

SY = 0.92               # units per decade


def Y(v):
    return math.log10(v) * SY


@figure("f2-03-bonds-across-scales", size=(w(1), 3.1), aspect="auto",
        alt="A vertical ladder of bond energy in kilojoules per mole, climbing by factors of ten from about one up to"
            " about one thousand. Near the bottom, at about 2.5, a line marked the jiggle of heat at body warmth. A"
            " little above, at a few to tens, a band marked weak forces, hydrogen bonds. Near the top, at a few"
            " hundred to a thousand, a band marked strong bonds, covalent and ionic, with H-H at 436, Na-Cl at 787"
            " and the triple bond of nitrogen at 945 marked on it. An arrow on the right shows that bonds near the"
            " heat line are made and broken all the time, while bonds far above it hold fast.")
def bonds_across_scales(c):
    y0, y1 = Y(1), Y(1000)
    # the axis, with a tick and a number at each power of ten
    c.arrow((0.0, y0 - 0.08), (0.0, y1 + 0.2), color="ink", width=0.5)
    c.text((0.0, y1 + 0.28), "bond energy (kJ/mol)", pos="above", size="footnotesize", color="mutedtext")
    for v in (1, 10, 100, 1000):
        c.tick((0.0, Y(v)), (1, 0))
        c.label((0.0, Y(v)), str(v), pos="left", size="footnotesize", tick=True)
    # the weak-forces band
    c.region([(0.3, Y(4)), (1.6, Y(4)), (1.6, Y(40)), (0.3, Y(40))], color="ink", k=0.85)
    c.text((0.95, (Y(4) + Y(40)) / 2), "weak forces", pos="center", size="footnotesize", color="mutedtext")
    # the strong-bonds band
    c.region([(0.3, Y(200)), (1.6, Y(200)), (1.6, Y(1000)), (0.3, Y(1000))], color="ink", k=0.72)
    c.text((0.95, Y(150)), "strong bonds:", pos="center", size="footnotesize", color="mutedtext")
    c.text((0.95, Y(115)), "covalent, ionic", pos="center", size="footnotesize", color="mutedtext")
    # named bonds, with a short leader where two values sit close
    named = [(436, 2.30, r"\text{H--H } 436"), (787, 2.58, r"\text{Na--Cl } 787"),
             (945, 2.86, r"\mathrm{N}\equiv\mathrm{N}\ 945")]
    for v, ly, lab in named:
        c.point((0.95, Y(v)), color="ink", r=1.6)
        c.helper((0.95, Y(v)), (1.55, ly))
        c.label((1.6, ly), lab, pos="right", size="footnotesize")
    # the heat line
    c.path([(-0.15, Y(2.5)), (2.9, Y(2.5))], color="accent", width=0.9, dash="dashed")
    c.label((2.9, Y(2.5)), r"\text{heat jiggle, } 2.5", pos="right", size="footnotesize", color="accent")
    # what the height means
    c.arrow((3.5, Y(2.5)), (3.5, Y(900)), color="ink", width=0.7)
    c.text((3.65, Y(60)), "higher = holds faster", pos="right", size="footnotesize", color="mutedtext")
    c.text((3.65, Y(4)), "near the line: made and broken", pos="right", size="footnotesize", color="mutedtext")
