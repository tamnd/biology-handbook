"""G1, Chapter 16, fig:opening-plate. A population of ten thousand people for a rare recessive allele: one affected
person, about two hundred hidden carriers, and the rest with no copy. Almost all copies are in the carriers.
"""

import random

from _g1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-16-opening-plate", size=(w(1), 3.4), aspect="equal",
        alt="A large square grid of ten thousand small dots, arranged as one hundred rows of one hundred. Almost all"
            " the dots are pale and plain. About two hundred of them, scattered across the grid, are drawn in a darker"
            " shade. One single dot, near the middle, is drawn solid and ringed. A key to the right reads: one solid"
            " dot, a person who shows the recessive trait, one in ten thousand; the darker dots, healthy carriers who"
            " hold one hidden copy, about one in fifty; the pale dots, people with no copy. A line under the key reads:"
            " for this allele about 99 in 100 copies are in the carriers you cannot see.")
def opening_plate(c):
    n = 100
    affected = (50, 50)
    rng = random.Random(16)
    carriers = set()
    while len(carriers) < 198:
        cell = (rng.randrange(n), rng.randrange(n))
        if cell != affected:
            carriers.add(cell)
    pale = [(i, j) for i in range(n) for j in range(n) if (i, j) != affected and (i, j) not in carriers]
    c.stipple([(i, j) for i, j in pale], size=0.5, color=tint("ink", 0.55))
    c.stipple([(i, j) for i, j in carriers], size=0.66, color=tint("accent", 0.15))
    c.point(affected, color="ink", r=2.6)
    c.circle(affected, 2.4, color="ink", width=1.1)

    # the key, to the right of the grid
    kx = 112
    c.point((kx, 86), color="ink", r=2.6)
    c.circle((kx, 86), 2.4, color="ink", width=1.1)
    c.text((kx + 7, 86), "shows the trait, 1 in 10 000", pos="right", size="footnotesize", color="mutedtext")
    c.point((kx, 72), color=tint("accent", 0.15), r=2.4)
    c.text((kx + 7, 72), "hidden carrier, about 1 in 50", pos="right", size="footnotesize", color="mutedtext")
    c.point((kx, 58), color=tint("ink", 0.55), r=1.8)
    c.text((kx + 7, 58), "no copy", pos="right", size="footnotesize", color="mutedtext")
    c.text((kx, 40), "about 99 in 100 copies", pos="right", size="footnotesize")
    c.text((kx, 31), "are in carriers you", pos="right", size="footnotesize")
    c.text((kx, 22), "cannot see", pos="right", size="footnotesize")
