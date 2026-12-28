"""F2, Chapter 14, fig:titration. A weak acid titrated with a strong base; the half point reads the pKa."""

import math

from _f2_14 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure

KA, KW, ACID = 10 ** -4.76, 1e-14, 0.02          # acetic acid, 0.02 mol/L, and a base of the same strength
WIDE, UNIT = 2.75, 0.19          # inches from the start to the equivalence point, and for one unit of pH


def share(ph):
    """The base that brings the acid to this pH, as a share of the base at the equivalence point (charge balance)."""
    h = 10 ** -ph
    free = h - KW / h
    return (ACID * KA / (KA + h) - free) / (ACID + free)


def at(ph):
    return WIDE * share(ph), UNIT * (ph - 2)


@figure("f2-14-titration", size=(w(0.9), 3.1),
        alt="A titration curve with volume of strong base added on the horizontal axis and pH on the vertical axis,"
            " running from about pH 3 up to about pH 11. The curve rises gently, then steeply through a point marked"
            " the equivalence point near pH 8 to 9, then gently again. A point halfway to the equivalence point is"
            " marked the half point, with a horizontal dashed line from it to the pH axis showing pH equals pKa. A"
            " short note reads at the half point half the acid is split, so pH equals pKa.")
def titration(c):
    c.arrow((0, 0), (4.0, 0), width=0.9)
    c.arrow((0, 0), (0, 2.15), width=0.9)
    c.label((0, 2.17), r"\mathrm{pH}", pos="above")
    for ph in (2, 4, 6, 8, 10, 12):
        c.tick((0, UNIT * (ph - 2)), (1, 0))
        c.text((-0.04, UNIT * (ph - 2)), str(ph), pos="left")
    c.text((2.0, -0.05), "strong base added", pos="below")
    curve = [at(3.24 + 0.02 * i) for i in range(500)]
    c.path([p for p in curve if 0 <= p[0] <= 3.75 and p[1] <= UNIT * 9.35], color="accent", width=1.6)
    half, equal = at(4.76), at(8.38)
    c.path([(0, half[1]), half, (half[0], 0)], color="muted", width=0.9, dash="dashed")
    c.point(half, color="ink", r=2.4)
    c.point(equal, color="ink", r=2.4)
    c.label((0.12, half[1] + 0.16), r"\mathrm{pH}=\mathrm{p}K_\mathrm{a}", pos="above right")
    c.text((half[0] + 0.05, half[1] - 0.03), "half point", pos="below right")
    lines(c, (equal[0] - 0.08, equal[1]), r"equivalence\\point", pos="left")
    c.text((2.0, -0.28), "at the half point half the acid is split, so pH equals p$K_\\mathrm{a}$", pos="below", color="accent")
