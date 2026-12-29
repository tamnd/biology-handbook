"""A2, Chapter 14, fig:a2-14-summary (summary). The chapter in three panels: the fluid, the two loops, the acid."""

import numpy as np
from _a2_14 import BLOOD, FLUID, MEDULLA, SALT, STRONG, WALL, WATER, ball, box, drop, head, pipe, say, w, winding

from bhb.figlib import figure, tint

W, H = w(1), 3.0


def ring(c, x, y, r, color, words):
    """A loop of three stations: words at the top, at the lower right and at the lower left."""
    for a, b in ((52, -8), (-52, -128), (188, 128)):
        t = np.radians(np.linspace(a, b, 24))
        c.path([(x + r * np.cos(v), y + r * np.sin(v)) for v in t], color=color, width=2.2, arrow="->")
    say(c, x, y + r, words[0])
    say(c, x + 0.42, y - r * 0.62, words[1])
    say(c, x - 0.50, y - r * 0.62, words[2])


@figure("a2-14-summary", size=(W, H), aspect="equal",
        alt="Three panels. The fluid: a filter, a coil, a hairpin and a drain with 180 litres at the start and 1.5 litres at the end. "
            "The two loops: a small circle for water with the words brain, vasopressin and doors, and a small circle for salt with the words kidney, aldosterone and pumps. The acid: three rows for buffer, breath and kidney with a second, minutes and days.")
def summary(c):
    c.view(0, W, 0, H)
    for x in (1.66, 3.60):
        c.path([(x, 0.05), (x, H - 0.05)], color="muted", width=0.6)
    # the fluid
    head(c, 0.80, H - 0.12, "The fluid")
    box(c, 0.04, 0.10, 1.56, 1.36, MEDULLA, None)
    tube = np.vstack([[(0.34, 2.16), (0.34, 1.84)], [(0.41 - 0.07 * np.cos(v), 1.84 - 0.07 * np.sin(v)) for v in np.linspace(0, np.pi, 14)][1:],
                      winding(0.48, 1.98, 0.14, 0.42, 4, down=False), [(0.90, 0.62)],
                      [(0.99 - 0.09 * np.cos(v), 0.62 - 0.09 * np.sin(v)) for v in np.linspace(0, np.pi, 14)], [(1.08, 1.86)],
                      [(1.20 - 0.12 * np.cos(v), 1.86 + 0.12 * np.sin(v)) for v in np.linspace(0, np.pi, 14)], [(1.32, 0.42)]])
    pipe(c, tube, 0.095)
    c.path([(1.32, 1.20), (1.32, 0.42)], color=STRONG, width=0.095 * 72 - 1.8)
    c.polygon(drop(1.32, 0.29, 0.045), fill=STRONG, color=WALL, width=0.7)
    c.spline([(0.05, 2.62), (0.20, 2.60), (0.30, 2.46), (0.32, 2.38)], color=BLOOD, width=2.6)
    ball(c, 0.34, 2.28, 0.17, loops=7, thick=1.6)
    c.path([(0.34, 2.13), (0.34, 2.06)], color=FLUID, width=0.095 * 72 - 1.8)
    say(c, 0.58, 2.40, "180 L", pos="right", gap=0)
    say(c, 0.78, 0.26, r"1.5 L")
    # the two loops
    m = 2.63
    head(c, m, H - 0.12, "The two loops")
    for y, name, col, words in ((2.02, "water", WATER, ("brain", "vasopressin", "doors")), (0.78, "salt", SALT, ("kidney", "aldosterone", "pumps"))):
        ring(c, m, y, 0.46, col, words)
        say(c, m, y + 0.02, name)
    # the acid
    m = 4.44
    head(c, m, H - 0.12, "The acid")
    ink = tint("energy", 0.60)
    for k, (what, when, size) in enumerate((("buffer", "a second", 0.16), ("breath", "minutes", 0.62), ("kidney", "days", 1.50))):
        y = 2.34 - 0.82 * k
        say(c, 3.74, y + 0.10, what, pos="right", gap=0)
        say(c, W - 0.06, y + 0.10, when, pos="left", gap=0)
        box(c, 3.74, y - 0.22, 3.74 + size, y - 0.06, ink, "ink", 0.8)
