"""L1, Chapter 16, fig:l1-16-lake-226. Lake 226 from the air, a drawing after the photograph in Schindler (1974)."""

import random

from _l1_16 import CODE, at, lake, letter, w, words, LOWER, UPPER  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

S, X, Y = 1.18, 5.15, 3.05
UNIT = 100.0       # metres in one unit of the drawing: each basin has about 8 hectares


@figure("l1-16-lake-226", size=(w(1), 3.1), aspect="equal",
        alt="A drawing of a lake from the air, shaped like an hourglass, with dark forest round it. A thin line crosses the narrow"
            " neck, marked curtain. The basin at the top right is green and has the letters C, N and P. The basin at the"
            " bottom left is dark blue and has the letters C and N.")
def lake_226(c):
    c.view(0, 10.58, 0, 6.2)
    c.polygon([(0, 0), (10.58, 0), (10.58, 6.2), (0, 6.2)], fill=tint("plastid", 0.62), color=None)
    shore = [sh.offset(sh.spline(at(p, X, Y, S), 6), 0.13) for p in (UPPER, LOWER)]
    keep = [(0.25, 3.35, 4.75, 6.0), (6.75, 10.4, 0.2, 1.15)]
    rs = random.Random(226)
    trees = []
    for _ in range(9000):
        x, y, r = rs.uniform(0.1, 10.48), rs.uniform(0.1, 6.1), rs.uniform(0.07, 0.12)
        if any(a < x < b and u < y < v for a, b, u, v in keep) or any(sh.inside(p, [(x, y)])[0] for p in shore):
            continue
        if all((x - a) ** 2 + (y - b) ** 2 > (0.85 * (r + q)) ** 2 for a, b, q in trees):
            trees.append((x, y, r))
    for x, y, r in sorted(trees, key=lambda t: -t[1]):
        c.circle((x, y), r, n=10, fill=tint("plastid", rs.uniform(0.05, 0.3)), color=None, width=0)
    lake(c, X, Y, S, width=0.9, lower=tint("water", 0.0))
    for x, y, name in ((6.95, 4.45, "C"), (7.65, 4.45, "N"), (8.35, 4.45, "P"), (2.35, 1.75, "C"), (3.05, 1.75, "N")):
        letter(c, x, y, name)
    for a, b, u, v in keep:
        c.rounded_rect(a, u, b, v, 0.12, fill="white", color="ink", width=0.7)
    words(c, 1.80, 5.56, "curtain of plastic")
    words(c, 1.80, 5.18, "in the neck")
    c.path([(3.35, 4.75), (5.22, 3.50)], color="ink", width=1.0, arrow="->")
    c.segment((7.2, 0.45), (7.2 + 200 / UNIT, 0.45), color="ink", width=2.0)
    words(c, 8.57, 0.82, "about 200 metres")
