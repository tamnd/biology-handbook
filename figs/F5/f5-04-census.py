"""F5, Chapter 4, fig:f5-04-census (06-forecasts-that-failed.md). The people of the United States and the curve that
Pearl and Reed drew in 1920."""

import math

from _f5_04 import CODE, axes, census, line, marks, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 3.0)


def curve(year):
    """The curve of the paper of 1920, in millions."""
    return 197.27 / (1 + 67.32 * math.exp(-0.0313395 * (year - 1780)))


@figure("f5-04-census", size=SIZE,
        alt="A graph of people in the United States in millions, from 0 to 350, against the years 1780 to 2030. Thirteen"
            " filled dots, from 3.9 in 1790 to 92 in 1910, lie on an S-shaped curve. The curve goes on as a dashed line"
            " and levels off below a thin line at 197 million, the ceiling of 1920. Hollow dots after 1910 lie on the"
            " dashed line until 1950, at 151 million, and then rise above it to 329 million in 2020.")
def people(c):
    sheet(c, *SIZE)
    f = axes(c, (1780, 2030), (0, 350), (0.45, 0.5, 4.95, 2.55), marks(1800, 1850, 1900, 1950, 2000),
             marks(*range(0, 351, 50)), "year", "people, millions")
    c.segment(f(1780, 197.27), f(2030, 197.27), color="muted", width=0.6)
    c.segment(f(1920, 0), f(1920, 235), color="muted", width=0.6)
    line(c, f, curve, 1780, 1920, color="accent", width=1.3)
    line(c, f, curve, 1920, 2030, color="accent", width=1.1, dash="dashed")
    for year, n, _, fit in census():
        c.point(f(year, n), r=1.7, hollow=not fit)
    words(c, *f(1783, 212), "the ceiling of 1920", pos="right")
    words(c, *f(1925, 16), "the forecast begins", pos="right")
    words(c, *f(1984, 268), "later counts", pos="left")
    words(c, *f(1868, 75), "counts before 1920", pos="left")
