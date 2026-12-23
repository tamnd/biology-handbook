"""F2, Chapter 12, fig:rates-across-scales. A log ladder of reaction times, from a vibrating bond to a diamond."""

from _f2_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = -15, 25            # log10 of the time in seconds
Y0, Y1 = 0.4, 3.3


def y(logs):
    return Y0 + (logs - LO) / (HI - LO) * (Y1 - Y0)


MARKS = [
    (-15, "a bond vibrating, about a femtosecond"),
    (-3, "a step of an enzyme, about a millisecond"),
    (-1.5, "a nerve signal, milliseconds"),
    (5, "milk souring, about a day"),
    (7, "iron rusting, months to years"),
    (11, "radioactive carbon, thousands of years"),
    (25, "diamond to graphite, longer than the Earth's age"),
]

TICKS = {-15: "fs", -9: "ns", -3: "ms", 3: "ks", 9: "yr", 18: "Gyr"}


@figure("f2-12-rates-across-scales", size=(w(1), 3.5), aspect="auto",
        alt="A tall ladder of reaction times on a logarithmic scale, from a millionth of a billionth of a second at"
            " the bottom to a billion years at the top, each step a factor of a thousand or so. Marks from the bottom"
            " up: a bond vibrating, about a femtosecond; a step of an enzyme, about a millisecond; a nerve signal,"
            " milliseconds; milk souring, about a day; iron rusting, months to years; radioactive carbon decaying,"
            " thousands of years; diamond turning to graphite, far longer than the age of the Earth. A note beside"
            " the ladder says a higher barrier moves a reaction up the ladder.")
def rates_across_scales(c):
    xa = 1.0
    c.arrow((xa, Y0 - 0.1), (xa, Y1 + 0.2), color="ink", width=0.8)
    c.text((xa - 0.12, Y1 + 0.25), "time", pos="left", size="footnotesize", color="ink")
    for lg, lab in TICKS.items():
        yy = y(lg)
        c.segment((xa - 0.07, yy), (xa, yy), color="ink", width=0.7)
        c.text((xa - 0.12, yy), lab, pos="left", size="scriptsize", color="mutedtext")
    # label y positions, pushed apart so lines of text do not collide
    gap = 0.30
    lys = []
    for lg, _ in MARKS:
        yy = y(lg)
        if lys and yy < lys[-1] + gap:
            yy = lys[-1] + gap
        lys.append(yy)
    xt = xa + 0.5
    for (lg, lab), ly in zip(MARKS, lys):
        yy = y(lg)
        c.point((xa, yy), color="accent", r=2.0)
        c.path([(xa + 0.08, yy), (xt - 0.08, ly)], color="muted", width=0.6)
        c.text((xt, ly), lab, pos="right", size="footnotesize", color="ink")
    # the note: a higher barrier moves a reaction up
    c.arrow((5.05, y(0)), (5.05, y(22)), color="mutedtext", width=0.8)
    c.text((5.15, y(14)), "a higher", pos="right", size="scriptsize", color="mutedtext")
    c.text((5.15, y(10)), "barrier", pos="right", size="scriptsize", color="mutedtext")
    c.text((5.15, y(6)), "moves it up", pos="right", size="scriptsize", color="mutedtext")
