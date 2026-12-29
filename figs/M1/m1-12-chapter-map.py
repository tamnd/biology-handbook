"""M1, Chapter 12, fig:m1-12-chapter-map. The six stops of the chapter."""

import numpy as np
from _m1_12 import ENZ, MINUS, PLUS, POLAR, SUB, chapter_map, inch
from bhb.figlib import figure, tint


def tools(p, col):
    p.spline([(-0.20, -0.14), (-0.10, -0.16), (0.10, -0.16), (0.20, -0.14)], color=ENZ, width=2.2)
    p.path([(-0.04, -0.15), (-0.04, 0.0)], color=ENZ, width=1.2)
    p.circle((-0.04, 0.03), 0.07, fill=PLUS, color=ENZ, width=0.8)
    p.arrow((0.0, 0.10), (0.10, 0.17), color="ink", width=0.8)
    p.label((0.17, 0.19), r"\mathrm{H}", pos="center", size="footnotesize")


def burst(p, col):
    p.path([(-0.19, 0.19), (-0.19, -0.17), (0.21, -0.17)], color="ink", width=0.7)
    t = np.linspace(0, 1, 40)
    p.path([(-0.19 + 0.39 * u, -0.17 + 0.17 * (1 - np.exp(-14 * u)) + 0.15 * u) for u in t], color=col, width=1.5)


def triad(p, col):
    for x, f, s in ((-0.17, MINUS, "-"), (0.0, PLUS, ""), (0.17, POLAR, "")):
        p.circle((x, 0), 0.072, fill=f, color=ENZ, width=0.8)
        if s:
            p.label((x, 0), s, pos="center")


def out(p, col):
    for x, h in ((-0.15, 0.32), (0.0, 0.19), (0.15, 0.07)):
        p.path([(x - 0.05, -0.16), (x + 0.05, -0.16), (x + 0.05, h - 0.16), (x - 0.05, h - 0.16)], closed=True,
               color=ENZ, fill=tint(ENZ, 0.4), width=0.7)


def more(p, col):
    for x in (-0.16, 0.0, 0.16):
        r = 0.072
        p.path([(x + r * np.cos(a), 0.10 + r * np.sin(a)) for a in np.arange(6) * np.pi / 3], closed=True, color=SUB,
               fill=tint(SUB, 0.7), width=0.9)
    p.circle((0, -0.12), 0.085, fill=tint("ink", 0.8), color="ink", width=0.8)
    p.label((0, -0.12), "2+", pos="center", size="footnotesize")


def breath(p, col):
    for y in (0.17, -0.17):
        p.path([(-0.28, y), (0.28, y)], color="wall", width=1.4)
    p.spline([(-0.15, 0.09), (0.0, 0.055), (0.15, 0.09), (0.19, 0.0), (0.15, -0.09), (0.0, -0.055), (-0.15, -0.09),
              (-0.19, 0.0)], closed=True, color="energy", fill=tint("energy", 0.5), width=0.9)


@figure("m1-12-chapter-map", size=(5.29, 1.4),
        alt="A row of six round pictures joined by arrows. The tools: a side chain with a proton. The burst: a curve"
            " that jumps and then climbs slowly. The triad: three small shapes in a row. Take a part out: three bars"
            " of falling height. Two more enzymes: a chain of sugar rings and a zinc ion. One breath: a red blood"
            " cell in a narrow vessel.")
def draw(c):
    inch(c)
    chapter_map(c, [("the tools", tools), ("the burst", burst), ("the triad", triad), ("take a|part out", out),
                    ("two more|enzymes", more), ("one|breath", breath)], width=5.2)
