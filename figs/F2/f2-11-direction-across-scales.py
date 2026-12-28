"""F2, Chapter 11, fig:direction-across-scales. A log ladder of free energy, from one ATP to a day of food."""

import math

from _f2_11 import CODE, level, w
from _f2_kit import lines
from bhb.figlib import figure

DECADE = 0.82          # inches for a factor of ten


def up(v):
    return DECADE * (math.log10(v) - 4)


@figure("f2-11-direction-across-scales", size=(w(1), 3.2),
        alt="A vertical ladder of free energy in joules, climbing by factors of ten from ten to the fourth up to ten"
            " to the seventh. Near the bottom, at about 50 kilojoules, a line marked one mole of ATP spent on a"
            " coupled step. In the middle, at about 2800 kilojoules, a line marked one mole of glucose fully"
            " oxidised, with a note that the cell captures about a third of it as ATP. Near the top, at about ten"
            " megajoules, a line marked a day of food for one adult. An arrow on the right reads: at every rung a"
            " change runs down in free energy, and the body stays ordered by pouring entropy out to its surroundings.")
def direction_across_scales(c):
    c.arrow((0, 0), (0, up(1e7) + 0.45), width=0.9)
    c.text((0, up(1e7) + 0.48), "free energy (J)", pos="above")
    for p in (4, 5, 6, 7):
        c.tick((0, up(10 ** p)), (1, 0))
        c.label((-0.03, up(10 ** p)), f"10^{{{p}}}", pos="left")
    for v, words in ((5e4, r"one mole of ATP spent on a\\coupled step: 50 kJ"), (1e7, "a day of food for one adult: 10 MJ")):
        level(c, 0.03, 2.75, up(v))
        lines(c, (0.15, up(v)), words, pos="above right", align="left")
    level(c, 0.03, 2.75, up(2.8e6))
    lines(c, (0.15, up(2.8e6)), r"one mole of glucose oxidised: 2800 kJ,\\about a third of it caught as ATP", pos="below right",
          align="left")
    c.arrow((3.1, up(1e7)), (3.1, up(5e4)), color="accent", width=1.5)
    lines(c, (3.2, up(7e5)), r"at every rung a change\\runs down in free energy;\\the body stays ordered:\\it pours entropy out to\\its surroundings",
          pos="right", align="left", color="accent")
