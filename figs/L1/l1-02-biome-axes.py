"""L1, Chapter 2, fig:l1-02-biome-axes. The commonest group of biomes in each cell of temperature and rain, from 4,608
weather stations (extract/stations.csv). A cell is 2.5 degrees wide and 250 mm high, and has at least 4 stations. In a pale
cell the commonest group has less than half of the stations."""

from collections import Counter, defaultdict

from _l1_02 import CODE, DARK, GROUP, table, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

PALE = {k: v.split("!")[0] + "!" + str(max(12, round(int(v.split("!")[1]) * 0.35))) for k, v in GROUP.items()}


def cells():
    box = defaultdict(Counter)
    for r in table("stations.csv"):
        box[(int(float(r["t_c"]) // 2.5), int(float(r["rain_mm"]) // 250))][int(r["group"])] += 1
    return {k: v for k, v in box.items() if sum(v.values()) >= 4}


@figure("l1-02-biome-axes", size=(w(1), 3.55), aspect="auto",
        alt="A plot with the mean temperature of the year across and the rain of the year up, from 0 to 4,000"
            " millimetres. Each filled cell has the number of the commonest group. Tundra, 9, and northern forest,"
            " 8, lie at the cold end, which has little rain. Desert, 4, runs along the bottom from 2.5 to 30"
            " degrees. Temperate forest, 7, fills the middle, and rainforest, 1, the warm and wet top right.")
def biome_axes(c):
    f = ph.Frame(c, (-15, 32.6), (0, 4000))
    f.axes("", "", xticks=(-10, 0, 10, 20, 30), yticks=(0, 1000, 2000, 3000, 4000), yticklabels=[""] * 5, grid=False,
           over=(1.4, 80))
    for (i, j), n in cells().items():
        k, top = n.most_common(1)[0]
        x, y = 2.5 * i, 250 * j
        if x < -15 or y >= 4000:
            continue
        strong = 2 * top >= sum(n.values())
        c.polygon([(x, y), (x + 2.5, y), (x + 2.5, y + 250), (x, y + 250)], fill=GROUP[k] if strong else PALE[k],
                  color="white", width=0.6)
        c.label((x + 1.25, y + 125), str(k), pos="center", size="footnotesize",
                color="white" if strong and k in DARK else "ink")
    for y, t in ((0, "0"), (1000, "1,000"), (2000, "2,000"), (3000, "3,000"), (4000, "4,000")):
        c.text((-15, y), t, pos="left", gap=5, size="footnotesize")
    c.text((-15, 4090), "rain in a year (mm)", pos="above right", gap=2, color="mutedtext")
    c.text((8.75, 0), "mean temperature of the year (°C)", pos="below", gap=16, color="mutedtext")
    for x, y, words in ((-14.5, 1050, "tundra"), (-11.3, 1300, "northern conifer forest"), (-0.5, 2150, "temperate forest"),
                        (11.3, 3150, "tropical rainforest")):
        c.text((x, y), words, pos="right", gap=0)
