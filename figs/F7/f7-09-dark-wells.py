"""F7, Chapter 9, fig:f7-09-dark-wells. 210 molecules in 200 wells, and the way back from the dark share to the mean."""

import math

import numpy as np
from _f7_09 import CODE, DARK, GLOW, frame, inch, say, wells  # noqa: F401
from bhb.figlib import figure

COLS, ROWS, STEP = 20, 10, 0.153
SPOTS = {1: ((0, 0),), 2: ((-1, 0), (1, 0)), 3: ((-1, -0.7), (1, -0.7), (0, 1)), 4: ((-1, -1), (1, -1), (-1, 1), (1, 1))}


@figure(
    "f7-09-dark-wells",
    size=(5.33, 2.6),
    alt=(
        "Panel a: a field of 200 small round wells with molecules thrown in by a program, in the mean 1.05 for each well. "
        "Wells with one or more molecules are bright, and some hold two, three or four points. 70 wells are dark and empty. "
        "Panel b: the share of dark wells against the mean number of molecules in a well. The curve falls from 1 towards 0. "
        "A dashed path goes from a share of 0.35 across to the curve and down to 1.05."
    ))
def dark_wells(c):
    inch(c)
    count = wells(210, COLS * ROWS, 70, 4)
    print("dark", (count == 0).sum(), "bright", (count > 0).sum(), "sum", count.sum(), np.bincount(count))
    y0 = 0.14
    for i, k in enumerate(count):
        x, y = (i % COLS) * STEP, y0 + (i // COLS) * STEP
        c.circle((x, y), 0.066, n=40, fill=DARK if k == 0 else GLOW, color="muted", width=0.5)
        for u, v in SPOTS.get(int(k), ()):
            c.point((x + 0.026 * u, y + 0.026 * v), color="ink", r=0.95)
    say(c, -0.07, 1.88, "(a) 200 wells, 210 molecules", pos="right", gap=0)
    c.circle((0, -0.17), 0.066, fill=DARK, color="muted", width=0.5)
    say(c, 0.13, -0.17, "70 dark", pos="right", gap=0)
    c.circle((1.2, -0.17), 0.066, fill=GLOW, color="muted", width=0.5)
    say(c, 1.33, -0.17, "130 bright", pos="right", gap=0)
    b = frame(c, 3.5, 0, 1.62, 1.68, (0, 3.2), (0, 1.05), (0, 1, 2, 3), (0, 0.35, 0.5, 1))
    c.polyline([b(m, math.exp(-m)) for m in np.linspace(0, 3.15, 80)], color="series1", width=1.5)
    m = -math.log(0.35)
    c.polyline([b(0, 0.35), b(m, 0.35)], width=1.0, dash="dashed")
    c.arrow(b(m, 0.35), b(m, 0.01), width=1.0)
    c.point(b(m, 0.35), color="series1", r=2.4)
    c.text((b(m, 0)[0], 0.27), "$1.05$", pos="right", gap=3)
    c.text(b(0.75, 0.6), "$e^{-m}$", pos="right", color="series1")
    say(c, 4.31, -0.36, "molecules in a well")
    say(c, 3.2, 1.88, "(b) share of dark wells", pos="right", gap=0)
