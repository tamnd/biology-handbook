"""C1, Chapter 7, fig:across-scales (08-across-scales.md). Five stops on a line: a virus (a ring of genes, no cell), a
bacterium (its DNA looped free, no nucleus), a yeast cell (a small walled nucleus), a human cell (a large nucleus of
folded chromosomes), and a fern cell (a huge nucleus holding about fifty times the human length). Under each, the DNA
thread length as a round word. The length does not track how complex the living thing looks. Not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import FULL, figure, tint
from _c1_07 import DNA, SKIN, read_genomes, thread_length_m


CODE = "C1"
XS = (-10.0, -5.0, 0.0, 5.0, 10.0)

# A check that the round words match numbers.yaml: both sets of the human and the fern genome.
_g = read_genomes()
assert 1.9 < 2 * thread_length_m(_g["human-genome"]) < 2.2       # about 2 m
assert 100 < 2 * thread_length_m(_g["largest-known-genome"]) < 115  # about 100 m


def folded(c, at, r, k, long):
    """k short folded chromosomes that lie apart in a nucleus of radius r."""
    rng = np.random.RandomState(k)
    put = []
    while len(put) < k:
        a, rad = rng.rand() * 2 * np.pi, (r - 0.6 * long) * np.sqrt(rng.rand())
        p = np.array([at[0] + rad * np.cos(a), at[1] + rad * np.sin(a)])
        if all(np.hypot(*(p - q)) > 0.85 * long for q in put):
            put.append(p)
            b = rng.rand() * np.pi
            d = long / 2 * np.array([np.cos(b), np.sin(b)])
            n = 0.16 * np.array([-d[1], d[0]])
            c.spline([p - d, p + n, p + d], color=DNA, width=1.6)


@figure("c1-07-across-scales", size=(FULL, 2.1),
        alt="Five stops on a line. A virus, a tiny ring of genes with no cell. A bacterium with its DNA looped free, "
            "no nucleus. A yeast cell with a small walled nucleus. A human cell with a large nucleus of folded "
            "chromosomes. A fern cell with a huge nucleus. Under each, the DNA length: a few genes, about one "
            "millimetre, about four millimetres, about two metres, about one hundred metres.")
def across_scales(c):
    inches(c, FULL, 2.1)
    xs = (0.4, 1.34, 2.36, 3.42, 4.6)
    y = 1.38
    # 1: a virus: a coat with six sides and a tiny ring of genes in it, no cell.
    six = np.radians(np.arange(30, 390, 60))
    c.polygon(np.stack([xs[0] + 0.15 * np.cos(six), y + 0.15 * np.sin(six)], axis=1), fill=tint("protein", 0.85),
              color="protein", width=1.0)
    c.circle((xs[0], y), 0.07, color=DNA, width=1.0)
    # 2: a bacterium, its DNA looped free in the cell.
    c.rounded_rect(xs[1] - 0.34, y - 0.17, xs[1] + 0.34, y + 0.17, 0.169, fill=tint(SKIN, 0.92), color=SKIN, width=1.2)
    t = np.linspace(0, 2 * np.pi, 120)
    r = 1 + 0.2 * np.sin(7 * t)
    c.polyline(np.stack([xs[1] + 0.2 * r * np.cos(t), y + 0.09 * r * np.sin(t)], axis=1), color=DNA, width=0.9)
    # 3 to 5: cells with a nucleus.
    c.circle((xs[2], y), 0.36, fill=tint(SKIN, 0.92), color=SKIN, width=1.2)
    c.circle((xs[2], y), 0.4, color="muted", width=1.0)                    # the wall of the yeast
    for x, cell, nucleus, k, long in ((xs[2], 0, 0.15, 3, 0.09), (xs[3], 0.48, 0.28, 8, 0.12), (xs[4], 0.56, 0.44, 26, 0.12)):
        if cell:
            c.circle((x, y), cell, fill=tint(SKIN, 0.92), color=SKIN, width=1.2)
        c.circle((x, y), nucleus, fill="white", color=SKIN, width=1.0)
        folded(c, (x, y), nucleus, k, long)
    c.segment((0, 0.68), (FULL - 0.12, 0.68), color="muted", width=0.8)
    for x, name, long in zip(xs, ("virus", "bacterium", "yeast", "human cell", "fern cell"),
                             ("a few genes", "about 1 mm", "about 4 mm", "about 2 m", "about 100 m")):
        c.segment((x, 0.64), (x, 0.72), color="muted", width=0.8)
        c.text((x, 0.5), name, pos="center")
        c.text((x, 0.3), long, pos="center", color="muted")
    c.label((xs[2], 0.02), r"\itshape not to scale", pos="above", gap=0, math=False, color="muted")
