"""F2, Chapter 5, fig:membrane-and-fold. The hydrophobic effect at work: a protein folds with its oily parts in the
core (left), and membrane molecules line up tails inward into a double sheet (right)."""

import math

from _f2_05 import CODE, w, water_molecule
from bhb.figlib import figure, tint

OIL, PROT = "membrane", "protein"


@figure("f2-05-membrane-and-fold", size=(w(0.95), 2.4),
        alt="Two drawings. On the left, a protein chain folded into a blob, with its oily parts shaded and gathered"
            " in the core and its water-friendly parts on the outer surface facing the surrounding water. On the"
            " right, a cell membrane: two rows of molecules, each with a round head and two tails, arranged tails"
            " inward and heads outward in a double sheet, with water on both sides.")
def membrane_and_fold(c):
    # left: a chain of 19 parts, folded row by row; the seven parts inside are the oily ones
    d, rows = 0.24, (3, 4, 5, 4, 3)
    chain = []
    for j, n in enumerate(rows):
        row = [((i - (n - 1) / 2) * d, (2 - j) * d * 0.87) for i in range(n)]
        chain += row if j % 2 == 0 else row[::-1]
    c.polyline(chain, width=1.6)
    for p in chain:
        oily = math.hypot(*p) < 1.2 * d
        c.circle(p, 0.095, color=OIL if oily else PROT, width=0.8, fill=tint(OIL if oily else PROT, 0.45))
    for k in range(12):
        a = math.radians(30 * k + 15)
        water_molecule(c, (0.82 * math.cos(a), 0.78 * math.sin(a)), r=0.045, angle=77 * k, charges=False)
    c.text((1.0, 0.0), "oily core", pos="right", gap=1)
    c.segment((1.0, 0), (0.2, 0), width=0.6)
    c.text((0, -0.95), "folded protein", pos="below")
    # right: the double sheet of the membrane, water on both sides
    x0, step, n = 2.3, 0.18, 14
    for i in range(n):
        x = x0 + i * step
        for s in (-1, 1):
            for dx in (-0.035, 0.035):
                c.segment((x + dx, s * 0.42), (x + dx * 1.2, s * 0.05), color=OIL, width=1.0)
            c.circle((x, s * 0.45), 0.08, color=PROT, width=0.7, fill=tint(PROT, 0.45))
            if i % 2 == 0:
                water_molecule(c, (x + 0.09, s * 0.72), r=0.045, angle=77 * i + 40 * s, charges=False)
    mid = x0 + (n - 1) * step / 2
    c.text((mid, 0.85), "water", pos="above", gap=1)
    c.text((mid, -0.95), "cell membrane", pos="below")
