"""F5, Chapter 10, fig:f5-10-measles-waves (07-what-three-boxes-leave-out.md). Reported cases of measles in England and Wales
per year, 1940 to 2000."""

from _f5_10 import CODE, Plot, measles, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.6


@figure("f5-10-measles-waves", size=(W, H), aspect="equal",
        alt="Dots for the notifications of measles in England and Wales each year from 1940 to 2000, in thousands. From 1950"
            " to 1967 high and low years take turns, between 147 and 764. A line marks the vaccine of 1968. After it the"
            " dots lie between 42 and 307 and sink with the years. A second line marks the MMR vaccine of 1988. From 1989"
            " on all dots lie below 27.")
def measles_waves(c):
    c.view(0, W, 0, H)
    f = Plot(c, (1940, 2000), (0, 800), (0.45, 0.45, 5.08, 2.15))
    f.axes(range(1940, 2001, 10), (0, 200, 400, 600, 800), "year", "reported cases per year, in thousands")
    for year, words in ((1968, "vaccine"), (1988, "MMR vaccine")):
        c.segment(f(year, 0), f(year, 740), color="mutedtext", width=0.9, dash="dashed")
        f.say(year + 0.4, 690, words, color="mutedtext")
    for year, n in measles():
        if year <= 2000:
            f.dot(year, n / 1000, "accent", r=0.034)
