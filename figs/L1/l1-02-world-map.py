"""L1, Chapter 2, fig:l1-02-world-map. The nine groups of biomes on a map with equal steps of latitude and longitude, squares
of 1 degree, from Ecoregions 2017 (extract/biome-grid.txt)."""

import numpy as np

from _l1_02 import CODE, DARK, GROUP, NAME, biome_grid, outlines, w  # noqa: F401
from bhb.figlib import figure, tint

TOP, LOW = 6, 146                 # the rows that are drawn: 84 north to 56 south
MARKS = {1: [(-62.5, -3.5), (21.5, 0.5), (112.5, -0.5)],
         2: [(-38.5, -7.5), (75.5, 23.5), (103.5, 15.5)],
         3: [(-48.5, -13.5), (7.5, 12.5), (27.5, -15.5), (132.5, -15.5)],
         4: [(11.5, 24.5), (45.5, 22.5), (124.5, -25.5), (-103.5, 26.5), (59.5, 40.5)],
         5: [(-4.5, 39.5), (118.5, -32.5)],
         6: [(-102.5, 40.5), (73.5, 51.5), (100.5, 35.5), (-68.5, -41.5)],
         7: [(-81.5, 38.5), (19.5, 51.5), (114.5, 31.5)],
         8: [(-100.5, 56.5), (99.5, 61.5), (39.5, 62.5)],
         9: [(-101.5, 65.5), (94.5, 72.5)]}


@figure("l1-02-world-map", size=(w(1), 3.2), aspect="equal",
        alt="A world map in squares, with nine groups of biomes, each with a colour and a number. Rainforest, 1,"
            " lies on both sides of the equator, with savanna, 3, and dry forest, 2, beside it. Desert, 4, crosses"
            " north Africa and Arabia and fills the middle of Australia. Temperate groups, 5 to 7, follow, then"
            " northern conifer forest, 8, and tundra, 9, in the far north.")
def world(c):
    g = biome_grid()
    s = 5.16 / 360
    high = (LOW - TOP) * s
    base = 0.98
    c.view(0, 5.29, 0, 3.2)

    def xy(lon, lat):
        return (0.06 + (lon + 180) * s, base + (lat + 56) * s)
    for k in range(1, 11):
        cells = [(int(x), 146 - int(y) - 1) for y, x in zip(*np.nonzero(g == k)) if TOP <= y < LOW]
        fill = tint("ink", 0.90) if k == 10 else GROUP[k]
        rings = [[(0.06 + a * s, base + b * s) for a, b in ring] for ring in outlines(cells)]
        c.shapes(rings, color="white", width=0.12, fill=fill, spline=False)
    for lat, name in ((0, "0°"), (30, "30° N"), (-30, "30° S")):
        c.path([xy(-180, lat), xy(180, lat)], color="muted", width=0.5, dash="dashed")
        c.text(xy(-179, lat), name, pos="above right", gap=1, size="footnotesize", color="mutedtext")
    for k, places in MARKS.items():
        for lon, lat in places:
            i, j = int(89.5 - lat), int(lon + 179.5)
            assert g[i, j] == k, (k, lon, lat, g[i, j])
            c.label(xy(lon, lat), str(k), pos="center", color="white" if k in DARK else "ink", size="footnotesize")
    assert high < 2.1
    for k in range(1, 10):
        col, row = (k - 1) % 3, (k - 1) // 3
        x, y = 0.08 + 1.76 * col, 0.70 - 0.25 * row
        c.polygon([(x, y - 0.08), (x + 0.22, y - 0.08), (x + 0.22, y + 0.08), (x, y + 0.08)], fill=GROUP[k], color="ink",
                  width=0.5)
        c.label((x + 0.11, y), str(k), pos="center", color="white" if k in DARK else "ink", size="footnotesize")
        c.text((x + 0.22, y), NAME[k], pos="right", gap=3)
