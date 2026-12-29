"""F6, Chapter 10, fig:f6-10-photo-grid (07-a-photograph-is-a-grid-of-numbers.md). A leaf, its pixels, their numbers."""

from _f6_10 import THURSDAY, code, hexa, pixel, pixels, rect, say, w
from bhb.figlib import figure

W, H = w(1), 2.30
X, Y = range(17, 21), range(5, 8)


@figure("f6-10-photo-grid", size=(W, H), aspect="equal",
        alt="Three pictures from left to right. First, a green leaf on pale paper, drawn from small squares, 24 wide and 14 "
            "high, with a bite at its upper edge and two holes; a frame marks a small part. Second, this part enlarged, "
            "four by three squares, some green, some light green and some paper. Third, one green square with its three "
            "numbers, red 64, green 124, blue 54. Under the first picture, x runs to the right and y runs down.")
def photo_grid(c):
    c.view(0, W, 0, H)
    s, x0, y0 = 0.090, 0.30, 1.92
    pixels(c, x0, y0, s, range(24), range(14))
    rect(c, x0, y0 - 14 * s, x0 + 24 * s, y0, fill=None, width=0.9)
    fx, fy = x0 + X[0] * s, y0 - Y[0] * s
    rect(c, fx, fy - 3 * s, fx + 4 * s, fy, fill=None, color="ink", width=1.8)
    c.arrow((x0, 0.46), (x0 + 0.62, 0.46), width=1.1)
    code(c, x0 + 0.74, 0.46, "x")
    c.arrow((0.14, y0), (0.14, y0 - 0.62), width=1.1)
    code(c, 0.14, y0 - 0.76, "y")
    say(c, x0 + 12 * s, 2.14, "24 by 14 pixels")
    # the enlarged part
    b, u0, v0 = 0.32, 2.72, 1.76
    pixels(c, u0, v0, b, X, Y, line="white", width=0.8)
    rect(c, u0, v0 - 3 * b, u0 + 4 * b, v0, fill=None, width=1.6)
    c.segment((fx + 4 * s, fy), (u0, v0), color="muted", width=0.7)
    c.segment((fx + 4 * s, fy - 3 * s), (u0, v0 - 3 * b), color="muted", width=0.7)
    say(c, u0 + 2 * b, 2.14, "4 by 3 pixels")
    # one pixel and its numbers
    x, y = 20, 7
    assert THURSDAY[y][x] == "g" and pixel(x, y) == (64, 124, 54)
    u, v = u0 + (x - X[0]) * b, v0 - (y - Y[0]) * b
    rect(c, 4.36, 1.14, 4.98, 1.76, fill=hexa(pixel(x, y)), width=1.2)
    c.segment((u + b, v), (4.36, 1.76), color="muted", width=0.7)
    c.segment((u + b, v - b), (4.36, 1.14), color="muted", width=0.7)
    say(c, 4.67, 2.14, "one pixel")
    for i, (words, value) in enumerate(zip(("red", "green", "blue"), pixel(x, y))):
        say(c, 4.30, 0.92 - 0.21 * i, words, pos="right")
        code(c, 5.08, 0.92 - 0.21 * i, str(value), pos="left")
