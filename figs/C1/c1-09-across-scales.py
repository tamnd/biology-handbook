"""C1, Chapter 9, fig:across-scales (06-across-scales.md). The same loop turns at every scale: one ATP molecule, one
mitochondrion, a whole human body that turns over its own weight in ATP each day, and the Earth whose plants hold a
vast store of carbon. The numbers are read from numbers.yaml and asserted. A thin sunbeam enters at the right and a
loop of carbon runs back through all the stops. Not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import ATP, GREEN, INNER, OUTER, mito, numbers, sunbeam

CODE = "C1"

N = numbers("atp-turnover-human", "plant-biomass")
ATP_KG = N["atp-turnover-human"]["value"]
BIOMASS = N["plant-biomass"]["value"]
assert ATP_KG == 65 and BIOMASS == 450, (ATP_KG, BIOMASS)


@figure("c1-09-across-scales", size=(5.3, 2.6),
        alt="Four stops on a line of sizes, from left to right. One ATP molecule with its three phosphates. One "
            "mitochondrion with its folded inner skin. A whole human body with an arrow marked 65 kilograms a day. "
            "The Earth with a green leaf and sunlight, marked 450 gigatonnes of plant carbon. A thin arrow of sunlight "
            "enters at the right and a loop of carbon runs back through all the stops.")
def across_scales(c):
    xs = [0.0, 1.7, 3.4, 5.1]
    yc = 0.0
    c.segment((xs[0] - 0.6, yc), (xs[3] + 0.7, yc), color="light", width=1.0)
    # 1 ATP molecule: three phosphate dots
    for i in range(3):
        col = ATP if i == 2 else "ink"
        c.circle((xs[0] - 0.2 + i * 0.2, yc + 0.5), 0.09, fill=tint(col, 0.4), color=col, width=0.9)
    c.text((xs[0], yc + 0.75), "ATP", pos="above", color=ATP)
    c.text((xs[0], yc - 0.2), "molecule", pos="below")
    # 2 mitochondrion
    mito(c, xs[1], yc + 0.5, 0.8, 0.4, cristae=5)
    c.text((xs[1], yc - 0.2), "mitochondrion", pos="below")
    # 3 human body + 65 kg a day
    c.circle((xs[2], yc + 0.8), 0.12, color="ink", width=1.2)
    c.segment((xs[2], yc + 0.68), (xs[2], yc + 0.35), color="ink", width=1.2)
    c.segment((xs[2] - 0.15, yc + 0.55), (xs[2] + 0.15, yc + 0.55), color="ink", width=1.2)
    c.segment((xs[2], yc + 0.35), (xs[2] - 0.12, yc + 0.1), color="ink", width=1.2)
    c.segment((xs[2], yc + 0.35), (xs[2] + 0.12, yc + 0.1), color="ink", width=1.2)
    c.label((xs[2] + 0.2, yc + 0.6), r"65\ \mathrm{kg/day}", pos="right", color=ATP)
    c.text((xs[2], yc - 0.2), "a human", pos="below")
    # 4 Earth with leaf and sunbeam
    c.circle((xs[3], yc + 0.5), 0.35, fill=tint("water", 0.6), color="water", width=1.2)
    ph_leaf = [(xs[3] - 0.05, yc + 0.5), (xs[3] + 0.2, yc + 0.75), (xs[3] + 0.25, yc + 0.45)]
    c.polygon(ph_leaf, fill=tint(GREEN, 0.4), color=GREEN, width=1.0)
    c.label((xs[3], yc + 0.95), r"450\ \mathrm{Gt\ C}", pos="above", color=GREEN)
    c.text((xs[3], yc - 0.2), "the Earth", pos="below")
    sunbeam(c, (xs[3] + 0.9, yc + 1.2), (xs[3] + 0.3, yc + 0.7), color="wall")
    c.arrow((xs[3] - 0.5, yc - 0.55), (xs[0] + 0.3, yc - 0.55), color="ink", width=1.2,
            label=r"\text{carbon loop}", pos="below", at=0.5)
    c.text((2.3, yc - 1.05), "not to scale", pos="below", color="muted")
