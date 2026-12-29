"""A2, Chapter 10, fig:a2-10-opening-plate (index.md). One person and three cubes of blood at one scale."""

from _a2_10 import DARK, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure, tint

W, H = w(1), 3.30
M = 1.12             # inches for one metre
BASE = 0.50
SIDES = (tint("energy", 0.18), tint("energy", 0.36), tint("energy", 0.02))


def cube(c, x, a):
    """A cube with the edge a (in metres), its left edge at x."""
    s, d = a * M, a * M * 0.21
    y = BASE
    c.polygon([(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], fill=SIDES[1], color="ink", width=0.9)
    c.polygon([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], fill=SIDES[2], color="ink", width=0.9)
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=DARK, color="ink", width=0.9)
    return x + s / 2


@figure("a2-10-opening-plate", size=(W, H), aspect="equal",
        alt="A person stands beside three cubes, all drawn at one scale. The smallest cube is 17 centimetres high and holds the blood of one body, 5.3 litres. The middle "
            "cube is 56 centimetres high, reaches the knee, and holds 180 litres. The largest cube is 1.93 metres high, taller than the person, and holds 7,200 litres.")
def plate(c):
    c.view(0, W, 0, H)
    c.segment((0.02, BASE), (W - 0.02, BASE), color="muted", width=1.2)
    b = Body(c, view="front", at=(0.42, BASE), s=1.76 * M / 1719)
    b.draw("surface/skin", fill=TONE["skin"], width=0.9)
    for x, a, name, words in ((0.94, 0.174, "5.3 L", "one body"), (1.55, 0.565, "180 L", "Harvey, at least"), (2.52, 1.93, "7,200 L", "our numbers")):
        m = cube(c, x, a)
        say(c, m, BASE - 0.13, name)
        say(c, m, BASE - 0.34, words)
    say(c, 0.42, BASE - 0.13, "1.76 m")
