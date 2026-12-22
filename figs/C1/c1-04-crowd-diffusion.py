"""C1, Chapter 4, fig:crowd-diffusion. The same random walk in open water and in the crowded cell. Schematic lengths."""

import math

import numpy as np

from _c1_04 import PROTEIN, SMALL, WATER

from bhb.figlib import figure, tint
from bhb.figlib.bio import shape

CODE = "C1"

D_WATER, D_CELL = 87.0, 7.7      # the diffusion of a large protein, micrometre^2/s: water [@elowitz1999] vs the cell
SLOW = 1 / math.sqrt(10)      # a tenfold slower walk covers about 1/sqrt(10) ~ 0.32 of the distance in one time
L = 5.0      # the half width of a panel


def walk(seed, n=520):
    """A random walk of n unit steps from the origin, as points."""
    rs = shape.rng("crowd", seed)
    step = rs.normal(size=(n, 2))
    return np.vstack([[0, 0], np.cumsum(step, axis=0)])


def reach(pts):
    return float(np.hypot(pts[:, 0], pts[:, 1]).max())


@figure("c1-04-crowd-diffusion", size=(4.7, 3.0), panels=2,
        alt="Two panels at the same scale. Left, water: a thin crooked path from a start dot wanders far across the "
            "panel. Right, cytoplasm: the same walk is hemmed in by many grey shapes of big molecules and stays near "
            "the start. A second, lighter path of a small molecule threads the gaps between the shapes and reaches "
            "almost as far as the water path.")
def crowd_diffusion(water, cell):
    assert abs(SLOW - 0.32) < 0.01 and abs(D_WATER / D_CELL - 11.3) < 0.3     # about ten times slower, about 1/3 as far

    base = walk(1)
    k = 4.3 / reach(base)        # fit the open water walk into the panel
    big = base * k               # the large molecule in open water
    hemmed = base * (k * SLOW)   # the same walk, about one third as far, in the cell
    small = walk(2)
    small = small * (3.7 / reach(small))     # a small molecule threads the gaps and reaches almost as far

    _frame(water, r"\text{water}")
    water.path(big, color=PROTEIN, width=0.6)
    water.point((0, 0), color="ink", r=2.0)
    water.text((big[-1, 0], big[-1, 1]), r"\text{a large protein}", pos="above", color=PROTEIN)

    _frame(cell, r"\text{cytoplasm}")
    _obstacles(cell)
    cell.path(small, color=tint(SMALL, 0.35), width=0.5)
    cell.path(hemmed, color="accent", width=0.7)
    cell.point((0, 0), color="ink", r=2.0)
    cell.text((hemmed[-1, 0], hemmed[-1, 1] - 0.3), r"\text{hemmed in}", pos="below", color="accent")
    cell.text((small[-1, 0], small[-1, 1]), r"\text{a small molecule}", pos="right", color=SMALL)


def _frame(c, title):
    c.polygon([(-L, -L), (L, -L), (L, L), (-L, L)], color="muted", width=0.6)
    c.text((0, L + 0.7), title, pos="center", color="ink")


def _obstacles(c):
    """Grey shapes of big molecules that fill the cell panel and leave narrow gaps."""
    square = np.array([(-L, -L), (L, -L), (L, L), (-L, L)], float)
    room = shape.Room(square, cell=0.22, margin=0.1)
    rs = shape.rng("obstacles")
    for i in range(80):
        r = rs.uniform(0.45, 0.95)
        pts = room.fit(lambda at, r=r, i=i: shape.place(shape.blob(r, rough=0.2, rs=shape.rng("ob", i), n=18), at=at),
                       rs, margin=0.12)
        if pts is not None:
            c.polygon(pts, fill=tint(PROTEIN, 0.86), color="muted", width=0.4)
