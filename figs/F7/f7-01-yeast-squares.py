"""F7, Chapter 1, fig:f7-01-yeast-squares. The counts of Student (1907): a field of 400 squares, and the columns."""

import numpy as np
from _f7_01 import CODE, frame, inch, say  # noqa: F401
from bhb.figlib import figure, tint

SEEN = (0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2, 2)  # squares with 0, 1, 2, ... 12 cells
CHANCE = (4, 17, 41, 63, 74, 70, 54, 36, 21, 11, 5, 2, 1)
SIDE = 0.115  # inches for one square


@figure(
    "f7-01-yeast-squares",
    size=(5.33, 2.9),
    alt=(
        "Panel a: a field of 20 times 20 squares with dots for cells. Panel b: columns show how many squares held 0 to "
        "12 cells: 0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2, 2. Points close to their tops mark what chance "
        "gives."
    ))
def squares(c):
    inch(c)
    rng = np.random.default_rng(1907)
    counts = np.repeat(np.arange(13), SEEN)
    assert len(counts) == 400 and counts.sum() == 1872
    rng.shuffle(counts)
    pts, full = [], 20 * SIDE
    for k, n in enumerate(counts):
        here = []
        while len(here) < n:
            p = rng.uniform(0.1, 0.9, 2)
            if all(np.hypot(*(p - q)) > 0.17 for q in here):
                here.append(p)
        pts += [((k % 20 + p[0]) * SIDE, (k // 20 + p[1]) * SIDE) for p in here]
    c.stipple(pts, 0.0125, color="ink")
    for k in range(21):
        w = 0.9 if k in (0, 20) else 0.4
        c.segment((k * SIDE, 0), (k * SIDE, full), color="muted", width=w)
        c.segment((0, k * SIDE), (full, k * SIDE), color="muted", width=w)
    say(c, full / 2, full + 0.16, "(a) 400 squares, 1,872 cells")
    x0, wide = 2.85, 2.3
    at = frame(c, x0, 0, wide, full, (-0.6, 12.6), (0, 95), (), (0, 20, 40, 60, 80))
    for k in range(0, 13, 2):
        c.label(at(k, 0), f"{k}", pos="below", gap=3, size="footnotesize", tick=True)
    for k, n in enumerate(SEEN):
        if n:
            c.polygon([at(k - 0.4, 0), at(k + 0.4, 0), at(k + 0.4, n), at(k - 0.4, n)], fill=tint("muted", 0.6), color="muted", width=0.7)
    for k, n in enumerate(CHANCE):
        c.point(at(k, n), color="accent", r=2.0)
    say(c, x0 + wide / 2, full + 0.16, "(b) squares with so many cells")
    say(c, x0 + wide / 2, -0.32, "cells in a square")
    y = at(0, 82)[1]
    c.point((x0 + 1.32, y), color="accent", r=2.0)
    say(c, x0 + 1.42, y, "by chance", pos="right", gap=0)
    c.polygon([(x0 + 1.26, y - 0.26), (x0 + 1.38, y - 0.26), (x0 + 1.38, y - 0.14), (x0 + 1.26, y - 0.14)], fill=tint("muted", 0.6), color="muted", width=0.7)
    say(c, x0 + 1.42, y - 0.2, "counted", pos="right", gap=0)
