"""C1, Chapter 2, fig:supply-need. Oxygen supply grows as the radius, need as its cube; need wins once."""

import numpy as np

from bhb.figlib import WIDE, figure, tint
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY, LIVING, MEMBRANE  # noqa: F401

D = 2.0e-9        # metres squared per second
C = 0.23          # mol per cubic metre at the surface
M = 0.037         # mol per cubic metre per second used up
CROSS = 193.0     # micrometres, where supply meets need


def supply(r_um):
    """Oxygen that reaches the surface, in 10^-12 mol/s, for a cell of radius r_um micrometres."""
    r = r_um * 1e-6
    return 4 * np.pi * D * r * C / 1e-12


def need(r_um):
    """Oxygen the cell uses, in 10^-12 mol/s."""
    r = r_um * 1e-6
    return 4 / 3 * np.pi * r ** 3 * M / 1e-12


@figure("c1-02-supply-need", size=(WIDE, 3.0), aspect="auto",
        alt="Two curves against the radius of the cell. Supply is a straight line from zero. Need starts below "
            "it and bends upwards ever more steeply. They cross at one radius, marked as the largest fed cell. "
            "To the left the area between them is marked enough, to the right hungry.")
def supply_need(c):
    assert abs(supply(100) - 0.58) < 0.01 and abs(need(100) - 0.155) < 0.01
    assert abs(supply(CROSS) - need(CROSS)) < 0.02 and abs(supply(CROSS) - 1.12) < 0.02
    assert abs(supply(300) - 1.73) < 0.02 and abs(need(300) - 4.18) < 0.02
    f = ph.Frame(c, (0, 300), (0, 4.4))
    f.axes(x=r"\mathrm{radius}\ (\mu\mathrm{m})", y=r"\mathrm{oxygen}", yunit=r"10^{-12}\,\mathrm{mol/s}",
           xticks=[0, 100, 200, 300], yticks=[0, 1, 2, 3, 4], grid=True, over=(10, 0.2))
    left = np.linspace(0, CROSS, 40)
    right = np.linspace(CROSS, 300, 40)
    enough = [f(r, supply(r)) for r in left] + [f(r, need(r)) for r in left[::-1]]
    hungry = [f(r, need(r)) for r in right] + [f(r, supply(r)) for r in right[::-1]]
    c.path(enough, color=None, fill=tint(LIVING, 0.82), width=0, layer=0)
    c.path(hungry, color=None, fill=tint(MEMBRANE, 0.8), width=0, layer=0)
    f.curve(supply, 0, 300, color="muted", width=1.3, label=r"\mathrm{supply}", at=0.9, pos="above left")
    f.curve(need, 0, 300, color="ink", width=1.3, label=r"\mathrm{need}", at=0.8, pos="above left")
    c.point(f(CROSS, supply(CROSS)), color=KEY, r=2.2)
    c.label(f(CROSS, supply(CROSS)), "largest fed cell", pos="above left", color=KEY, size="footnotesize", math=False)
    c.text(f(70, 0.95), "enough", pos="center", color=LIVING)
    c.text(f(285, 3.2), "hungry", pos="center", color=MEMBRANE)
    c.point(f(7, 0), color=KEY, r=1.8)
    c.label(f(7, 0), "real cell", pos="below right", color=KEY, size="footnotesize", math=False)
