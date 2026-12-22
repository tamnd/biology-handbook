"""C1, Chapter 5, fig:bilayer-cross. The lipid bilayer in cross section, drawn to scale. One unit is one nanometre.

The lipids are spaced by the area per lipid of a model phospholipid (POPC, 0.643 nm^2, kucerka2011), so the spacing
is honest: the side of a square of that area is sqrt(0.643) = 0.80 nm. The whole bilayer is 3.91 nm thick (kucerka2011);
the tails are drawn to span 3.0 nm, about the dry oily core of this membrane. The head radius is a choice of the
drawing, small enough that the oily core reads at about 3 nm.
"""

import numpy as np

from bhb.figlib import figure

from _c1_05 import CODE, TAIL, WATER, bilayer, water_marks  # noqa: F401

W = 4.5  # about 0.85 of the text block


@figure("c1-05-bilayer-cross", size=(W, 2.7),
        alt="A lipid bilayer cut through and seen edge on. Two rows of lipids face each other tail to tail. The heads "
            "make a line on the top and the bottom with water marks beyond them. The tails fill a dry middle layer. A "
            "bracket marks the whole sheet as 3.91 nanometres, and a second bracket marks the oily core at about three "
            "nanometres.")
def bilayer_cross(c):
    spacing = np.sqrt(0.643)                  # the side of a square of area 0.643 nm^2
    assert round(spacing ** 2, 3) == 0.643
    half = 1.955                              # half the bilayer thickness, so the whole is 3.91 nm
    total = 2 * half
    assert round(total, 2) == 3.91
    tail_len = 1.5                            # the tails span 3.0 nm, the oily core
    core = 2 * tail_len
    assert round(core, 1) == 3.0
    x0, x1 = -3.2, 3.2
    xs, (ytop, ybot) = bilayer(c, x0, x1, 0.0, spacing, half, head_r=0.22, tail_len=tail_len, width=1.1)
    # water as small rings above and below the two head lines
    rng = np.random.default_rng(5)
    above = [(x, half + 0.4 + 0.5 * rng.random()) for x in xs[::2]]
    below = [(x, -half - 0.4 - 0.5 * rng.random()) for x in xs[::2]]
    water_marks(c, above + below)
    c.text((0, half + 1.3), "water", pos="above", color=WATER)
    c.text((0, -half - 1.3), "water", pos="below", color=WATER)
    # the whole thickness on the right, in ink
    xr = x1 + 0.5
    c.brace((xr, half), (xr, -half), r"3.91\ \mathrm{nm}")
    # the dry oily core on the left, the key thing, in the accent
    xl = x0 - 0.5
    c.brace((xl, -tail_len), (xl, tail_len), r"\approx 3\ \mathrm{nm}", color="accent")
