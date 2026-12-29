"""L1, Chapter 14, fig:l1-14-core-squares. Edge and core of squares of 1, 10 and 100 hectares with a reach of 100 m, and the share of a square that is core."""

from _l1_14 import CODE, bar, frame, square, w, words  # noqa: F401
from bhb.figlib import figure

REACH = 100.0            # metres
SIDES = [(0, 1000.0, "100 ha"), (1240, 1e5 ** 0.5, "10 ha"), (1800, 100.0, "1 ha")]


def share(a):
    return (1 - 2 * REACH / a) ** 2 if a > 2 * REACH else 0.0


@figure("l1-14-core-squares", size=(w(1), 2.6), panels=2, aspect="free", ratios=(1.0, 1.15),
        alt="Two panels. Panel a shows three squares drawn to one scale beside a scale bar of 500 metres. The "
            "square of 1 hectare is all pale. The square of 10 hectares is pale with a small dark square in its "
            "middle. The square of 100 hectares has a pale rim and a large dark middle. Panel b shows a curve of "
            "the share of the patch that is core against the side of the square from 0 to 3 kilometres. It is 0 "
            "up to a side of 0.2 kilometres, then rises steeply, passes 0.64 at 1 kilometre and flattens out "
            "below 1. Three dots mark the three squares.")
def core_squares(a, b):
    a.aspect = "equal"
    for x, side, name in SIDES:
        square(a, x, 0, side, REACH)
        words(a, x + side / 2, 0, name, pos="below", gap=3)
    bar(a, 0, -460, 500, "500 m")
    a.caption = "edge (pale) and core (dark)"
    frame(b, (0, 3), (0, 1), "side of the square (km)", "share that is core", xticks=(0, 1, 2, 3), yticks=(0, 0.5, 1),
          yticklabels=("0", "0.5", "1"))
    b.path([(0, 0)] + [(k / 100, share(10.0 * k)) for k in range(20, 301)], color="accent", width=1.6)
    for x, side, name in SIDES:
        b.point((side / 1000, share(side)), color="ink", r=2.6)
        if side > 200:
            words(b, side / 1000, share(side), name, pos="below right", gap=4)
        else:
            words(b, 0.21, 0.4, name)
            b.segment((0.14, 0.33), (0.105, 0.05), color="muted", width=0.6)
    b.caption = "a reach of 100 m"
