"""F2, Chapter 7, fig:opening-plate. A glass of oral rehydration drink and the counts it holds.

The drink is the reduced-osmolarity oral rehydration solution of the WHO (whoors2006): sodium and glucose each near
75 mmol per litre. A glass of 200 mL then holds about 0.015 mol of sodium ions and about 0.015 mol of glucose, and
about 11 mol of water. The point of the plate: the numbers of particles are far too large to count, yet the mass of
each is easy to weigh.
"""

from _f2_07 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure, tint

import numpy as np

ROWS = [
    ("water", "about 11 mol", "about $7\\times10^{24}$ molecules", "water"),
    ("glucose", "about 0.015 mol", "about $9\\times10^{21}$ molecules", "energy"),
    ("sodium ions", "about 0.015 mol", "about $9\\times10^{21}$ ions", "signal"),
]


@figure("f2-07-opening-plate", size=(w(1), 2.4),
        alt="On the left, a drinking glass holds a pale solution, labelled oral rehydration drink, 200 millilitres."
            " On the right, three stacked rows name what the glass holds: water, about 11 moles, about 7 times ten to"
            " the 24 molecules; glucose, about 0.015 moles, about 9 times ten to the 21 molecules; sodium ions, about"
            " 0.015 moles, about 9 times ten to the 21 ions. A bracket on the right reads: too many to count, easy to"
            " weigh.")
def opening_plate(c):
    # the glass, 1.8 inches high, with the drink up to 1.5; a few particles stand for the glucose and the sodium
    side = lambda y: 0.42 + 0.1 * y / 1.8
    c.polygon([(-side(0), 0), (side(0), 0), (side(1.5), 1.5), (-side(1.5), 1.5)], fill=tint("water", 0.72), color=None)
    c.segment((-side(1.5), 1.5), (side(1.5), 1.5), color="water", width=1.1)
    c.polyline([(-side(1.8), 1.8), (-side(0), 0), (side(0), 0), (side(1.8), 1.8)], width=1.2)
    rng, dots = np.random.default_rng(3), []
    while len(dots) < 22:
        y = rng.uniform(0.09, 1.41)
        p = np.array([rng.uniform(-1, 1) * (side(y) - 0.08), y])
        if all(np.hypot(*(p - q)) > 0.15 for q in dots):
            c.circle(p, 0.04, color=None, fill=tint("energy" if len(dots) % 2 else "signal", 0.2))
            dots.append(p)
    lines(c, (0, -0.05), r"oral rehydration\\drink, 200 mL", pos="below")
    # the three rows of counts
    for i, (name, mol, num, col) in enumerate(ROWS):
        y = 1.45 - 0.68 * i
        c.circle((1.1, y), 0.12, fill=tint(col, 0.5), width=0.8)
        c.text((1.27, y), name, pos="right")
        c.text((1.27, y - 0.18), mol, pos="right")
        c.text((1.27, y - 0.36), num, pos="right")
    c.brace((3.3, 1.55), (3.3, -0.35))
    lines(c, (3.42, 0.6), r"too many to count,\\easy to weigh", pos="right")
