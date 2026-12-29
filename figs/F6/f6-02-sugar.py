"""F6, Chapter 2, fig:f6-02-sugar. A cup of 250 mL, 5 g and 5000 g of sugar, to one scale. Lengths in cm. Loose sugar
has about 0.85 g in each cm3, a value for the drawing."""

from _f6_02 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(0.95), 2.75)
LOOSE = 0.85                                    # g/cm3
SIDE = {m: (m / LOOSE) ** (1 / 3) for m in (5, 5000)}
CUP_HIGH, CUP_WIDE = 8.0, 7.4                   # cm; filled to 6.0 cm it holds about 250 mL
INCH = 0.105                                    # inches for each cm
assert 1.7 < SIDE[5] < 1.9 and 17.5 < SIDE[5000] < 18.5
assert 240 < 3.1416 * (CUP_WIDE / 2 - 0.05) ** 2 * 5.9 < 260


def cube(c, x, y, side, color):
    s = side * INCH
    d = 0.32 * s
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill="white", color=color, width=1.1)
    c.polygon([(x, y + s), (x + d, y + s + 0.6 * d), (x + s + d, y + s + 0.6 * d), (x + s, y + s)],
              fill=tint("ink", 0.93), color=color, width=1.1)
    c.polygon([(x + s, y), (x + s + d, y + 0.6 * d), (x + s + d, y + s + 0.6 * d), (x + s, y + s)],
              fill=tint("ink", 0.82), color=color, width=1.1)
    return x + (s + d) / 2


@figure("f6-02-sugar", size=SIZE, aspect="equal",
        alt="Three things drawn to one scale. On the left a cup of 250 millilitres. In the middle a tiny cube of sugar"
            " beside it, with the label 5 g. On the right a block of sugar that is more than twice as tall as the cup,"
            " with the label 5000 g.")
def sugar(c):
    sheet(c, *SIZE)
    y, h, r = 0.32, CUP_HIGH * INCH, CUP_WIDE * INCH / 2
    c.segment((0.02, y), (4.9, y), color="muted", width=0.8)
    x = 0.62
    c.polygon([(x - r, y), (x + r, y), (x + r, y + 6 * INCH), (x - r, y + 6 * INCH)], fill=tint("ink", 0.86), color=None)
    c.path([(x - r, y + h), (x - r, y), (x + r, y), (x + r, y + h)], width=1.4)
    c.arc((x + r, y + 0.52 * h), 0.2, -90, 90, width=1.4)
    words(c, x, 0.14, "a cup, 250 mL")
    m = cube(c, 1.72, y, SIDE[5], "accent")
    words(c, m, 0.14, "5 g")
    m = cube(c, 2.4, y, SIDE[5000], "ink")
    words(c, m, 0.14, "5000 g")
    c.segment((0.25, 2.1), (0.25 + 10 * INCH, 2.1), width=2.0)
    words(c, 0.25 + 5 * INCH, 2.26, "10 cm")
