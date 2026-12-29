"""F5, Chapter 13, fig:f5-13-opening-plate (index.md). The range of the muskrat around Prague in six years, drawn from
the open data of Shanafelt and others, and a young angelfish before and after new stripes stand between the old ones."""

from _f5_13 import CODE, angelfish, outlines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
SCALE = 0.0046                 # inches in one kilometre
MID = (1.6, 1.66)             # the place of the escape in the drawing
NAMES = {1915: (2.62, (-104, 55)), 1911: (2.4, (-52, 43)), 1909: (2.18, (-26, 14))}     # height of the word; end in km


@figure("f5-13-opening-plate", size=(W, H), aspect="equal",
        alt="Panel a, a map with six nested outlines around a dot near Prague, for 1905, 1909, 1911, 1915, 1920 and 1927,"
            " and a bar of 100 km. Panel b, a young angelfish of 2 cm with three pale stripes, and a larger one of 5 cm"
            " with three wide and three narrow stripes.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.text((0.05, 2.97), "(a)~muskrats around Prague", pos="right")
    maps = outlines()
    years = sorted(maps, reverse=True)
    for k, year in enumerate(years):
        p = [(MID[0] + a * SCALE, MID[1] + b * SCALE) for a, b in maps[year]]
        c.polygon(p, fill=tint("membrane", 0.93 - 0.115 * k), color="ink", width=0.7)
    c.circle((MID[0] + 19 * SCALE, MID[1] + 37 * SCALE), 0.035, color="ink", width=0.8, fill="white", n=16)
    for word, x, y in (("1927", 2.78, 1.42), ("1920", 1.55, 0.9)):
        c.text((x, y), word)
    for year, (y, (a, b)) in NAMES.items():
        c.text((0.0, y), str(year), pos="right")
        c.segment((0.4, y), (MID[0] + a * SCALE, MID[1] + b * SCALE), color="ink", width=0.5)
    c.segment((0.1, 0.17), (0.1 + 100 * SCALE, 0.17), color="ink", width=1.4)
    c.text((0.1 + 100 * SCALE + 0.05, 0.17), "100 km", pos="right")

    x0 = 3.45
    c.text((x0, 2.97), "(b)~a young angelfish", pos="right")
    angelfish(c, 3.85, 2.35, 0.64, (0.26, 0.47, 0.68), thick=0.06)
    c.text((4.25, 2.35), "2 cm", pos="right")
    angelfish(c, 4.35, 1.1, 1.6, (0.24, 0.45, 0.66), (0.345, 0.555, 0.765), thick=0.042, thin=0.016)
    c.text((4.35, 0.42), "5 cm")
