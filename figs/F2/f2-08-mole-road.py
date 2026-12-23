"""F2, Chapter 8, fig:mole-road. The road from a mass to a mass: down to moles with the molar mass, across on the mole
ratio, back up to a mass. The straight path across the top is crossed out."""

import numpy as np

from _f2_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

BW, BH = 2.8, 1.1


def box(c, x0, y0, text, fill):
    c.rounded_rect(x0, y0, x0 + BW, y0 + BH, 0.18, color="ink", width=1.0, fill=fill)
    c.text((x0 + BW / 2, y0 + BH / 2), text, pos="center", size="footnotesize")


@figure("f2-08-mole-road", size=(w(0.9), 2.9),
        alt="A road map with four boxes in a U shape. Top left, mass of substance A in grams. An arrow down labelled"
            " divide by the molar mass of A leads to moles of A. An arrow right labelled multiply by the ratio from"
            " the equation leads to moles of B. An arrow up labelled multiply by the molar mass of B leads to the top"
            " right box, mass of substance B in grams. A dashed arrow straight across the top from mass A to mass B is"
            " crossed out, to show you cannot go that way.")
def mole_road(c):
    lx, rx = 0.0, 5.6
    ty, by = 3.0, 0.0
    water = tint("water", 0.35)
    plas = tint("plastid", 0.4)
    box(c, lx, ty, "mass of A (g)", water)
    box(c, lx, by, "moles of A", water)
    box(c, rx, by, "moles of B", plas)
    box(c, rx, ty, "mass of B (g)", plas)
    # down the left: divide by the molar mass of A
    c.arrow((lx + BW / 2, ty - 0.05), (lx + BW / 2, by + BH + 0.05), width=1.0)
    c.label((lx + BW / 2, (ty + by + BH) / 2), r"\div\, M_\mathrm{A}", pos="left", size="footnotesize")
    # across the bottom: the mole ratio from the equation
    c.arrow((lx + BW + 0.05, by + BH / 2), (rx - 0.05, by + BH / 2), width=1.0)
    c.text(((lx + BW + rx) / 2, by + BH / 2 - 0.1), "mole ratio", pos="below", size="footnotesize")
    # up the right: multiply by the molar mass of B
    c.arrow((rx + BW / 2, by + BH + 0.05), (rx + BW / 2, ty - 0.05), width=1.0)
    c.label((rx + BW / 2, (ty + by + BH) / 2), r"\times\, M_\mathrm{B}", pos="right", size="footnotesize")
    # the crossed-out straight path across the top
    ay = ty + BH / 2
    c.arrow((lx + BW + 0.05, ay), (rx - 0.05, ay), color="muted", width=0.9, dash="dashed")
    m = np.array([(lx + BW + rx) / 2, ay])
    for s in (1, -1):
        c.segment(m + np.array([-0.22, -0.22 * s]), m + np.array([0.22, 0.22 * s]), color="energy", width=1.4)
