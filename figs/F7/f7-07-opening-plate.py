"""F7, Chapter 7, fig:f7-07-opening-plate. The gel that the reader can read at the end of the chapter."""

from _f7_07 import CODE, RULER, ends, inch, rows, strains, way  # noqa: F401
from bhb.figlib import figure

LANES = ("size|ladder", "blank", "control|1", "control|2", "strain|A", "strain|B", "strain|C")
SEEN = [RULER, [], [(3100, 0.95)], [(1900, 0.9)], [(1900, 0.85)], [(1900, 0.95)], [(1900, 0.8)]]


@figure(
    "f7-07-opening-plate",
    size=(5.3, 3.5),
    alt=(
        "A dark gel with seven lanes and pale bands. The size ladder at the left has seven bands, and the bands at "
        "3,000, 2,000, 1,000 and 500 base pairs are named. The blank is empty. Control 1 has one band just above the band of 3,000 of "
        "the ladder. Control 2 and the strains A, B and C each have one band just below the band of 2,000. A minus sign "
        "stands at the top of the gel and a plus sign at the bottom."
    ))
def plate(c):
    inch(c)
    top, low, x0, wide = 0.0, -2.85, 0.0, 0.62
    y = strains(c, x0, top, low, SEEN, wide)
    for k, name in enumerate(LANES):
        rows(c, x0 + wide * (k + 0.5), top + 0.12, name)
    for pairs, name in ((3000, "3,000"), (2000, "2,000"), (1000, "1,000"), (500, "500")):
        c.text((x0 - 0.05, y(way(pairs) * 0.988)), name, pos="left")
    rows(c, x0 - 0.05, y(way(10000)) - 0.08, "base|pairs", pos="left")
    ends(c, x0 + wide * 7 + 0.18, top - 0.12, low + 0.12)
    c.arrow((x0 + wide * 7 + 0.18, top - 0.3), (x0 + wide * 7 + 0.18, low + 0.3), color="muted", width=1.0)
