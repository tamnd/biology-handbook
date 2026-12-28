"""F2, Chapter 9, fig:gas-laws. The three ties inside the one ideal gas law, in three small panels: Boyle (p against
V), Charles (V against T) and Avogadro (equal volumes, equal numbers)."""

import numpy as np

from _f2_09 import CODE, molecule, spread, w
from _f2_kit import lines
from bhb.figlib import figure


def axes(c, x, across, up):
    c.arrow((x, 0), (x + 1.35, 0), width=0.9)
    c.arrow((x, 0), (x, 1.35), width=0.9)
    c.text((x + 1.3, -0.04), across, pos="below")
    c.text((x - 0.04, 1.3), up, pos="left")


@figure("f2-09-gas-laws", size=(w(0.95), 2.2),
        alt="Three small panels showing the ties inside the ideal gas law. The first, pressure against volume at"
            " fixed temperature, a curve that falls: double the pressure and the volume halves. The second, volume"
            " against temperature in kelvin at fixed pressure, a straight line through the origin. The third, two"
            " boxes of equal size at the same pressure and temperature, each holding the same number of dots though"
            " the dots are of different kinds. Each panel is labelled with the quantity held fixed.")
def gas_laws(c):
    # Boyle: twice the pressure, half the volume
    axes(c, 0, "$V$", "$p$")
    k = 0.32
    for v in (0.4, 0.8):
        c.helper((v, 0), (v, k / v))
        c.helper((0, k / v), (v, k / v))
    c.curve([(v, k / v) for v in np.linspace(0.27, 1.25, 80)], width=1.4)
    for v in (0.4, 0.8):
        c.point((v, k / v), r=1.8)
    lines(c, (0.65, -0.32), r"$T$ fixed\\(Boyle)", pos="below")
    # Charles: a straight line through the origin
    axes(c, 1.85, "$T$", "$V$")
    c.curve([(1.85, 0), (3.05, 1.15)], width=1.4)
    lines(c, (2.5, -0.32), r"$p$ fixed\\(Charles)", pos="below")
    # Avogadro: two equal boxes with equal numbers of different dots
    for x, kind in ((3.62, False), (4.27, True)):
        c.rounded_rect(x, 0, x + 0.55, 0.95, 0.04, width=1.0)
        for p in spread((x + 0.09, 0.09, x + 0.46, 0.86), 9, seed=6):
            molecule(c, p, 0.05, oxygen=kind)
    c.text((4.22, 1.02), "same $p$, $V$, $T$", pos="above")
    lines(c, (4.22, -0.32), r"equal numbers\\(Avogadro)", pos="below")
