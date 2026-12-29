"""A2, Chapter 13, fig:a2-13-acid-wall (section 4). The lining of the stomach with a pit, its slime and its acid-making cells. Not to scale."""

import numpy as np

from _a2_13 import BLOOD, GUT, LINING, lead, line, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
RIGHT = 3.86
PIT = 1.95
ACID = tint("accent", 0.72)


@figure("a2-13-acid-wall", size=(W, H), aspect="equal",
        alt="A cut through the lining of a stomach. At the top is the acid with pH 2.25. Below it lies a layer of mucus, shaded from strong to pale. Below the mucus "
            "stands one row of cells, and at their surface the pH is 6.96. A pit leads down between the cells. In the pit sit rounded cells that send hydrogen "
            "ions up through the pit, and arrows from the row of cells bring hydrogencarbonate into the mucus. Below runs a blood vessel.")
def wall(c):
    c.view(0, W, 0, H)
    x0 = 0.05
    top, slime, face, foot = 3.44, 2.92, 2.12, 1.72
    # the acid, then the slime in five steps from strong to pale
    c.polygon([(x0, slime), (RIGHT, slime), (RIGHT, top), (x0, top)], fill=ACID, color=None)
    n = 6
    for k in range(n):
        y1, y0 = slime - (slime - face) * k / n, slime - (slime - face) * (k + 1) / n
        c.polygon([(x0, y0 - 0.01), (RIGHT, y0 - 0.01), (RIGHT, y1), (x0, y1)], fill=tint("accent", 0.80 + 0.03 * k), color=None)
    line(c, (x0, slime), (0.9, slime + 0.03), (1.9, slime - 0.03), (2.9, slime + 0.03), (RIGHT, slime), width=0.9)
    # the tissue below
    c.polygon([(x0, 0.04), (RIGHT, 0.04), (RIGHT, face - 0.05), (x0, face - 0.05)], fill=tint("rna", 0.93), color=None)
    # the pit
    c.polygon([(PIT - 0.13, face + 0.04), (PIT + 0.13, face + 0.04), (PIT + 0.11, 0.86), (PIT, 0.74), (PIT - 0.11, 0.86)], fill=ACID, color=None)
    # the row of cells
    d = 0.27
    for side in (-1, 1):
        x = PIT + side * 0.13
        while x0 + 0.02 < x < RIGHT - 0.02 or x in (PIT + 0.13, PIT - 0.13):
            q = x + side * d
            a, b = sorted((x, q))
            a, b = max(a, x0), min(b, RIGHT)
            if b - a > 0.08:
                c.rounded_rect(a, foot, b, face, 0.045, fill=GUT, color="ink", width=0.9)
                c.circle(((a + b) / 2, foot + 0.11), 0.05, fill=tint("rna", 0.35), color=None)
            x = q
    # the walls of the pit: small cells with the acid-making cells between them
    for side in (-1, 1):
        for k, y in enumerate((1.60, 1.32, 1.04, 0.80)):
            big = (k + (side > 0)) % 2 == 1 and k < 3
            x = PIT + side * (0.30 if big else 0.22)
            if big:
                c.polygon(oval(x + side * 0.05, y, 0.25, 0.165), fill="accent", color="ink", width=1.0)
                c.circle((x + side * 0.12, y), 0.055, fill="white", color="ink", width=0.5)
            else:
                c.rounded_rect(x - 0.10, y - 0.11, x + 0.10, y + 0.11, 0.04, fill=LINING, color="ink", width=0.8)
    c.rounded_rect(PIT - 0.10, 0.56, PIT + 0.10, 0.74, 0.04, fill=LINING, color="ink", width=0.8)
    # the acid goes up
    c.arrow((PIT, 0.95), (PIT, 2.55), width=1.6)
    # hydrogencarbonate goes into the slime
    for x in (0.60, 1.14, 2.78, 3.32):
        c.arrow((x, face + 0.03), (x, face + 0.42), width=1.4, color=tint("water", 0.0))
    # the blood vessel
    c.polygon([(x0, 0.16), (RIGHT, 0.16), (RIGHT, 0.42), (x0, 0.42)], fill=BLOOD, color=None)
    c.segment((x0, 0.16), (RIGHT, 0.16), color="ink", width=1.0)
    c.segment((x0, 0.42), (RIGHT, 0.42), color="ink", width=1.0)
    for x in (0.45, 1.15, 1.85, 2.55, 3.25):
        c.polygon(oval(x, 0.29, 0.11, 0.065), fill="white", color="ink", width=0.7, opacity=0.8)
    # the labels
    z = RIGHT + 0.12
    say(c, z, 3.18, "acid, pH 2.25", pos="right")
    say(c, z, 2.62, "slime", pos="right")
    say(c, z, 2.20, "pH 6.96", pos="right")
    lead(c, (z - 0.02, 2.20), (3.60, face + 0.03))
    say(c, z, 1.86, "surface cell", pos="right")
    say(c, z, 1.32, "acid-making cell", pos="right")
    lead(c, (z - 0.02, 1.32), (3.2, 1.32), (PIT + 0.56, 1.56))
    say(c, z, 0.29, "blood", pos="right")
    say(c, PIT + 0.10, 2.66, r"$\mathrm{H^+}$", pos="right")
    say(c, 0.87, face + 0.56, r"$\mathrm{HCO_3^-}$")
    say(c, 3.05, face + 0.56, r"$\mathrm{HCO_3^-}$")
