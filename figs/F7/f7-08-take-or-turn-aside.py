"""F7, Chapter 8, fig:f7-08-take-or-turn-aside. A dye takes light in; cells send it aside."""

import numpy as np
from _f7_08 import CODE, GLASS, PALE, RED, head, inch, say, water  # noqa: F401
from bhb.figlib import figure


def frame(c, x, fill):
    c.rounded_rect(x, 0, x + 0.8, 1.35, 0.02, fill=fill, color=GLASS, width=1.2)
    c.rounded_rect(x + 1.16, 0.42, x + 1.3, 0.93, 0.03, fill=PALE, color="ink", width=1.0)


def ray(c, pts, tip=True):
    c.polyline(pts[:-1] if len(pts) > 2 else pts, color=RED, width=1.1)
    if tip:
        c.arrow(pts[-2], pts[-1], color=RED, width=1.1)


@figure(
    "f7-08-take-or-turn-aside",
    size=(5.29, 2.3),
    alt=(
        "Three cups, each with a small detector on the right. Panel a, a dye: five rays enter from the left, three "
        "end at small dots in the liquid and two reach the detector. Panel b, few cells: three rays bend at oval "
        "cells and leave the cup past the detector, two go straight to it. Panel c, many cells: a ray that was "
        "turned aside meets a second cell and is turned back to the detector."
    ))
def take_or_turn_aside(c):
    inch(c)
    # a: a dye
    frame(c, 0.25, water(0.25))
    for y, end in ((0.5, 0.62), (0.59, None), (0.68, 0.85), (0.77, None), (0.86, 0.5)):
        if end:
            c.segment((0, y), (end, y), color=RED, width=1.1)
            c.circle((end + 0.03, y), 0.035, fill="ink", color="ink", width=0.3)
        else:
            c.arrow((0, y), (1.4, y), color=RED, width=1.1)
    for x, y in ((0.45, 0.2), (0.8, 0.25), (0.6, 1.0), (0.9, 1.05), (0.42, 1.15), (0.95, 0.45)):
        c.circle((x, y), 0.03, fill="ink", color="ink", width=0.3)

    def cell(x, y, t):
        u = np.linspace(0, 2 * np.pi, 24, endpoint=False)
        p = np.stack([0.095 * np.cos(u), 0.045 * np.sin(u)], axis=1)
        r = np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
        c.spline(p @ r + (x, y), closed=True, fill="#F1E7CF", color="ink", width=0.8)

    # b: few cells
    o = 1.84
    frame(c, o + 0.25, "#F8F8F4")
    for y in (0.59, 0.77):
        c.arrow((o, y), (o + 1.4, y), color=RED, width=1.1)
    for y, x, to in ((0.5, 0.55, (1.3, 0.05)), (0.68, 0.72, (1.32, 1.15)), (0.86, 0.45, (1.0, 1.55))):
        ray(c, [(o, y), (o + x, y), (o + to[0], to[1])])
        cell(o + x, y, 0.5 * x)
    # c: many cells
    o = 3.68
    frame(c, o + 0.25, "#EFEBDF")
    c.arrow((o, 0.59), (o + 1.4, 0.59), color=RED, width=1.1)
    ray(c, [(o, 0.77), (o + 0.5, 0.77), (o + 0.72, 1.08), (o + 1.4, 0.84)])
    ray(c, [(o, 0.5), (o + 0.45, 0.5), (o + 1.2, 0.05)])
    ray(c, [(o, 0.86), (o + 0.38, 0.86), (o + 0.9, 1.55)])
    ray(c, [(o, 0.68), (o + 0.8, 0.68), (o + 1.32, 1.3)])
    for x, y, t in ((0.5, 0.77, 0.6), (0.72, 1.08, 2.2), (0.45, 0.5, 0.2), (0.38, 0.88, 1.2), (0.8, 0.68, 1.0), (0.42, 0.18, 0.4),
                    (0.68, 0.18, 2.0), (0.93, 0.42, 1.1), (0.4, 1.2, 0.1), (0.92, 1.2, 1.4)):
        cell(o + x, y, t)
    for x, words in ((0.65, r"(a)~dye"), (2.49, r"(b)~few cells"), (4.33, r"(c)~many cells")):
        say(c, x, -0.2, words)
