"""C1, Chapter 16, fig:exr-pool. An exercise model of a stem-cell pool. At each round every stem cell divides; with
chance p each daughter stays a stem cell, else it commits. The numbers here are made up for the exercise, not measured;
the randomness is seeded so the picture is the same each time."""

import numpy as np

from bhb.figlib import figure, physics as ph

import _c1_16 as k

CODE = "C1"

ROUNDS = 20


def _walk(drift, seed, start=100.0):
    rng = np.random.default_rng(seed)
    ys = [start]
    for _ in range(ROUNDS):
        nxt = ys[-1] + drift + rng.uniform(-9, 9)
        ys.append(max(0.0, min(300.0, nxt)))
    return np.array(ys)


@figure("c1-16-exr-pool", size=(3.3, 3.2), aspect="auto",
        alt="A line chart. The x axis is the round, from zero to twenty; the y axis is the number of stem cells, from "
            "zero to three hundred. Three lines all start at one hundred. Line A, with chance above one half, climbs "
            "to about two hundred and eighty. Line B, with chance below one half, falls to zero by round eighteen. "
            "Line C, with chance one half, wanders near one hundred.")
def exr_pool(c):
    xs = np.arange(ROUNDS + 1)
    a = _walk(9.0, 1)
    b = _walk(-6.0, 2)
    cc = _walk(0.0, 3)

    f = ph.Frame(c, (0, 20), (0, 300), box=(0, 0, 2.9, 2.8))
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 100, 200, 300))
    c.text((1.45, -0.5), "round", pos="below")
    top = f(0, 300)
    c.text((top[0] + 0.1, top[1] + 0.15), "stem cells", pos="right")
    f.curve((xs, a), color=k.STEM, label="A", pos="above")
    f.curve((xs, b), color=k.MATURE, label="B", pos="below")
    f.curve((xs, cc), color=k.GENE, label="C", pos="above")
