"""M2, Chapter 12, fig:m2-12-opening-plate. Maize goes into a goose, and chains of sixteen carbon atoms are there afterwards."""

import numpy as np
from _m2_12 import goose, inch, lines, maize, row
from bhb.figlib import figure


@figure(
    "m2-12-opening-plate",
    size=(5.25, 2.75),
    alt=(
        "Left: a heap of yellow maize grains, with the words mostly starch. Middle: a goose seen from the side. Right: three"
        " zigzag chains, each of sixteen discs, which stand for the carbon atoms of a fatty acid. In each chain the discs"
        " change colour two by two, eight pairs in all. Two arrows lead from the maize to the goose and on to the chains."
    ))
def plate(c):
    inch(c)
    rs = np.random.RandomState(3)
    for k, n in enumerate((6, 5, 4, 2)):
        for j in range(n):
            maize(c, ((j - (n - 1) / 2) * 0.13 + rs.uniform(-0.015, 0.015), 0.11 * k), 1.0, rs.uniform(-70, 70))
    lines(c, (0, -0.33), "maize:|mostly starch")
    c.arrow((0.5, 0.18), (0.82, 0.3), color="muted", width=1.4)
    goose(c, (1.62, 0.32), 1.05)
    c.arrow((2.42, 0.3), (2.72, 0.3), color="muted", width=1.4)
    for y in (0.62, 0.3, -0.02):
        row(c, 2.88, y, "1100" * 4, step=0.118, r=0.047, zig=0.035)
    lines(c, (3.77, -0.33), "fat: chains of sixteen,|built two by two")
