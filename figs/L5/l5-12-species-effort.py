"""L5, Chapter 12, fig:l5-12-species-effort (06-the-list-still-grows.md). Species found against hectares searched: the
forest of Barro Colorado Island, and the formula for 225 equally common species. Computed from [@condit2002]."""

import numpy as np

from _l5_12 import CODE, FOREST, SPECIES, TREES, expected, w  # noqa: F401
from bhb.figlib import figure

assert round(expected(SPECIES, TREES / 50)) == 192 and round(FOREST[0]) == 91 and FOREST[-1] == SPECIES


@figure("l5-12-species-effort", size=(w(1), 3.1), aspect="auto",
        alt="Species found, from 0 to 250, against hectares searched, from 0 to 50. A dashed curve, equally common"
            " species, stands at 192 at one hectare and reaches its limit of 225 before five. A solid curve, the forest,"
            " stands at 91 at one hectare, 159 at five, 183 at ten and 208 at 25, and reaches 225 only at 50.")
def species_effort(c):
    c.axes(0, 50, 0, 250, xlabel=r"\text{hectares searched}", ylabel=r"\text{species found}", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 50, 100, 150, 200, 250), over=2)
    x = np.concatenate([np.linspace(0, 6, 90), np.linspace(6.5, 50, 30)])
    c.path([(q, expected(SPECIES, TREES / 50 * q)) for q in x], color="ink", width=1.2, dash="dashed")
    c.path([(k + 1, s) for k, s in enumerate(FOREST)], color="accent", width=1.8)
    c.points([(1, FOREST[0]), (5, FOREST[4]), (10, FOREST[9]), (25, FOREST[24]), (50, FOREST[49])], color="accent", r=2.4)
    c.text((25, 240), "\\strut equally common species")
    c.text((19, 178), "\\strut the forest", color="accent")
    c.text((2.2, 88), "\\strut 91 in one hectare", pos="right")
