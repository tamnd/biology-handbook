"""F5, Chapter 12, fig:f5-12-two-colours. Light of two colours in simulated cells: luck of the whole cell, luck of each
gene, and both. The numbers are made up: a spread of 0.25 for the whole cell and of 0.15 for each gene."""

from _f5_12 import CODE, plot, shake, w  # noqa: F401
from bhb.figlib import figure

CELLS = 120


def cells(whole, single, seed):
    """Pairs of light, as multiples of the mean, inside the graph."""
    r, out = shake(seed), []
    while len(out) < CELLS:
        z = r.gauss(1, whole)
        p = (z * r.gauss(1, single), z * r.gauss(1, single))
        if all(0.05 < v < 1.95 for v in p):
            out.append(p)
    return out


@figure("f5-12-two-colours", size=(w(1), 2.45), panels=3, cols=3, aspect="equal",
        alt="Three graphs of yellow light against cyan light, both from 0 to 2 times the mean, with a thin line of equal light. Panel a, the whole cell differs: the dots lie close to the line. Panel b, each gene has its own luck: a round cloud around the point 1, 1. Panel c, both: a long cloud along the line with some width across it.")
def two_colours(a, b, c):
    for p, whole, single, seed, title in ((a, 0.25, 0.02, 3, "the whole cell differs"),
                                          (b, 0.0, 0.15, 4, "each gene has its own luck"), (c, 0.25, 0.15, 5, "both")):
        p.view(0, 1.62, 0, 1.95)
        f = plot(p, (0, 2), (0, 2), (0.24, 0.42, 1.5, 1.6), (0, 1, 2), (0, 1, 2), "cyan light", "yellow light", over=0.08)
        p.segment(f(0, 0), f(2, 2), color="muted", width=0.6)
        for x, y in cells(whole, single, seed):
            p.point(f(x, y), color="accent", r=0.95)
        p.caption = title
