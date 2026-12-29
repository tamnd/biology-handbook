"""L1, Chapter 3, fig:l1-03-rice-yield (01-rice-and-the-salt-tide.md). The line fitted by Grattan et al. 2002: 100 percent up to 1.9 dS/m, then a fall of 9.1 percent for each dS/m. The tests ran from 0.4 to 10 dS/m."""

from _l1_03 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

START, FALL = 1.9, 9.1


def harvest(x):
    return 100 - FALL * max(0.0, x - START)


ZERO = START + 100 / FALL


@figure("l1-03-rice-yield", size=(w(0.92), 2.9), aspect="auto",
        alt="A line chart. Across: salinity of the field water from 0 to 14 decisiemens per metre. Up: grain harvest in percent of the best, from 0 to 100. The line is flat at 100 up to 1.9, then "
            "falls straight. A dot marks 50 percent at 7.4. The line is solid up to 10 and dashed from there to zero at 12.9. Small ticks under the line at 0.4 and 10 mark the lowest and the "
            "highest salinity that were tested. A note says that sea water is at 50, far to the right.")
def rice_yield(c):
    frame(c, (0, 14), (0, 100), "salinity of the water (dS/m)", "harvest (percent of the best)", xticks=(0, 2, 4, 6, 8, 10, 12, 14), yticks=(0, 25, 50, 75, 100))
    c.path([(0.4, 100), (START, 100), (10, harvest(10))], color="accent", width=1.6)
    c.segment((10, harvest(10)), (ZERO, 0), color="accent", width=1.3, dash="dashed")
    c.segment((0, 50), (7.4, 50), color="muted", width=0.7, dash="dashed")
    c.segment((7.4, 50), (7.4, 0), color="muted", width=0.7, dash="dashed")
    c.point((7.4, harvest(7.4)), color="accent", r=2.8)
    for x in (0.4, 10):
        c.segment((x, harvest(x) - 9), (x, harvest(x) - 3), color="ink", width=1.0)
    c.text((7.5, 52), "half of the grain is lost", pos="above right", gap=2)
    c.text((0.4, 90), "lowest test", pos="below right", gap=1)
    c.text((9.9, 17), "highest test", pos="below left", gap=1)
    c.text((14.2, 82), "sea water: 50, far to the right", pos="left", gap=1, color="mutedtext")
