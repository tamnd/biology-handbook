"""F6, Chapter 10, fig:f6-10-summary (summary.md). From numbers to a picture, and from a picture to numbers."""

from _f6_10 import card, code, cup, hexa, mark, rect, say, w
from bhb.figlib import figure

W, H = w(1), 3.20


@figure("f6-10-summary", size=(W, H), aspect="equal",
        alt="Two rows with arrows. The upper row goes from left to right, from numbers to a picture: a card with 181 mm and "
            "3,750 g, then an axis with a dot at its share of the way, then a small scatter plot with a circle, a square "
            "and a triangle and with units on both axes. The lower row goes from right to left, from a picture to numbers: "
            "a cup of blue dye with a small square, then a grid of pixels, then a calibration line with a dashed way down "
            "to a number.")
def summary(c):
    c.view(0, W, 0, H)
    # the upper row
    y = 2.28
    say(c, 0.04, 3.06, r"\textbf{from numbers to a picture}", pos="right")
    card(c, 0.56, y + 0.18, 0.86, "181 mm")
    card(c, 0.56, y - 0.18, 0.86, "3,750 g")
    c.arrow((1.10, y), (1.50, y), width=1.8)
    a, b = 1.72, 3.02
    p = a + 11 / 65 * (b - a)
    c.segment((a, y), (b, y), color="ink", width=1.1)
    for i in range(14):
        v = a + i / 13 * (b - a)
        c.segment((v, y), (v, y - (0.09 if i % 2 == 0 else 0.05)), color="ink", width=0.8)
    mark(c, p, y, "Adelie", 0.075, width=1.0)
    code(c, a, y - 0.22, "170")
    code(c, b, y - 0.22, "235")
    say(c, (a + b) / 2, y + 0.32, "a share of the way")
    c.arrow((3.22, y), (3.56, y), width=1.8)
    x0, y0 = 3.92, 1.92
    c.arrow((x0, y0), (5.20, y0), width=1.0)
    c.arrow((x0, y0), (x0, 2.92), width=1.0)
    say(c, x0 - 0.06, 2.84, "g", pos="left")
    say(c, 5.12, y0 - 0.13, "mm")
    for kind, dx, dy in (("Adelie", 0.17, 0.26), ("Adelie", 0.32, 0.18), ("Adelie", 0.40, 0.42), ("Chinstrap", 0.46, 0.27), ("Chinstrap", 0.58, 0.40), ("Chinstrap", 0.31, 0.32), ("Gentoo", 0.76, 0.56), ("Gentoo", 0.92, 0.72), ("Gentoo", 1.05, 0.86), ("Gentoo", 0.98, 0.58)):
        mark(c, x0 + dx, y0 + dy, kind, 0.055, width=0.8)
    c.segment((0.04, 1.60), (W - 0.04, 1.60), color="light", width=0.8)
    # the lower row
    y = 0.66
    say(c, W - 0.04, 1.42, r"\textbf{from a picture to numbers}", pos="left")
    cup(c, 4.72, y, 0.40, 4.92)
    c.arrow((4.22, y), (3.86, y), width=1.8)
    for i in range(8):
        for j in range(8):
            d = (7 * i + 5 * j) % 9 - 4
            n = 4.92
            u, v = 2.72 + i * 0.12, y - 0.48 + j * 0.12
            rect(c, u, v, u + 0.12, v + 0.12, fill=hexa((238 * 10 ** (-0.060 * n) + 3 * d, 238 * 10 ** (-0.022 * n) + 3 * d, 235 * 10 ** (-0.004 * n) + 3 * d)), color="white", width=0.5)
    c.arrow((2.52, y), (2.14, y), width=1.8)
    x0, y0 = 0.62, 0.30
    c.arrow((x0, y0), (1.96, y0), width=1.0)
    c.arrow((x0, y0), (x0, 1.20), width=1.0)
    c.segment((x0, y0), (x0 + 1.18, y0 + 0.76), color="series1", width=1.6)
    for f in (0, 0.25, 0.5, 0.75, 1.0):
        c.circle((x0 + 1.12 * f, y0 + 0.722 * f), 0.045, n=26, fill="series1", color="ink", width=0.5)
    f = 0.615
    c.path([(x0, y0 + 0.722 * f), (x0 + 1.12 * f, y0 + 0.722 * f), (x0 + 1.12 * f, y0)], color="ink", width=1.1, dash="dashed")
    say(c, x0 + 1.12 * f, 0.13, "4.92")
