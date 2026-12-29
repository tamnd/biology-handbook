"""M2, Chapter 9, fig:m2-09-opening-plate. Twelve hours without food in cubes of one gram of glucose.

4.7 g in an hour is the use of a brain of 1,400 g at rest (ex:m2-09-empty-the-blood); 4 g is the glucose of the blood."""

import numpy as np
from _m2_09 import BACK, cube, drop, inch, lines, moon, sun, tint
from bhb.figlib import MARK, figure


def bowl(c, p):
    x, y = p
    c.path([(x + 0.22 * np.cos(t), y + 0.02 + 0.13 * np.sin(t)) for t in np.radians(np.linspace(0, 180, 24))],
           closed=True, fill="white", color="ink", width=0.8)
    for dx, dy in ((-0.12, 0.05), (-0.05, 0.10), (0.03, 0.06), (0.10, 0.09), (0.14, 0.04), (-0.02, 0.04)):
        c.segment((x + dx - 0.015, y + dy), (x + dx + 0.015, y + dy + 0.012), width=0.7, color="muted")
    c.path([(x + 0.24 * np.cos(t), y + 0.02 + 0.22 * np.sin(t)) for t in np.radians(np.linspace(180, 360, 24))],
           closed=True, fill=tint("series1", 0.6), color="ink", width=0.9)
    c.path([(x - 0.09, y - 0.215), (x + 0.09, y - 0.215)], width=1.6)


@figure("m2-09-opening-plate", size=(5.29, 2.35),
        alt="A night as a line of twelve hours, from a bowl of rice to a sun, with a moon above the middle. On each hour"
            " stands a stack of four sugar cubes and a piece of a fifth. At each end four cubes lie in a red drop.")
def draw(c):
    inch(c)
    c.rounded_rect(0.62, -0.03, 4.60, 1.62, 0.1, fill=tint("#1E2A5A", 0.86), color=None, layer=BACK)
    a, x0, pitch = 0.17, 0.70, 0.326
    for k in range(12):
        x = x0 + k * pitch
        for n in range(4):
            cube(c, (x, 0.03 + n * a), a)
        cube(c, (x, 0.03 + 4 * a), a, 0.7)
    c.segment((0.62, 0.0), (4.60, 0.0), width=1.0)
    for x in (0.27, 4.95):
        drop(c, (x, 0.29), 0.27)
        for dx, dy in ((-0.17, 0.12), (0.0, 0.12), (-0.17, 0.29), (0.0, 0.29)):
            cube(c, (x + dx, dy), 0.145)
    bowl(c, (0.29, 1.25))
    sun(c, (4.95, 1.27), 0.13)
    moon(c, (2.60, 1.32), 0.18)
    for x, y in ((1.05, 1.42), (1.55, 1.15), (1.95, 1.45), (3.25, 1.42), (3.70, 1.17), (4.25, 1.40)):
        c.circle((x, y), 0.014, fill="#F3E3A2", color="ink", width=0.3, layer=MARK)
    lines(c, (0.27, -0.10), "blood|evening", pos="below", gap=0)
    lines(c, (4.95, -0.10), "blood|morning", pos="below", gap=0)
    lines(c, (2.61, -0.10), "what the brain uses in each of twelve hours:|four cubes and a piece, 4.7 grams", pos="below", gap=0)
