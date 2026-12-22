"""C1, Chapter 6, fig:potato-setup. The potato osmosis lab: six cups of sugar water from 0 to 0.5 mol/L, each with five potato strips cut to one size, a scale and a ruler. The strips swell in the weak cups and go limp in the strong ones. The only thing that differs between cups is the sugar. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import SOLUTE, WATER

CODE = "C1"

CONCS = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]      # mol/L of sucrose
# One mole of sucrose is 342 g, so 0.1 mol/L in 200 mL weighs 6.8 g. Assert the printed number.
MOLAR_MASS = 342.0
GRAMS_0P1 = 0.1 * 0.200 * MOLAR_MASS
assert round(GRAMS_0P1, 1) == 6.8


def cup(c, x, conc):
    """A beaker of sugar water with a potato strip above it. Weaker sugar: a plumper strip."""
    c.polyline([(x - 0.9, 1.4), (x - 0.7, -0.6), (x + 0.7, -0.6), (x + 0.9, 1.4)],
               color="ink", width=1.2)
    c.polygon([(x - 0.78, 0.6), (x + 0.78, 0.6), (x + 0.72, -0.55), (x - 0.72, -0.55)],
              fill=tint(WATER, 0.6), color=None)
    plump = 0.46 - 0.10 * (conc / 0.5)     # swollen when weak, thin when strong
    h = 1.9 - 0.5 * (conc / 0.5)
    c.rounded_rect(x - plump, 2.1, x + plump, 2.1 + h, 0.12,
                   fill=tint("light", 0.2), color="ink")
    c.text((x, -1.1), f"{conc:g}", pos="center")


@figure("c1-06-potato-setup", size=(4.77, 2.7),
        alt="Six beakers in a row labelled 0, 0.1, 0.2, 0.3, 0.4 and 0.5 moles per litre of sugar water. Above each beaker a potato strip is drawn, plump over the weak cups on the left and thin over the strong cups on the right. A balance and a ruler stand to the right. A note gives 6.8 grams of sugar in 200 millilitres for the 0.1 mol/L cup.")
def potato_setup(c):
    xs = np.linspace(-9.5, 5.5, 6)
    for x, conc in zip(xs, CONCS):
        cup(c, x, conc)
    c.text((-2.0, -1.8), "sugar water (mol/L)", pos="center", color="muted")
    c.text((xs[1], 4.5), "$0.1$ mol/L $= 6.8$ g in $200$ mL", pos="center", color=SOLUTE)

    # A balance and a ruler stand beside the cups.
    bx = 9.0
    c.rounded_rect(bx - 1.3, -0.7, bx + 1.3, 0.1, 0.15, fill=tint("light", 0.2), color="ink")
    c.segment((bx, 0.1), (bx, 0.9), color="ink", width=1.2)
    c.rounded_rect(bx - 1.0, 0.9, bx + 1.0, 1.2, 0.08, fill=tint("light", 0.2), color="ink")
    c.text((bx, -1.3), "balance", pos="center", color="muted")
    c.segment((bx - 1.2, 2.0), (bx + 1.2, 2.0), color="ink", width=1.4)
    for t in np.linspace(-1.2, 1.2, 9):
        c.segment((bx + t, 2.0), (bx + t, 2.2), color="ink", width=0.7)
    c.text((bx, 2.6), "ruler", pos="center", color="muted")

    # The steps of the lab.
    c.text((-2.0, 5.4), "cut, weigh, soak, dry, weigh again", pos="center", color="muted")
