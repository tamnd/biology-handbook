"""G1, Chapter 9, fig:map-build. The linkage map from the worked cross. Each interval gets a distance in map units

from the recombinants that cross it: 100 of 1000 offspring are recombinant between a and c, so 10 map units; 200 of
1000 between c and b, so 20 map units. The double-crossover offspring are recombinant in both intervals, so they are
counted in both distances.
"""

from _g1_09 import CODE, WILD, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-09-map-build", size=(w(0.95), 2.6), aspect="equal",
        alt="A linkage map drawn as a horizontal line with three genes marked on it: a on the left, c in the middle,"
            " b on the right. The gap from a to c is labelled region one, 10 map units; the gap from c to b is"
            " labelled region two, 20 map units. Below region one a note reads a to c, 100 of 1000, equals"
            " 0.10. Below region two a note reads c to b, 200 of 1000, equals 0.20. A line"
            " along the bottom reads a to b, 30 map units in all.")
def map_build(c):
    y = 4.0
    xa, xc, xb = 1.6, 4.6, 10.6
    c.segment((xa, y), (xb, y), color="ink", width=2.0)
    for x, h in [(xa, "a"), (xc, "c"), (xb, "b")]:
        c.circle((x, y), 0.13, color="ink", width=1.1, fill=WILD)
        c.text((x, y + 0.2), h, pos="above", size="footnotesize", math=True)
    # region brackets
    c.segment((xa, y - 0.5), (xc, y - 0.5), color="muted", width=1.0)
    c.segment((xa, y - 0.4), (xa, y - 0.6), color="muted", width=1.0)
    c.segment((xc, y - 0.4), (xc, y - 0.6), color="muted", width=1.0)
    c.text(((xa + xc) / 2, y - 0.6), "region I, 10 map units", pos="below", size="footnotesize", color="mutedtext")
    c.segment((xc, y - 0.5), (xb, y - 0.5), color="muted", width=1.0)
    c.segment((xb, y - 0.4), (xb, y - 0.6), color="muted", width=1.0)
    c.text(((xc + xb) / 2, y - 0.6), "region II, 20 map units", pos="below", size="footnotesize", color="mutedtext")
    # recombinant counts
    c.text(((xa + xc) / 2, y - 0.98), "a-c: 100/1000 = 0.10", pos="below", size="footnotesize", math=False)
    c.text(((xc + xb) / 2, y - 0.98), "c-b: 200/1000 = 0.20", pos="below", size="footnotesize", math=False)
    # overall
    c.text(((xa + xb) / 2, y - 1.5), "a to b: 30 map units in all", pos="below", size="footnotesize", color="accent",
           math=False)
