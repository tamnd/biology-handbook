"""F2, Chapter 15, fig:acid-into-water-vs-buffer. Add acid: water crashes, the buffer holds, then runs out."""

import math

from _f2_15 import CODE, w
from bhb.figlib import figure, tint

STEP, UNIT, HALF = 0.37, 0.19, 8.0          # inches for one part of acid and one unit of pH; the store of each partner


def ph_of_buffer(x):
    """The pH after x parts of strong acid (in mmol/L), with 8 mmol/L of each partner and a pKa of 7 (charge balance)."""
    lo, hi = 1.0, 7.0
    for _ in range(50):
        ph = (lo + hi) / 2
        h = 10 ** -ph
        spent = 1000 * (h - 1e-14 / h) + HALF - 2 * HALF * 1e-7 / (1e-7 + h)
        lo, hi = (ph, hi) if spent > x else (lo, ph)
    return ph


def at(x, ph):
    return x * STEP, UNIT * (ph - 2)


@figure("f2-15-acid-into-water-vs-buffer", size=(w(0.85), 2.8),
        alt="A graph with the amount of strong acid added along the bottom and pH up the side, from 2 at the bottom"
            " to 12 at the top. Two curves start together near pH 7 on the left. The curve for pure water, drawn as a"
            " thin line, drops steeply and at once towards pH 2. The curve for the buffer, drawn as a thick line,"
            " stays nearly flat across most of the width, close to its starting pH, then bends down sharply near the"
            " right where its reserve runs out. A shaded band marks the flat stretch, labelled the buffer holds here."
            " The curves are schematic, to show the shape.")
def acid_into_water_vs_buffer(c):
    a, b = at(0, 6.05), at(7, 7.3)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint("plastid", 0.75), color=None)
    c.arrow((0, 0), (3.95, 0), width=0.9)
    c.arrow((0, 0), (0, 2.1), width=0.9)
    c.label((0, 2.12), r"\mathrm{pH}", pos="above")
    for ph in (2, 4, 6, 7, 8, 10, 12):
        c.tick(at(0, ph), (1, 0))
        c.text((-0.04, at(0, ph)[1]), str(ph), pos="left")
    c.path([at(x, -math.log10(1e-7 + 1e-3 * x)) for x in [0, 0.001, 0.005, 0.02, 0.06] + [0.1 * i for i in range(1, 104)]],
           width=0.9)
    c.path([at(0.05 * i, ph_of_buffer(0.05 * i)) for i in range(209)], color="accent", width=2.2)
    c.text((1.3, b[1] + 0.02), "the buffer holds here", pos="above")
    c.text((1.3, a[1] - 0.02), "the buffer", pos="below", color="accent")
    c.text((0.75, 0.2), "pure water", pos="above right")
    c.text((3.2, 0.62), "reserve spent", pos="right")
    c.text((1.95, -0.06), "strong acid added", pos="below")
