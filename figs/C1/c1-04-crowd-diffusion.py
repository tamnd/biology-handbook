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


def crowded_walk(seed, step, n, polys, wide=0.0):
    """A walk of n steps that stays in the panel and never enters a big molecule: a step into one is not taken."""
    rs = shape.rng("crowded", seed)
    polys = [shape.offset(p, wide) if wide else p for p in polys]
    at, out = np.zeros(2), [np.zeros(2)]
    for d in rs.normal(size=(n, 2)) * step:
        way = at + np.outer([0.25, 0.5, 0.75, 1.0], d)
        if np.abs(way).max() < L - 0.1 and not any(shape.inside(p, way).any() for p in polys):
            at = way[-1]
        out.append(at)
    return np.array(out)


def reach(pts):
    return float(np.hypot(pts[:, 0], pts[:, 1]).max())


def _obstacles(c):
    """Shapes of big molecules that fill the cell panel and leave narrow gaps. Gives their outlines."""
    square = np.array([(-L, -L), (L, -L), (L, L), (-L, L)], float)
    room = shape.Room(square, cell=0.22, margin=0.1)
    room.take(shape.blob(0.55, n=16), margin=0.05)      # the start stays free
    rs = shape.rng("obstacles")
    out = []
    for i in range(80):
        r = rs.uniform(0.45, 0.95)
        pts = room.fit(lambda at, r=r, i=i: shape.place(shape.blob(r, rough=0.2, rs=shape.rng("ob", i), n=18), at=at),
                       rs, margin=0.12)
        if pts is not None:
            c.polygon(pts, fill=tint(PROTEIN, 0.86), color="muted", width=0.4)
            out.append(pts)
    return out


@figure("c1-04-crowd-diffusion", size=(4.7, 2.75), panels=2,
        alt="Two panels at the same scale. Left, water: a thin crooked path from a start dot wanders far across the "
            "panel. Right, cytoplasm: the same walk is hemmed in by many grey shapes of big molecules and stays near "
            "the start. A second, lighter path of a small molecule threads the gaps between the shapes and reaches "
            "almost as far as the water path.")
def crowd_diffusion(water, cell):
    assert abs(SLOW - 0.32) < 0.01 and abs(D_WATER / D_CELL - 11.3) < 0.3     # about ten times slower, about 1/3 as far
    base = walk(1)
    k = 4.3 / reach(base)        # fit the open water walk into the panel
    big = base * k               # the large molecule in open water
    for c, title in ((water, r"\text{water}"), (cell, r"\text{cytoplasm}")):
        c.view(-L - 0.2, L + 0.2, -L - 1.3, L + 1.2)
        c.polygon([(-L, -L), (L, -L), (L, L), (-L, L)], color="muted", width=0.6)
        c.text((0, L + 0.1), title, pos="above", color="ink")
    water.path(big, color=PROTEIN, width=0.6)
    water.point((0, 0), color="ink", r=2.0)
    water.text((0, -L), r"\text{a large protein}", pos="below", color=PROTEIN)
    polys = _obstacles(cell)
    small = crowded_walk(0, 3 * 0.085, 520, polys)      # it threads the gaps and reaches almost as far as in water
    hemmed = crowded_walk(2, 3 * 0.085 * SLOW, 520, polys, wide=0.12)      # the large one, held by its neighbours
    assert 2.8 < reach(small) < 4.9 and reach(hemmed) < 0.45 * reach(big)
    cell.path(small, color=SMALL, width=0.5)
    cell.path(hemmed, color="accent", width=0.8)
    cell.point((0, 0), color="ink", r=2.0)
    cell.text((-L, -L), r"\text{hemmed in}", pos="below right", color="accent", gap=3)
    cell.text((L, -L), r"\text{a small molecule}", pos="below left", color=SMALL, gap=3)
