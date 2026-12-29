"""F7, Chapter 7, fig:f7-07-three-shapes. One ring of DNA in three shapes, and its three bands."""

import math

import numpy as np
from _f7_07 import CODE, RULER, ends, glow, inch, rows, slab, way, well  # noqa: F401
from bhb.figlib import figure

TRUE = 4000
SEEMS = {"open": 6500, "straight": 4000, "wound": 2300}


def two(c, pts, gap=0.022):
    c.path(pts, color="dna", width=2.4)


@figure(
    "f7-07-three-shapes",
    size=(5.3, 3.2),
    alt=(
        "Left, a dark gel with four lanes. The size ladder has seven bands. The lane of whole rings has two bands, a weak upper and "
        "a strong lower one. The next lane has three bands: the same two and one between them. The lane where all "
        "rings are cut once has only this middle band. Lines lead from the three bands to three drawings: an open "
        "ring at the top, a straight thread in the middle, and a ring wound up on itself at the bottom."
    ))
def shapes(c):
    inch(c)
    top, low, wide = 0.0, -2.5, 0.62
    slab(c, 0, 4 * wide, top, low)

    def y(d):
        return top - 0.1 - (top - low - 0.1) * d / 58

    seen = [
        [(way(p), s) for p, s in RULER],
        [(way(SEEMS["open"]), 0.4), (way(SEEMS["wound"]), 1.0)],
        [(way(SEEMS["open"]), 0.6), (way(TRUE), 0.75), (way(SEEMS["wound"]), 0.65)],
        [(way(TRUE), 1.0)],
    ]
    for k, (name, bands) in enumerate(zip(("size|ladder", "whole|rings", "some|cut", "all cut|once"), seen, strict=True)):
        x = wide * (k + 0.5)
        rows(c, x, top + 0.12, name)
        well(c, x, top, 0.44)
        for d, s in bands:
            glow(c, x, y(d), s, 0.44)
    right = 4 * wide
    x = 3.62
    spots = {"open": -0.32, "straight": -1.16, "wound": -1.98}
    names = {"open": "open|circle", "straight": "straight|piece", "wound": "wound-up|ring"}
    for kind, yy in spots.items():
        c.polyline([(right + 0.04, y(way(SEEMS[kind]))), (right + 0.24, y(way(SEEMS[kind]))), (x - 0.5, yy)], color="muted", width=0.8)
        rows(c, 4.16, yy - 0.08, names[kind], pos="right")
    t = np.linspace(0, 2 * math.pi, 60)
    c.path(np.stack([x + 0.36 * np.cos(t), spots["open"] + 0.36 * np.sin(t)], axis=1), color="dna", width=2.4)
    c.segment((x - 0.42, spots["straight"]), (x + 0.42, spots["straight"]), color="dna", width=2.4)
    s = np.sin(np.linspace(-math.pi / 2, math.pi / 2, 160))
    for sign in (1, -1):
        u = sign * 0.095 * np.cos(2.5 * math.pi * (s + 1)) * np.sqrt(1 - s**16)
        c.path(np.stack([x + 0.42 * s, spots["wound"] + u], axis=1), color="dna", width=2.2)
    ends(c, -0.2, top - 0.1, low + 0.1)
    c.arrow((-0.2, top - 0.28), (-0.2, low + 0.28), color="muted", width=1.0)
