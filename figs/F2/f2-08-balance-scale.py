"""F2, Chapter 8, fig:balance-scale. Balancing as a pair of scales: one of each tilts, whole units on both pans bring
the two sides level."""

import numpy as np

from _f2_08 import CODE, w
from bhb.figlib import figure, tint

CH4, O2, CO2, H2O = (f"$\\mathrm{{{x}}}$" for x in ("CH_4", "O_2", "CO_2", "H_2O"))
ARM, BOX = 1.25, 0.44


def scale(c, y, left, right, tilt, words):
    """A scale on the floor y, in inches: a plate on each end of the beam, and on the plate one box for each unit."""
    top = np.array([0.0, y + 0.5])
    a = np.radians(tilt)
    for side, units in ((-1, left), (1, right)):
        x, h = top + side * ARM * np.array([np.cos(a), -np.sin(a)])
        c.segment((x, h), (x, h + 0.13), width=1.2)
        c.segment((x - 0.7, h + 0.13), (x + 0.7, h + 0.13), width=1.8)
        for i, unit in enumerate(units):
            u = x + (i - (len(units) - 1) / 2) * (BOX + 0.02)
            c.rounded_rect(u - BOX / 2, h + 0.145, u + BOX / 2, h + 0.42, 0.03, width=0.8,
                           fill=tint("water" if unit in (O2, H2O) else "energy", 0.7))
            c.text((u, h + 0.28), unit)
    d = ARM * np.array([np.cos(a), -np.sin(a)])
    c.segment(top - d, top + d, width=2.0)
    c.polygon([(-0.22, y), (0.22, y), (0.03, y + 0.5), (-0.03, y + 0.5)], fill=tint("ink", 0.8), width=0.9)
    c.circle(top, 0.045, width=0.9, fill="white")
    c.text((0, y - 0.06), words, pos="below")


@figure("f2-08-balance-scale", size=(w(0.85), 3.0),
        alt="Two balance scales, one above the other. The top scale is tilted: on its left pan is one methane unit"
            " and one oxygen unit, on its right pan one carbon dioxide and one water, and a note says the oxygen and"
            " hydrogen do not match. The bottom scale is level: on its left pan one methane and two oxygen, on its"
            " right pan one carbon dioxide and two water, and a note says one carbon, four hydrogen and four oxygen on"
            " each side.")
def balance_scale(c):
    scale(c, 1.55, [CH4, O2], [CO2, H2O], 7, "one of each: the oxygen and hydrogen do not match")
    scale(c, 0, [CH4, O2, O2], [CO2, H2O, H2O], 0, "1 C, 4 H and 4 O on each side")
