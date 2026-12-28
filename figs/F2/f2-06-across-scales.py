"""F2, Chapter 6, fig:across-scales. Five rising steps, from one hydrogen bond to the whole planet, each the same net
of water seen at a larger size."""

import math

from _f2_06 import CODE, OIL, WATER, shell, w, water_molecule
from _f2_kit import stairs
from bhb.figlib import figure, tint


def one_bond(c):
    a = water_molecule(c, (-0.27, 0.05), r=0.085, angle=-52)
    water_molecule(c, (0.25, 0.05), r=0.085, angle=0)
    c.segment((a[0][0] + 0.06, 0.05), (0.15, 0.05), color="accent", width=1.4, dash="dotted")


def net(c):
    u, v = (0.29, 0.21), (-0.29, 0.21)
    for p, angle in ((u, 60), (v, 120), ((-u[0], -u[1]), 88), ((-v[0], -v[1]), 92)):
        c.segment((0, 0), p, color="accent", width=1.4, dash="dotted")
        water_molecule(c, p, r=0.06, angle=angle)
    water_molecule(c, (0, 0), r=0.06, angle=90)


def cell(c):
    c.circle((0, 0), 0.37, color=OIL, width=1.0, fill=tint(WATER, 0.8))
    c.circle((0, 0), 0.34, color=OIL, width=1.0)
    c.circle((0.12, 0.13), 0.12, color=OIL, width=0.8, fill=tint("dna", 0.6))
    for x, y in ((-0.17, 0.1), (0.13, -0.17), (-0.1, -0.17)):
        c.circle((x, y), 0.03, color=None, fill="signal")
        for k in range(6):
            a = math.radians(60 * k)
            c.circle((x + 0.065 * math.cos(a), y + 0.065 * math.sin(a)), 0.017, color=None, fill=tint(WATER, 0.1))


def pond(c):
    c.path([(-0.45, 0.2), (-0.36, -0.1), (-0.18, -0.26), (0.18, -0.26), (0.36, -0.1), (0.45, 0.2)], color="muted",
           width=1.0, fill=tint(WATER, 0.6))
    c.polygon([(-0.45, 0.2), (0.45, 0.2), (0.42, 0.09), (-0.42, 0.09)], color=WATER, width=0.7, fill=tint(WATER, 0.92))


def earth(c):
    c.circle((0, 0), 0.38, color=WATER, width=1.0, fill=tint(WATER, 0.5))
    for land in (((-0.2, 0.12), (-0.05, 0.13), (0.06, 0.08), (0.15, -0.03), (0.07, -0.06), (0.05, -0.18), (-0.03, -0.27),
                  (-0.08, -0.12), (-0.1, -0.03), (-0.22, 0.0)),
                 ((-0.15, 0.17), (-0.1, 0.27), (0.04, 0.33), (0.2, 0.25), (0.31, 0.12), (0.2, 0.06), (0.1, 0.12),
                  (0.0, 0.18))):
        c.spline(land, closed=True, color=OIL, width=0.6, fill=tint(OIL, 0.35))


STEPS = [
    (one_bond, 0.18, r"two\\molecules", r"one\\bond"),
    (net, 0.33, "the net", r"four bonds\\each"),
    (cell, 0.37, "a cell", r"ions and\\membranes"),
    (pond, 0.25, "a pond", r"floating ice,\\life below"),
    (earth, 0.38, "the planet", r"oceans steady\\the climate"),
]


@figure("f2-06-across-scales", size=(w(1), 3.0),
        alt="A ladder of five steps rising in size from left to right. Step one, two water molecules joined by one"
            " hydrogen bond. Step two, one molecule bonded to four neighbours in the shifting net. Step three, a"
            " single cell, mostly water, holding its ions each in a shell and its oily parts gathered into membranes."
            " Step four, a pond with a lid of floating ice and liquid water below. Step five, the Earth seen from"
            " space, its oceans steadying the climate. An arrow along the bottom reads: the same hydrogen bond at"
            " every scale.")
def across_scales(c):
    stairs(c, STEPS, "the same hydrogen bond at every scale")
