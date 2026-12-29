"""F6, Chapter 10, fig:f6-10-colours (05-colours-for-every-reader.md). Three pictures for three readers.

The rainbow is there to show its faults, so its colours do not come from the palette. The middle column uses the model of
Machado and co-workers for an eye without the pigment for green.
"""

import colorsys

from _f6_10 import HUE, hexa, mark, say, w
from bhb.figlib import figure
from bhb.figlib.style import NAMES, luminance, simulate

W, H = w(1), 3.05
VISITS = [[2, 5, 9, 14, 18, 20, 19, 15, 9, 4], [1, 4, 8, 12, 17, 19, 18, 13, 8, 3], [0, 0, 1, 2, 3, 2, 1, 0, 0, 0], [1, 3, 7, 13, 16, 18, 17, 14, 7, 2], [2, 6, 11, 15, 19, 20, 18, 16, 10, 5]]


def blue(v):
    return hexa(a + v / 20 * (b - a) for a, b in ((239, 30), (246, 58), (255, 138)))


def rainbow(v):
    return hexa(255 * u for u in colorsys.hsv_to_rgb((1 - v / 20) * 240 / 360, 0.95, 0.92))


def dalton(h):
    return "#" + simulate(h, "deutan")


def grey(h):
    y = luminance(h)
    v = 255 * (12.92 * y if y <= 0.0031308 else 1.055 * y ** (1 / 2.4) - 0.055)
    return hexa((v, v, v))


@figure("f6-10-colours", size=(W, H), aspect="equal",
        alt="A table of small pictures with three rows and three columns. Columns: as drawn, as Dalton saw, and in grey. "
            "First row: a circle in blue, a square in brown and a triangle in teal; in the second and third column the "
            "colours come closer, but the three shapes stay. Second row: a grid of five days by ten hours in a rainbow "
            "scale; with changed colours and in grey, the highest and other values look alike. Third row: the same grid "
            "from pale blue to dark blue; in all three columns the middle hours of the day are darkest and the third day "
            "is pale.")
def colours(c):
    c.view(0, W, 0, H)
    side = 0.138
    for j, (words, eye) in enumerate((("as drawn", lambda h: h), ("as Dalton saw", dalton), ("in grey", grey))):
        x0 = 0.98 + 1.47 * j
        say(c, x0 + 5 * side, 2.88, words)
        for i, kind in enumerate(("Adelie", "Chinstrap", "Gentoo")):
            mark(c, x0 + (1.6 + 3.4 * i) * side, 2.42, kind, 0.145, hue=eye("#" + NAMES[HUE[kind]]), width=1.0)
        for top, scale in ((1.95, rainbow), (0.93, blue)):
            for r, row in enumerate(VISITS):
                for q, v in enumerate(row):
                    a, b = x0 + q * side, top - r * side
                    c.polygon([(a, b), (a + side, b), (a + side, b - side), (a, b - side)], fill=eye(scale(v)), color="white", width=0.5)
    say(c, 0.04, 2.42, "marks", pos="right")
    say(c, 0.04, 1.60, "rainbow", pos="right")
    say(c, 0.04, 0.58, "one blue", pos="right")
