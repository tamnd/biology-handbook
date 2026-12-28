"""F2, Chapter 11, fig:ice-melting. The free energy change of melting ice against temperature."""

from _f2_11 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure, tint

KELVIN = 0.075            # inches for a kelvin; the line falls 22 J/mol for each


@figure("f2-11-ice-melting", size=(w(0.8), 3.0),
        alt="A graph with temperature in kelvin along the bottom and the free energy change of melting, delta G, up"
            " the side, with a horizontal line at delta G equals zero. A straight line slopes downward from upper"
            " left to lower right, crossing the zero line at 273 kelvin. To the left of 273, where delta G is"
            " positive, the region is marked ice is stable, melting does not run. To the right, where delta G is"
            " negative, the region is marked water is stable, ice melts. The crossing point at 273 kelvin is marked"
            " the melting point, delta G equals zero.")
def ice_melting(c):
    left, right, top = -24 * KELVIN, 24 * KELVIN, 1.1
    c.polygon([(left, -top), (0, -top), (0, top), (left, top)], fill=tint("water", 0.72), color=None)
    c.polygon([(0, -top), (right, -top), (right, top), (0, top)], fill=tint("water", 0.9), color=None)
    c.arrow((left, -top), (left, top + 0.18), width=0.9)
    c.text((left, top + 0.21), r"$\Delta G$ of melting", pos="above")
    c.arrow((left, 0), (right + 0.2, 0), width=0.9)
    c.text((left - 0.04, 0), "0", pos="left")
    lines(c, (right + 0.02, -0.05), r"temperature\\(K)", pos="below left", align="right")
    c.curve([(-22 * KELVIN, 0.92), (22 * KELVIN, -0.92)])
    c.path([(0, 0), (0, -top - 0.05)], width=0.8, dash="dashed")
    c.point((0, 0), color="ink", r=2.4)
    lines(c, (left / 2 - 0.05, -0.55), r"ice is stable:\\it does not melt")
    lines(c, (right / 2 + 0.05, 0.62), r"water is stable:\\ice melts")
    c.text((0, -top - 0.07), r"273 K, the melting point: $\Delta G = 0$", pos="below")
