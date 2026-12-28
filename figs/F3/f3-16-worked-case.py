"""F3, Chapter 16, fig:f3-16-worked-case. Four charts at the corners, and in the middle the molecule that all of them
name."""

import math

import numpy as np
from _f3_16 import MASS, SHIFT, WAVE, axis, light, scale, signals, sticks
from _f3_kit import CODE, Mol, Part, card, f, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-16-worked-case", size=(5.29, 3.5),
        alt="Four small charts around a single drawn structure. Top left, a chromatogram showing one peak over"
            " time, labelled pure, one compound. Top right, a mass spectrum with the molecular ion at 60 and the"
            " base peak at 43 marked, labelled 17 lost, an O H group. Bottom left, an infrared spectrum labelled"
            " an acid, with a broad dip near 3000 labelled O-H and a sharp dip at 1715 labelled C=O. Bottom right,"
            " a nuclear magnetic resonance spectrum labelled two single lines, with a line near 11 labelled OH,"
            " area 1, and a line near 2.1 labelled CH3, area 3. In the centre the structure of acetic acid, with"
            " an arrow from each chart: from the mass spectrum to the O H, from the infrared spectrum to the C=O,"
            " from the resonance spectrum to the CH3, and from the chromatogram to the whole molecule. A caption"
            " reads the four charts together name the unknown.")
def worked_case(c):
    inch(c)
    def at_corner(x, y, title, note):
        card(c, x - 0.93, y - 0.72, x + 0.93, y + 0.72)
        c.text((x, y + 0.59), title, pos="center")
        return Part(c, (x, y))

    w_ = 1.55
    p = at_corner(0.95, 0.85, "pure, one compound", "")
    axis(p, -w_ / 2, w_ / 2, -0.4, label=r"$\text{time}$", low=0.05)
    t = np.linspace(-w_ / 2, w_ / 2, 200)
    p.curve([(a, -0.38 + 0.7 * math.exp(-(((a - 0.15) / 0.05) ** 2))) for a in t], color="ink", width=1.2)
    p = at_corner(4.36, 0.85, "17 lost: an OH group", "")
    at = scale(-w_ / 2, w_ / 2, 10, 66)
    axis(p, -w_ / 2, w_ / 2, -0.4, label=MASS, low=0.05)
    sticks(p, at, -0.4, 0.68, ((15, 25), (28, 8), (43, 100), (45, 88), (60, 72)), hi=(43, 60), width=2.0)
    p.label((at(43) - 0.05, 0.2), "43", pos="left", gap=0, color="accent")
    p.label((at(60), 0.12), "60", pos="above", gap=0, color="accent")
    p = at_corner(0.95, -0.85, "an acid", "")
    at = scale(-w_ / 2, w_ / 2, 4000, 500)
    axis(p, -w_ / 2, w_ / 2, -0.4, label=WAVE, low=0.05)
    light(p, at, -0.36, 0.8, ((3000, 0.55, 330), (1715, 0.9, 32), (1410, 0.35, 32), (1290, 0.55, 35), (940, 0.3, 40)))
    p.label((at(3000), -0.05), f("O-H"), pos="below", gap=0, color="accent")
    p.label((at(1715) - 0.05, -0.28), f("C=O"), pos="left", gap=0, color="accent")
    p = at_corner(4.36, -0.85, "two single lines", "")
    at = scale(-w_ / 2, w_ / 2, 12.5, 0)
    axis(p, -w_ / 2, w_ / 2, -0.4, label=SHIFT, low=0.05)
    signals(p, at, -0.39, 0.22, ((11.4, 1, 1), (2.1, 1, 3)), span=(-w_ / 2, w_ / 2), sharp=0.012)
    p.label((at(11.4) + 0.07, -0.1), f("OH") , pos="right", gap=0, color="accent")
    p.text((at(11.4) + 0.07, -0.27), "area 1", pos="right", gap=0)
    p.label((at(2.1) - 0.06, 0.25), f("CH3"), pos="left", gap=0, color="accent")
    p.text((at(2.1) - 0.06, 0.08), "area 3", pos="left", gap=0)
    c.circle((2.675, 0), 0.62, fill=tint("accent", 0.9), color="accent", width=1.0)
    Mol(c, (2.72, 0.02), "C1:C 0,0; O1:O C1 180 =; O2:OH C1 60; C2:CH3 C1 300", b=0.36, width=1.3)
    c.arrow((1.9, 0.45), (2.14, 0.31), color="muted", width=1.1)
    c.arrow((3.45, 0.5), (3.08, 0.38), color="muted", width=1.1)
    c.arrow((1.9, -0.5), (2.24, -0.13), color="muted", width=1.1)
    c.arrow((3.45, -0.5), (3.09, -0.35), color="muted", width=1.1)
    c.text((2.675, 0.78), "acetic acid", pos="center", color="accent")
    c.text((2.675, -1.72), "the four charts together name the unknown", pos="center", color="muted")
