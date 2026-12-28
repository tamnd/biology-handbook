"""F2, Chapter 16, fig:haem. The haem group: an iron atom held by four nitrogen atoms of a flat ring, with oxygen
bound on one side and the globin chain on the other. Schematic; the iron and oxygen follow PDB entry 1HHO."""

import math

from _f2_16 import CODE, haem, oxygen, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure


@figure("f2-16-haem", size=(w(0.78), 2.75),
        alt="A schematic haem group. A flat square ring, the porphyrin, lies in the middle. At its centre is an iron"
            " atom. Four nitrogen atoms, one from each side of the ring, point inward and bond to the iron, holding it"
            " in the plane. Above the iron a small oxygen molecule, two joined atoms, is bound by a short bond. Below"
            " the iron a bond runs down to a label reading to the globin chain, a histidine. A note reads iron here"
            " cycles between iron two and iron three as it binds and gives up oxygen.")
def haem_group(c):
    # the chain below, its unit that holds the iron, and the bond through the gap at the front of the ring
    coil = [(0.075 * t + 0.2 * math.sin(t), -1.12 + 0.15 * math.cos(t)) for t in [0.12 * i for i in range(-104, 105)]]
    c.path(coil, color="#7d8f5c", width=3.0)
    c.segment((0, -0.97), (0, -0.84), width=1.2)
    c.polygon([(0, -0.58), (0.12, -0.67), (0.075, -0.82), (-0.075, -0.82), (-0.12, -0.67)], fill="#dfe6cf", width=1.1)
    c.segment((0, -0.58), (0, 0), width=1.4)
    haem(c, 0, 0, 1.3, iron=0.16, nitrogen=0.1, letters=True)
    c.segment((0, 0.16), (0, 0.42), width=1.4)
    oxygen(c, 0, 0.55, 0.13, letters=True)
    c.text((0.35, 0.68), "oxygen", pos="right")
    lines(c, (-0.85, 0.62), r"flat ring:\\porphyrin", align="right")
    c.segment((-0.85, 0.44), (-0.72, 0.2), color="muted", width=0.8)
    c.text((1.2, -1.12), "protein chain", pos="right")
    c.text((0, -1.4), "iron switches between Fe$^{2+}$ and Fe$^{3+}$", pos="below", color="accent")
