"""C1, Chapter 16, fig:exr-pool. An exercise model of a stem-cell pool. At each round every stem cell divides; with
chance p each daughter stays a stem cell, else it commits. The numbers here are made up for the exercise, not measured;
the randomness is seeded so the picture is the same each time."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import figure

from _c1_16 import GENE, MATURE, STEM, w

CODE = "C1"

ROUNDS = 20
RUNS = ((0.525, 3), (0.42, 3), (0.5, 7))     # the chance p and the seed of the reserves A, B and C


def _run(p, seed):
    """One reserve that starts with 100 stem cells. In each round every stem cell divides, and each of the two
    daughters stays a stem cell with the chance p."""
    rng = np.random.default_rng(seed)
    ys = [100]
    for _ in range(ROUNDS):
        ys.append(int(rng.binomial(2 * ys[-1], p)))
    return ys


@figure("c1-16-exr-pool", size=(w(0.65), 2.7), alt="A line chart. The x axis is the round, from zero to twenty; the y axis is the number of stem cells, from "
            "zero to three hundred. Three lines all start at one hundred. Line A, with chance above one half, climbs "
            "to about two hundred and eighty. Line B, with chance below one half, falls to near zero by round eighteen. "
            "Line C, with chance one half, wanders near one hundred.")
def exr_pool(c):
    f = plot_in(c, w(0.65), 2.7, (0, 20), (0, 300), x="rounds of division", y="stem cells", left=0.38, foot=0.46,
                xticks=(0, 5, 10, 15, 20), yticks=(0, 100, 200, 300))
    xs = np.arange(ROUNDS + 1)
    for (p, seed), name, col, x, pos in zip(RUNS, "ABC", (STEM, MATURE, GENE), (15, 9, 16),
                                            ("above left", "above right", "above"), strict=True):
        ys = _run(p, seed)
        f.curve((xs, ys), color=col, width=1.5)
        c.label(f(x, ys[x]), name, pos=pos, color=col, gap=4)
