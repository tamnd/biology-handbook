"""F2, Chapter 10, fig:heat-across-scales. A log ladder of enthalpy change, from ATP to burning glucose."""

import math

from _f2_10 import CODE, level, stairs_down, w
from _f2_kit import lines
from bhb.figlib import figure, tint

DECADE = 0.86          # inches for a factor of ten


def up(v):
    return DECADE * (math.log10(v) - 1)


@figure("f2-10-heat-across-scales", size=(w(1), 3.4),
        alt="A vertical ladder of enthalpy change in kilojoules per mole, climbing by factors of ten from about ten up"
            " to about ten thousand. Near the bottom, at about 30, a line marked ATP giving up its energy to the cell."
            " In the middle, at a few hundred, a band marked a single chemical bond and the burning of methane. Near"
            " the top, at about 2800, a line marked burning one mole of glucose. An arrow on the right shows that the"
            " cell releases the large energy of glucose in many small ATP-sized steps rather than all at once.")
def heat_across_scales(c):
    c.arrow((0, 0), (0, up(10000) + 0.22), width=0.9)
    c.text((0, up(10000) + 0.25), "enthalpy change (kJ/mol)", pos="above")
    for v, words in ((10, "10"), (100, "100"), (1000, "1000"), (10000, r"10\,000")):
        c.tick((0, up(v)), (1, 0))
        c.text((-0.03, up(v)), words, pos="left")
    c.polygon([(0.03, up(150)), (2.6, up(150)), (2.6, up(900)), (0.03, up(900))], fill=tint("ink", 0.85), color=None)
    lines(c, (1.3, up(370)), r"a single chemical bond,\\the burning of methane")
    level(c, 0.03, 2.6, up(30))
    lines(c, (1.3, up(30)), r"ATP gives up its energy\\to the cell: about 30", pos="above")
    level(c, 0.03, 2.6, up(2800))
    lines(c, (1.3, up(2800)), r"one mole of glucose\\burns: about 2800", pos="above")
    steps = stairs_down(2.75, 3.95, up(2800), up(30), 14)
    c.path(steps[:-1], color="accent", width=1.1, arrow="->")
    lines(c, (3.55, up(1300)), r"the cell lets the energy\\of glucose out in many\\small steps, each about\\the size of one ATP",
          pos="right", align="left", color="accent")
