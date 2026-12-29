"""F9, Chapter 5, fig:f9-05-siccar-point. Four steps in the making of the rocks of Siccar Point (Playfair 1822)."""

import math

from _f9_05 import CODE, GREYS, SANDS, flat, smooth, stones, upright, w, words  # noqa: F401
from bhb.figlib import figure

X0, X1, WIDE = 0.15, 5.3, 7.75
WORN = [(0.0, 1.62), (0.5, 1.85), (0.95, 1.5), (1.4, 1.72), (1.75, 1.42), (2.3, 1.9), (2.7, 1.66), (3.15, 1.82),
        (3.5, 1.38), (4.0, 1.6), (4.4, 1.5), (4.8, 1.78), (5.3, 1.6)]
LOW = [(X0, smooth(WORN, X0)), *WORN[1:-1], (X1, smooth(WORN, X1))]


def sea(c, y):
    c.path([(X0 + (X1 - X0) * k / 100, y + 0.07 * math.sin(2 * math.pi * k / 100 * 7)) for k in range(101)],
           color="water", width=1.2)


def pieces(c):
    spots = [(0.98, 1.62), (1.78, 1.55), (2.02, 1.78), (3.52, 1.52), (3.75, 1.6), (4.38, 1.64)]
    stones(c, spots, r=0.13)


@figure("f9-05-siccar-point", size=(w(1), 3.1), panels=4, cols=2, aspect="equal",
        alt="Four drawings of rock. Panel a: flat grey beds under water. Panel b: the same beds almost upright. Panel c:"
            " their tops are worn to an uneven line with loose pieces on it. Panel d: flat beds of sandstone lie on the"
            " worn edge.")
def siccar(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, WIDE, 0, 3.5)
    flat(a, X0, X1, [0.1, 0.45, 0.7, 1.1, 1.35, 1.8], GREYS)
    sea(a, 3.05)
    for k in range(26):
        a.circle((0.35 + 4.6 * ((k * 0.618) % 1), 1.96 + 0.85 * ((k * 0.367 + 0.1) % 1)), 0.022 + 0.008 * (k % 3), color="muted",
                 fill="muted", width=0.4)
    a.text((5.5, 3.05), "\\strut sea", pos="right", size="footnotesize")
    words(a, 5.5, 1.0, ["mud and", "sand"], 0.46, color="ink", pos="right")
    high = [(X0 - 0.2, 2.9), (1.0, 3.05), (2.4, 3.15), (3.8, 3.05), (X1 + 0.2, 2.85)]
    upright(b, X0, X1, 0.1, high)
    words(b, 5.5, 1.6, ["hard rock,", "turned"], 0.46, color="ink", pos="right")
    upright(c, X0, X1, 0.1, WORN)
    c.path([(X0, smooth(high, X0)), *high[1:-1], (X1, smooth(high, X1))], color="muted", width=0.8, dash="dashed")
    pieces(c)
    words(c, 5.5, 2.85, ["worn", "away"], 0.46, color="ink", pos="right")
    words(c, 5.5, 1.6, ["loose", "pieces"], 0.46, color="ink", pos="right")
    flat(d, X0, X1, [1.6, 2.3, 2.62, 3.05, 3.3], SANDS, base=LOW)
    upright(d, X0, X1, 0.1, WORN)
    pieces(d)
    words(d, 5.5, 2.7, ["new", "sandstone"], 0.46, color="ink", pos="right")
    words(d, 5.5, 0.9, ["old rock"], 0.46, color="ink", pos="right")
    a.caption = "beds settle"
    b.caption = "they stand up"
    c.caption = "they wear down"
    d.caption = "new beds on top"
