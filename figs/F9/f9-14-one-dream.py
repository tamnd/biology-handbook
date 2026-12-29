"""F9, Chapter 14, fig:f9-14-one-dream. One night, its date in doubt, and the prints and memories around it."""

from _f9_14 import CODE, box, rect, scale, w, words  # noqa: F401
from bhb.figlib import figure

AXIS = 3.1
at = scale(0.9, 15.0, 1900, 2000)
PRINTS = [(1907, "Dixon", "", 1.75), (1921, "Loewi's", "paper", 4.6), (1960, "Loewi's", "story", 8.3), (1962, "Dale's", "memory", 11.0),
          (1991, "Davenport", "", 13.75)]


@figure("f9-14-one-dream", size=(w(1), 2.45), aspect="equal",
        alt="A time line to scale from 1900 to 2000. Dots mark prints: Dixon 1907, Loewi's paper 1921, Loewi's "
            "story 1960, Dale's memory 1962, Davenport 1991. A short bar marks the night, 1920 or 1921. Dashed "
            "arrows run from 1960 and 1962 back to the bar.")
def one_dream(c):
    c.view(0, 15.87, 0, 7.35)
    c.segment((at(1900), AXIS), (at(2000), AXIS), color="ink", width=1.2)
    for y in range(1900, 2001, 20):
        c.segment((at(y), AXIS), (at(y), AXIS - 0.18), color="ink", width=1.0)
        words(c, at(y), AXIS - 0.55, [str(y)])
    # the night: a bar, because the year is in doubt
    rect(c, at(1920), 1.6, at(1922), 2.15, fill="accent", color="accent")
    for year, name, more, x in PRINTS:
        lines = [name, str(year)] if not more else [name, more, str(year)]
        c.segment((at(year), AXIS), (x, 5.3), color="muted", width=0.9)
        box(c, x, 6.15, 2.3, 1.7, lines, color="ink")
        c.circle((at(year), AXIS), 0.13, color="ink", width=0.8, fill="ink")
    # the memories reach back, below the scale
    for year, dy in ((1960, 1.5), (1962, 2.1)):
        c.path([(at(year), AXIS - 0.95), (at(year), AXIS - 0.95 - dy), (at(1921), AXIS - 0.95 - dy)], color="muted", width=1.2, dash="dashed")
    c.path([(at(1921), AXIS - 2.1 - 0.95), (at(1921), 1.55)], color="muted", width=1.2, dash="dashed", arrow="->")
    words(c, 1.95, 1.05, ["the night", "1920 or 1921"], color="ink")
