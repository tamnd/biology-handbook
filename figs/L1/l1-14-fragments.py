"""L1, Chapter 14, fig:l1-14-fragments. The sizes of the pieces of forest north of Manaus, and the time until half of the bird species of the undergrowth were
gone, from Ferraz and co-workers (2003)."""

import math

from _l1_14 import CODE, bar, frame, square, w, words  # noqa: F401
from bhb.figlib import figure

HALF = [(2.8, 5.0), (1.6, 5.0), (1.8, 4.6), (1.1, 4.2), (1.6, 6.3), (13.0, 5.8), (11.2, 10.4), (10.7, 5.7), (11.0, 9.0),
        (101.2, 12.2)]            # area (ha), time until half of the species were gone (years)


@figure("l1-14-fragments", size=(w(1), 2.6), panels=2, aspect="free", ratios=(1.0, 1.15),
        alt="Two panels. Panel a shows three green squares, drawn to one scale beside a scale bar of 500 metres: "
            "a tiny one of 1 hectare, one of 10 hectares and a large one of 100 hectares. Panel b is a plot of "
            "the time until half of the bird species were gone, in years from 0 to 14, against the area of the "
            "fragment in hectares on a scale of factors of ten from 1 to 100. Five dots near 1 to 3 hectares lie "
            "between 4.2 and 6.3 years. Four dots near 11 to 13 hectares lie between 5.7 and 10.4 years. One dot "
            "at 101 hectares lies at 12.2 years.")
def fragments(a, b):
    a.aspect = "equal"
    for x, side, name in ((0, 1000, "100 ha"), (1240, 316, "10 ha"), (1800, 100, "1 ha")):
        square(a, x, 0, side)
        words(a, x + side / 2, 0, name, pos="below", gap=3)
    bar(a, 0, -460, 500, "500 m")
    a.caption = "three sizes, one scale"
    frame(b, (0, 2.2), (0, 14), "area of the piece (ha)", "years until half were gone", xticks=(0, 1, 2),
          yticks=(0, 5, 10), xticklabels=("1", "10", "100"))
    for area, years in HALF:
        b.point((math.log10(area), years), color="accent", r=2.6)
    b.caption = "ten pieces, bird species"
