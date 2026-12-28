"""F2, Chapter 15, fig:henderson-hasselbalch. The pH sits at the pKa when the pair is equal, and one step away

at a ratio of ten."""

import math

from _f2_15 import CODE, acid, base, w
from bhb.figlib import figure

WIDE, UNIT = 2.1, 0.8          # inches for a fraction from 0 to 1, and for one unit of pH
CELLS = [(a, b) for b in (0.17, -0.17) for a in (-0.63, -0.38, -0.13, 0.12, 0.37, 0.62)]


@figure("f2-15-henderson-hasselbalch", size=(w(0.85), 2.95),
        alt="A graph with an upright pH scale, the point pKa marked in the middle, and the fraction that is base"
            " along the bottom. Three mixtures are drawn beside it. At the middle, where base equals acid in a one to"
            " one ratio, the pH equals pKa. One step up, where base is ten times the acid in a ten to one ratio, the"
            " pH is pKa plus one. One step down, where acid is ten times the base in a one to ten ratio, the pH is"
            " pKa minus one. A curve links the fraction to the pH, gentle near the middle and steep at the ends.")
def henderson_hasselbalch(c):
    c.arrow((0, -1.15), (WIDE + 0.2, -1.15), width=0.9)
    c.arrow((0, -1.15), (0, 1.3), width=0.9)
    c.label((0, 1.32), r"\mathrm{pH}", pos="above")
    for f, words in ((0, "0"), (0.5, "0.5"), (1, "1")):
        c.tick((f * WIDE, -1.15), (0, 1))
        c.text((f * WIDE, -1.18), words, pos="below")
    c.text((WIDE / 2, -1.36), "fraction that is base", pos="below")
    c.path([(WIDE * i / 200, UNIT * math.log10(i / (200 - i))) for i in range(9, 192)], color="accent", width=1.7)
    for f, step, name, bases, ratio in ((10 / 11, 1, r"\mathrm{p}K_\mathrm{a}+1", 10, "10 : 1"), (0.5, 0, r"\mathrm{p}K_\mathrm{a}", 6, "1 : 1"),
                                        (1 / 11, -1, r"\mathrm{p}K_\mathrm{a}-1", 1, "1 : 10")):
        y = step * UNIT
        c.tick((0, y), (1, 0))
        c.label((-0.04, y), name, pos="left")
        c.path([(0, y), (2.68, y)], color="muted", width=0.8, dash="dashed")
        c.point((f * WIDE, y), color="ink", r=2.4)
        c.rounded_rect(2.68, y - 0.33, 4.2, y + 0.33, 0.05, fill="white", width=0.9)
        total = 12 if bases == 6 else 11
        for i, (a, b) in enumerate(CELLS[:total]):
            (base if i < bases else acid)(c, 3.41 + a, y + b, r=0.06)
        c.text((2.4, y + 0.02), ratio, pos="above")
    c.text((3.44, 1.32), "base : acid", pos="above")
