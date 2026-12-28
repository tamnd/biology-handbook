"""C1, Chapter 4, fig:across-scales. The same mixture, water and a crowd of big molecules, from a molecule to a world."""

import numpy as np

from _c1_kit import Part, inches
from _c1_04 import PROTEIN, WATER

from bhb.figlib import FULL, figure, tint
from bhb.figlib.bio import not_to_scale, shape

CODE = "C1"

WATER_PCT = 60     # a human body is about 60 percent water


def blobs(c, at, n, seed, r=0.5, spread=(1.8, 1.8)):
    """`n` big molecules round `at` that do not lie on each other."""
    rs = shape.rng(seed)
    put = []
    while len(put) < n:
        p = np.asarray(at, float) + rs.uniform(-1, 1, 2) * spread
        if all(np.hypot(*(p - q)) > 2.1 * r for q in put):
            put.append(p)
            c.polygon(shape.place(shape.blob(r, rough=0.2, rs=shape.rng(seed, len(put)), n=16), at=p),
                      fill=tint(PROTEIN, 0.6), color="ink", width=0.35)


def _protein(c):
    c.polygon(shape.blob(1.1, rough=0.18, rs=shape.rng("prot"), n=22), fill=tint(PROTEIN, 0.55), color="ink", width=0.5)
    for i in range(30):
        a, rad = 2 * np.pi * i / 15, 1.65 if i < 15 else 2.25
        c.circle((rad * np.cos(a + 0.2 * (i // 15)), rad * np.sin(a + 0.2 * (i // 15))), 0.14, fill=tint(WATER, 0.2),
                 color=WATER, width=0.25)


def _bacterium(c):
    c.polygon(shape.place(shape.capsule(5.0, 2.9), at=(0, 0)), fill=tint(WATER, 0.35), color="ink", width=0.5)
    blobs(c, (0, 0), 12, "bact", r=0.36, spread=(1.8, 0.95))


def _cell(c):
    c.circle((0, 0), 2.6, fill=tint(WATER, 0.35), color="ink", width=0.5)
    blobs(c, (-1.1, 0.5), 5, "left", r=0.28, spread=(0.8, 1.3))
    blobs(c, (0.5, -1.6), 5, "low", r=0.28, spread=(1.3, 0.5))
    room = shape.place(shape.blob(1.05, rough=0.08, rs=shape.rng("room"), n=16), at=(0.9, 0.5))
    c.polygon(room, fill=tint(WATER, 0.15), color="ink", width=0.5)      # the nucleus
    blobs(c, (0.9, 0.5), 4, "hroom", r=0.26, spread=(0.5, 0.5))


def _person(c):
    c.circle((0, 1.75), 0.48, fill=tint(WATER, 0.25), color="ink", width=0.5)
    right = [(0.2, 1.3), (0.75, 1.1), (1.15, -0.3), (0.85, -0.4), (0.6, 0.45), (0.55, -0.5), (0.5, -2.45), (0.12, -2.45),
             (0.05, -0.75)]
    c.polygon(right + [(-x, y) for x, y in reversed(right)], fill=tint(WATER, 0.25), color="ink", width=0.5)


def _land(c):
    ground = -0.9
    c.segment((-2.82, ground), (2.82, ground), color="ink", width=0.7)
    c.polygon([(-1.4, ground), (-1.0, ground), (-1.1, 0.5), (-1.3, 0.5)], fill=tint("membrane", 0.4), color="ink", width=0.4)
    c.circle((-1.2, 1.0), 0.85, fill=tint("plastid", 0.5), color="ink", width=0.5)
    c.spline([(0.1, ground), (0.5, -1.5), (1.3, -1.65), (2.0, -1.45), (2.3, ground)], color=WATER, width=0.5, closed=True,
             fill=tint(WATER, 0.15))      # a pond
    for x in (-0.3, 0.0, 0.3):
        c.segment((x, ground), (x + 0.12, ground + 0.6), color="plastid", width=0.9)      # grass


@figure("c1-04-across-scales", size=(FULL, 1.95), alt="Five stops on a line of sizes, left to right, not to scale. A single folded protein with its water "
            "coat. The crowded cytoplasm of a bacterium. A human cell with the same crowd inside one of its rooms. A "
            "whole human body marked about sixty percent water. A landscape of living things marked mostly water. "
            "Water is a pale fill at every stop and the big molecules are darker shapes.")
def across_scales(c):
    assert WATER_PCT == 60
    inches(c, FULL, 1.95)
    xs = [0.5 + 1.045 * i for i in range(5)]
    y = 1.08
    c.segment((xs[0], y), (xs[-1], y), color="muted", width=0.5)
    names = (r"\text{one protein}", r"\text{a bacterium}", r"\text{a human cell}", r"\text{a human body}",
             r"\text{living things}")
    for i, (x, draw, name) in enumerate(zip(xs, (_protein, _bacterium, _cell, _person, _land), names)):
        c.circle((x, y), 0.46, fill=tint(WATER, 0.5), color=WATER, width=0.5)     # the pale water behind every stop
        draw(Part(c, (x, y), 0.46 / 3))
        c.text((x, y - 0.5), name, pos="below", color="ink")
        if i > 2:
            words = r"\text{about } 60\%\ \text{water}" if i == 3 else r"\text{mostly water}"
            c.text((x, y + 0.5), words, pos="above", color=WATER)
    not_to_scale(c, (5.16, 0.13), pos="left")
