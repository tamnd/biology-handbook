"""C1, Chapter 9, fig:across-scales (06-across-scales.md). The same loop turns at every scale: one ATP molecule, one
mitochondrion, a whole human body that turns over its own weight in ATP each day, and the Earth whose plants hold a
vast store of carbon. The numbers are read from numbers.yaml and asserted. A thin sunbeam enters at the right and a
loop of carbon runs back through all the stops. Not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import bio, figure, tint
from bhb.figlib.bio import shape
from _c1_09 import ATP, GREEN, mito, numbers, sunbeam, turns_in


CODE = "C1"

N = numbers("atp-turnover-human", "plant-biomass")
ATP_KG = N["atp-turnover-human"]["value"]
BIOMASS = N["plant-biomass"]["value"]
assert ATP_KG == 65 and BIOMASS == 450, (ATP_KG, BIOMASS)


@figure("c1-09-across-scales", size=(5.3, 2.3),
        alt="Four stops on a line of sizes, from left to right. One ATP molecule with its three phosphates. One"
            " mitochondrion with its folded inner skin. A whole human body with an arrow marked 65 kilograms a"
            " day. The Earth with a green leaf and sunlight, marked 450 gigatonnes of plant carbon. A thin arrow"
            " of sunlight enters at the right and a loop of carbon runs under all the stops.")
def across_scales(c):
    inches(c, 5.3, 2.3)
    xs, y = (0.55, 1.75, 3.05, 4.45), 1.5
    # 1. One ATP molecule with its three phosphates.
    c.segment((xs[0] - 0.3, y), (xs[0] + 0.3, y), color="ink", width=1.0)
    for k in range(3):
        col = ATP if k == 2 else "ink"
        c.circle((xs[0] - 0.12 + 0.22 * k, y), 0.09, fill=tint(col, 0.75), color=col, width=1.0)
    a = np.radians(90 + 72 * np.arange(5))
    c.polygon(np.stack([xs[0] - 0.38 + 0.11 * np.cos(a), y + 0.11 * np.sin(a)], axis=1), fill=tint("ink", 0.9), color="ink", width=1.0)
    # 2. One mitochondrion.
    mito(c, (xs[1], y), 0.95, 0.46, turns_in(5), width=0.9)
    # 3. A whole human, with the ATP of a day.
    bio.person(c, (xs[2] - 0.2, y - 0.46), long=0.95, level=1)
    t = np.radians(np.linspace(130, -130, 40))
    c.path(np.stack([xs[2] + 0.02 + 0.16 * np.cos(t), y + 0.05 + 0.24 * np.sin(t)], axis=1), color=ATP, width=1.2, arrow="->")
    lines(c, (xs[2] + 0.2, y + 0.05), r"65 kg\\of ATP\\a day", pos="right", align="left", color=ATP, gap=1.0, size="footnotesize")
    # 4. The Earth with a leaf, and sunlight.
    c.circle((xs[3], y), 0.42, fill=tint("water", 0.75), color="water", width=1.2)
    x = np.linspace(-0.3, 0.3, 25)
    w = 0.13 * np.cos(np.pi * x / 0.6) ** 0.8
    leaf = np.vstack([np.stack([x, w], axis=1), np.stack([x, -w], axis=1)[::-1]])
    c.polygon(shape.place(leaf, (xs[3], y), 35), fill=tint(GREEN, 0.45), color=GREEN, width=1.0)
    c.polyline(shape.place(np.array([(-0.38, 0), (0.22, 0)]), (xs[3], y), 35), color=GREEN, width=1.0)
    sunbeam(c, (5.12, 2.12), (xs[3] + 0.36, y + 0.32), apart=0.06)
    for x, words in zip(xs, ("ATP molecule", "mitochondrion", "a human")):
        c.text((x, 0.84), words, pos="center")
    c.text((xs[3], 0.84), "the Earth", pos="center")
    c.text((xs[3] - 0.06, y + 0.5), "450 Gt of carbon", pos="above", gap=0, size="footnotesize", color=GREEN)
    # The loop of carbon that runs under all the stops.
    t = np.radians(np.linspace(90, 270, 20))
    lo, hi, r = 0.35, 4.83, 0.16
    c.path([(2.75, 0.32 + r), *[(lo + r * np.cos(v), 0.32 + r * np.sin(v)) for v in t], (2.5, 0.32 - r)], color="ink", width=1.2, arrow="->")
    c.path([(2.5, 0.32 - r), *[(hi - r * np.cos(v), 0.32 - r * np.sin(v)) for v in t], (2.7, 0.32 + r)], color="ink", width=1.2, arrow="->")
    c.text((2.59, 0.32), "carbon loop", pos="center")
