"""F2, Chapter 11, fig:direction-across-scales. A log ladder of free energy, from one ATP to a day of food."""

import math

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure

# the ladder runs over free energy in joules, log10 from about 4.7 (50 kJ) up to 7 (10 MJ)
Y0, Y1 = 0.5, 3.1
L0, L1 = 4.5, 7.5


def y(v_joule):
    return Y0 + (math.log10(v_joule) - L0) / (L1 - L0) * (Y1 - Y0)


@figure("f2-11-direction-across-scales", size=(w(1), 3.4), aspect="auto",
        alt="A vertical ladder of free energy in joules, climbing by factors of ten from about ten to the fifth up"
            " to about ten to the seventh. Near the bottom, at about 50 kilojoules per mole, a line marked one ATP"
            " spent on one coupled step. In the middle, at about 2800 kilojoules per mole, a line marked one mole of"
            " glucose fully oxidised, with a note that the cell captures about a third as ATP. Near the top, at"
            " about ten megajoules, a line marked a day of food for one adult. An arrow on the right reads: at every"
            " rung a change runs down in free energy.")
def direction_across_scales(c):
    xa = 1.2
    c.arrow((xa, Y0 - 0.1), (xa, Y1 + 0.25), color="ink", width=0.8)
    c.text((xa - 0.1, Y1 + 0.3), "free energy (J)", pos="left", size="footnotesize", color="ink")
    for p in (5, 6, 7):
        yy = y(10 ** p)
        c.segment((xa - 0.08, yy), (xa, yy), color="ink", width=0.7)
        c.label((xa - 0.12, yy), f"10^{{{p}}}", pos="left", size="footnotesize", color="ink", tick=True)
    xr = 4.5
    # one ATP, about 50 kJ/mol
    c.path([(xa, y(5e4)), (xr, y(5e4))], color="ink", width=1.0)
    c.text((xa + 0.15, y(5e4) + 0.15), "one ATP on one coupled step", pos="right", size="footnotesize", color="ink")
    # one glucose, 2800 kJ/mol
    c.path([(xa, y(2.8e6)), (xr, y(2.8e6))], color="ink", width=1.0)
    c.text((xa + 0.15, y(2.8e6) + 0.15), "one mole of glucose oxidised", pos="right", size="footnotesize", color="ink")
    c.text((xa + 0.15, y(2.8e6) - 0.16), "about a third captured as ATP", pos="right",
           size="footnotesize", color="mutedtext")
    # a day of food, 10 MJ
    c.path([(xa, y(1e7)), (xr, y(1e7))], color="ink", width=1.0)
    c.text((xa + 0.15, y(1e7) + 0.15), "a day of food for one adult", pos="right", size="footnotesize", color="ink")
    # the law on the right
    c.arrow((5.0, y(8e6)), (5.0, y(8e4)), color="accent", width=0.9)
    c.text((5.15, y(1e6) + 0.15), "at every rung,", pos="right", size="footnotesize", color="accent")
    c.text((5.15, y(1e6) - 0.1), "free energy falls", pos="right", size="footnotesize", color="accent")
