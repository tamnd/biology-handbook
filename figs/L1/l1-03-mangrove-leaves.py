"""L1, Chapter 3, fig:l1-03-mangrove-leaves (02-how-a-mangrove-drinks.md). Leaf mass ratio of Avicennia marina after 22 weeks: means and standard errors of Nguyen et al. 2015, five plants for each salinity."""

from _l1_03 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

DATA = [(0, 0.16, 0.02), (5, 0.29, 0.02), (25, 0.36, 0.03), (50, 0.38, 0.02), (75, 0.42, 0.02), (100, 0.33, 0.02)]


@figure("l1-03-mangrove-leaves", size=(w(0.9), 2.7), aspect="auto",
        alt="A dot chart with a short vertical bar through each dot. Across: strength of the water in percent of sea water, at 0, 5, 25, 50, 75 and 100. Up: leaf as a share of the dry mass of the "
            "plant, from 0 to 0.5. The dots stand at 0.16, 0.29, 0.36, 0.38, 0.42 and 0.33. They rise steeply from 0 to 25, reach the top at 75 and fall at 100.")
def leaves(c):
    frame(c, (-5, 105), (0, 0.5), "strength of the water (percent of sea water)", "share of leaf in the dry mass", xticks=(0, 25, 50, 75, 100), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5))
    for x, y, e in DATA:
        c.segment((x, y - e), (x, y + e), color="accent", width=1.1)
        for s in (-1, 1):
            c.segment((x - 1.0, y + s * e), (x + 1.0, y + s * e), color="accent", width=1.1)
        c.point((x, y), color="accent", r=2.8)
    c.text((2.5, 0.16), "fresh water", pos="right", gap=2)
    c.text((97.5, 0.25), "sea water", pos="center")
