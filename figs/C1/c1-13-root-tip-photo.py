"""C1, Chapter 13, fig:root-tip-photo. A squashed, stained onion root tip as it looks down a light microscope: a field
of small boxy cells, most in interphase with a round dark nucleus, a few caught in mitosis. This library cannot embed a
raster photograph, so this is a drawing of our own, a schematic stand-in: the mitotic cells, the minority you count,
are marked with small arrows. Schematic, not to scale."""

import math

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_13 import CELL, CHROMO, WALL, nucleus, pair, vee


CODE = "C1"


@figure("c1-13-root-tip-photo", size=(4.0, 2.7),
        alt="A drawing of a squashed onion root tip as a light microscope shows it, stained so chromosomes are"
            " dark. Most cells are small boxes with a dark round nucleus, in interphase. Scattered among them are"
            " cells caught in mitosis: one with a tight row of chromosomes across the middle, one with two"
            " separating groups, one with loose paired rods.")
def root_tip_photo(c):
    inches(c, 4.0, 2.7)
    rs = shape.rng("onion tip")
    high = 0.5
    marked = {(1, 1): "row", (3, 3): "split", (1, 5): "prophase"}
    for j in range(5):
        # The cells of one file, end to end, each with its own length.
        w = rs.uniform(0.8, 1.2, 7)
        ends = np.concatenate([[0], np.cumsum(w)]) / w.sum() * 3.76 + 0.06
        y = 0.27 + (high + 0.01) * j
        for i in range(7):
            x, half = (ends[i] + ends[i + 1]) / 2, (ends[i + 1] - ends[i]) / 2
            kind = marked.get((j, i))
            c.polygon(shape.place(shape.blob(half - 0.012, high / 2 - 0.012, rough=0.02, rs=rs, power=8, n=90), (x, y)),
                      fill=tint("accent", 0.88) if kind else CELL, color="accent" if kind else WALL, width=1.8 if kind else 1.0)
            if kind is None:
                q = (x + rs.uniform(-0.05, 0.05), y + rs.uniform(-0.03, 0.03))
                c.polygon(shape.place(shape.blob(0.135, 0.125, rough=0.03, rs=rs), q), fill=tint(CHROMO, 0.55), color=CHROMO, width=0.7)
                c.circle((q[0] + rs.uniform(-0.05, 0.05), q[1] + rs.uniform(-0.04, 0.04)), 0.03, fill=tint(CHROMO, 0.1), color=None)
            elif kind == "row":
                for v in np.linspace(-0.15, 0.15, 7):
                    pair(c, (x, y + v), 0.075, 90, CHROMO, 0.026, open=0.01, part=0.0)
            elif kind == "split":
                for s in (-1, 1):
                    for v in np.linspace(-0.13, 0.13, 7):
                        vee(c, (x + s * 0.13, y + v), 0.13, s, CHROMO, 0.026)
            else:
                for n in range(8):
                    a, q = 2.4 * n, 0.15 * math.sqrt((n + 0.4) / 8)
                    pair(c, (x + 1.25 * q * math.cos(a), y + q * math.sin(a)), 0.13, rs.uniform(-80, 80), CHROMO, 0.026, open=0.012)
