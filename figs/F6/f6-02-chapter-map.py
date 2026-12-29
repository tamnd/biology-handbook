"""F6, Chapter 2, fig:f6-02-chapter-map. Six stops on a path."""

import math

from _f6_02 import CODE, NEW, code, egg, penguin, sheet, stop, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.2)
XS, YS = (0.9, 2.62, 4.33), (1.95, 0.45)


def flask(c, x, y):
    c.path([(x - 0.08, y + 0.62), (x - 0.08, y + 0.4), (x - 0.27, y), (x + 0.27, y), (x + 0.08, y + 0.4),
            (x + 0.08, y + 0.62)], fill="white", width=1.0)
    c.polygon([(x - 0.18, y + 0.19), (x - 0.27, y), (x + 0.27, y), (x + 0.18, y + 0.19)], fill=tint("ink", 0.8),
              color="ink", width=0.8)
    c.segment((x - 0.11, y + 0.62), (x + 0.11, y + 0.62), width=1.6)


@figure("f6-02-chapter-map", size=SIZE, aspect="equal",
        alt="A path with six numbered stops, each with a small picture. One, a named box with a penguin in it. Two, two"
            " kinds of number, an egg for a count and a ruler for a measure. Three, text, a tag with the letters N1A2."
            " Four, the unit in the name, a flask with a spoon of sugar. Five, one tenth, a ruler whose marks miss an"
            " arrow. Six, a box too small, a box that spills dots over its rim.")
def chapter_map(c):
    sheet(c, *SIZE)
    a, b = YS[0] - 0.0, YS[1] - 0.0
    m, r = 1.42, 0.2                                                           # the middle run and its corners
    path = [(0.1, a)]
    for (x, y), t in (((4.9, a - r), 90), ((4.9, m + r), 0), ((0.3, m - r), 90), ((0.3, b + r), 180)):
        back = x < 1
        turns = [t + 90 * i / 8 if back else t - 90 * i / 8 for i in range(9)]
        path += [(x + r * math.cos(math.radians(u)), y + r * math.sin(math.radians(u))) for u in turns]
    c.path([*path, (5.1, b)], color=tint("ink", 0.8), width=3.0)
    titles = ("a named box", "two kinds of number", "text", "the unit in the name", "one tenth", "a box too small")
    for i, t in enumerate(titles):
        x, y = XS[i % 3], YS[i // 3]
        stop(c, x, y, i + 1)
        words(c, x, y - 0.25, t)
    x, y = XS[0], YS[0] + 0.2                                                  # 1, the penguin in a box
    penguin(c, x, y + 0.1, 0.62)
    c.polygon([(x - 0.33, y), (x + 0.33, y), (x + 0.33, y + 0.34), (x - 0.33, y + 0.34)], fill="white", width=1.1)
    code(c, x, y + 0.17, "bird")
    x = XS[1]                                                                  # 2, a count and a measure
    egg(c, x - 0.5, y + 0.42, 0.95)
    egg(c, x - 0.62, y + 0.2, 0.95)
    egg(c, x - 0.32, y + 0.2, 0.95)
    c.polygon([(x + 0.02, y + 0.12), (x + 0.74, y + 0.12), (x + 0.74, y + 0.36), (x + 0.02, y + 0.36)], fill="white",
              width=1.0)
    for i in range(1, 12):
        c.segment((x + 0.02 + 0.06 * i, y + 0.36), (x + 0.02 + 0.06 * i, y + (0.24 if i % 5 == 0 else 0.29)), width=0.6)
    x = XS[2]                                                                  # 3, a tag
    c.path([(x - 0.42, y + 0.27), (x - 0.27, y + 0.47), (x + 0.42, y + 0.47), (x + 0.42, y + 0.07), (x - 0.27, y + 0.07)],
           closed=True, fill="white", width=1.0)
    c.circle((x - 0.29, y + 0.27), 0.035, color="ink", width=0.8, fill="white")
    c.spline([(x - 0.29, y + 0.27), (x - 0.5, y + 0.35), (x - 0.62, y + 0.55)], width=0.8)
    code(c, x + 0.09, y + 0.27, "\\textquotedbl{}N1A2\\textquotedbl{}")
    x, y = XS[0], YS[1] + 0.17                                                 # 4, a flask and a spoon
    flask(c, x - 0.2, y)
    c.segment((x + 0.3, y + 0.17), (x + 0.6, y + 0.52), width=1.6)
    c.circle((x + 0.24, y + 0.1), 0.095, fill="white", color="ink", width=1.0)
    c.polygon([(x + 0.16, y + 0.11), (x + 0.24, y + 0.23), (x + 0.32, y + 0.11)], fill="white", color="ink", width=0.8)
    x = XS[1]                                                                  # 5, marks that miss an arrow
    c.segment((x - 0.6, y + 0.12), (x + 0.6, y + 0.12), width=1.0)
    for i in range(5):
        c.segment((x - 0.56 + 0.28 * i, y + 0.12), (x - 0.56 + 0.28 * i, y + 0.27), width=0.9)
    c.arrow((x - 0.06, y + 0.62), (x - 0.06, y + 0.14), color="accent", width=1.4)
    x = XS[2]                                                                  # 6, a box that spills
    c.path([(x - 0.27, y + 0.36), (x - 0.27, y), (x + 0.27, y), (x + 0.27, y + 0.36)], fill="white", width=1.2)
    for j in range(4):
        for i in range(6):
            c.circle((x - 0.2 + 0.08 * i, y + 0.055 + 0.08 * j), 0.032, fill="ink", color=None)
    for dx, dy in ((-0.12, 0.38), (-0.03, 0.39), (0.06, 0.38), (0.14, 0.4), (0.02, 0.47), (0.22, 0.44), (0.32, 0.4),
                   (0.38, 0.27), (0.42, 0.12), (0.5, 0.03), (-0.33, 0.38), (-0.4, 0.2)):
        c.circle((x + dx, y + dy), 0.032, fill="accent", color=None)
