"""C1, Chapter 6, fig:potato-setup. The potato osmosis lab: six cups of sugar water from 0 to 0.5 mol/L, each with five potato strips cut to one size, a scale and a ruler. The strips swell in the weak cups and go limp in the strong ones. The only thing that differs between cups is the sugar. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_06 import SOLUTE, WATER, soft, sugar, water


CODE = "C1"

CONCS = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]      # mol/L of sucrose
# One mole of sucrose is 342 g, so 0.1 mol/L in 200 mL weighs 6.8 g. Assert the printed number.
MOLAR_MASS = 342.0
GRAMS_0P1 = 0.1 * 0.200 * MOLAR_MASS
assert round(GRAMS_0P1, 1) == 6.8


def cup(c, x, conc):
    """A cup of sugar water with five strips in it, and above it one strip as it comes out: plump and straight from weak
    sugar, thin and limp from strong."""
    c.polygon([(x - 0.245, 0.98), (x + 0.245, 0.98), (x + 0.22, 0.5), (x - 0.22, 0.5)], fill=tint(WATER, 0.6), color=None)
    for k in range(5):
        c.polygon(soft([(x - 0.17 + 0.08 * k + a, b) for a, b in ((-0.025, 0.52), (0.025, 0.52), (0.025, 0.88), (-0.025, 0.88))],
                       0.015), fill="white", color="muted", width=0.6)
    c.polyline([(x - 0.27, 1.16), (x - 0.22, 0.48), (x + 0.22, 0.48), (x + 0.27, 1.16)], color="ink", width=1.2)
    s = conc / 0.5
    thick, high, bend = 0.17 - 0.07 * s, 0.52 - 0.06 * s, 0.13 * s
    t = np.linspace(0, 1, 9)
    mid = np.stack([x - bend / 2 + bend * np.sin(np.pi * t), 1.34 + high * t], axis=1)
    left = [(p - thick / 2, q) for p, q in mid]
    right = [(p + thick / 2, q) for p, q in mid]
    c.polygon(soft(right + left[::-1], 0.03), fill=tint("light", 0.2), color="ink")
    c.text((x, 0.36), f"{conc:g}", pos="center")


@figure("c1-06-potato-setup", size=(4.77, 2.6),
        alt="Six beakers in a row labelled 0, 0.1, 0.2, 0.3, 0.4 and 0.5 moles per litre of sugar water. Above each beaker a potato strip is drawn, plump over the weak cups on the left and thin over the strong cups on the right. A balance and a ruler stand to the right. A note gives 6.8 grams of sugar in 200 millilitres for the 0.1 mol/L cup.")
def potato_setup(c):
    inches(c, 4.77, 2.6)
    xs = np.linspace(0.3, 3.6, 6)
    for x, conc in zip(xs, CONCS):
        cup(c, x, conc)
    middle = (xs[0] + xs[-1]) / 2
    c.text((middle, 0.12), "sugar water (mol/L)", pos="center", color="muted")
    c.text((middle, 2.36), "cut, weigh, soak, dry, weigh again", pos="center")
    c.text((middle, 2.1), "$0.1$ mol/L $= 6.8$ g in $200$ mL", pos="center", color=SOLUTE)
    # A balance and a ruler stand beside the cups.
    bx = 4.28
    c.rounded_rect(bx - 0.3, 0.52, bx + 0.3, 0.7, 0.04, fill=tint("light", 0.2), color="ink")
    c.segment((bx, 0.7), (bx, 0.84), color="ink", width=1.2)
    c.rounded_rect(bx - 0.25, 0.84, bx + 0.25, 0.9, 0.02, fill=tint("light", 0.2), color="ink")
    c.text((bx, 0.36), "balance", pos="center", color="muted")
    c.rounded_rect(bx - 0.33, 1.34, bx + 0.33, 1.48, 0.02, fill=tint("light", 0.4), color="ink", width=0.9)
    for k in range(1, 14):
        c.segment((bx - 0.33 + 0.66 * k / 14, 1.48), (bx - 0.33 + 0.66 * k / 14, 1.42), color="ink", width=0.6)
    c.text((bx, 1.6), "ruler", pos="center", color="muted")
