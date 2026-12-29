"""M1, Chapter 15, fig:m1-15-pineapple-cups. Fifteen cups of gelatin after a night in the fridge: made-up scores."""

import math

from _m1_15 import Part, inch
from bhb.figlib import BACK, FILL, MAIN, figure, tint

KINDS = (("fresh pineapple", (0, 0, 0, 1, 1), True), ("cooked pineapple", (2, 3, 3, 3, 3), True),
         ("water", (3, 3, 3, 3, 3), False))
JELLY, FRUIT = "water", "series2"
TILT = math.radians(38)


def turn(p):
    x, y = p
    return (x * math.cos(TILT) + y * math.sin(TILT), -x * math.sin(TILT) + y * math.cos(TILT))


def cup(c, firm, fruit):
    """A cup that leans to the right. A firm jelly keeps its flat top across the cup; a liquid has a level top."""
    low, high = 0.26, 0.40  # half the width of the cup at the bottom and at the rim, 0.66 above it
    wall = [(-high, 0.66), (-low, 0.0), (low, 0.0), (high, 0.66)]

    def edge(side, y):
        return (side * (low + (high - low) * y / 0.66), y)

    if firm:
        fill = [edge(-1, 0.42), edge(-1, 0.0), edge(1, 0.0), edge(1, 0.42)]
    else:  # level from the rim on the low side to the other wall
        rim = turn(edge(1, 0.655))
        y = next(v / 1000 for v in range(661) if turn(edge(-1, v / 1000))[1] >= rim[1])
        fill = [edge(-1, y), edge(-1, 0.0), edge(1, 0.0), edge(1, 0.655)]
    c.path([turn(p) for p in fill], closed=True, color=JELLY, width=0.7, fill=tint(JELLY, 0.68), layer=BACK)
    if fruit:
        for x, y in (((-0.13, 0.12), (0.10, 0.10), (0.0, 0.29), (0.20, 0.30)) if firm else
                     ((-0.02, 0.09), (0.15, 0.13), (0.03, 0.30), (0.20, 0.33))):
            d = 0.055
            c.path([turn((x + a * d, y + b * d)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True,
                   color="ink", width=0.6, fill=tint(FRUIT, 0.3), layer=FILL)
    c.path([turn(p) for p in wall], color="ink", width=1.3, layer=MAIN)


@figure("m1-15-pineapple-cups", size=(5.29, 3.3),
        alt="Above, three tilted cups. Fresh: the liquid runs to the rim, with cubes of fruit in it. Cooked: the jelly"
            " keeps its place in the tilted cup, with cubes of fruit in it. Water: the jelly keeps its place. Below, a"
            " dot graph of the firmness from 0 to 3 with five dots for each kind: fresh 0, 0, 0, 1, 1; cooked 2, 3, 3,"
            " 3, 3; water 3, 3, 3, 3, 3.")
def draw(c):
    inch(c)
    w, h = 4.6, 1.2
    c.path([(0, h + 0.1), (0, -0.12), (w, -0.12)], color="ink", width=0.8)
    for v in range(4):
        c.path([(-0.05, v * h / 3), (0, v * h / 3)], color="ink", width=0.8)
        c.text((-0.08, v * h / 3), str(v), pos="left", gap=0)
    c.text((0, h + 0.15), "firmness", pos="above", size="small", gap=0)
    for i, (word, scores, fruit) in enumerate(KINDS):
        x = 0.85 + 1.48 * i
        cup(Part(c, (x - 0.18, 1.90)), word != "fresh pineapple", fruit)
        for v in set(scores):
            n = scores.count(v)
            for k in range(n):
                c.circle((x + (k - (n - 1) / 2) * 0.17, v * h / 3), 0.062, fill=tint("series1", 0.35), color="ink",
                         width=0.6)
        c.text((x, -0.18), word, pos="below", size="small", gap=0)
