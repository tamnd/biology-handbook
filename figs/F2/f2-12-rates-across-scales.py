"""F2, Chapter 12, fig:rates-across-scales. A log ladder of reaction times, from a vibrating bond to a diamond."""

from _f2_12 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure

STEP = 0.092                  # inches for a factor of ten
TICKS = [(-15, r"$10^{-15}$ s"), (-12, r"$10^{-12}$ s"), (-9, r"$10^{-9}$ s"), (-6, r"$10^{-6}$ s"), (-3, r"$10^{-3}$ s"), (0, "1 s"),
         (4.94, "a day"), (7.5, "a year"), (10.5, "1000 years"), (13.5, "a million years"), (16.5, "a billion years")]
MARKS = [(-15, -15, "a bond vibrates, about a femtosecond"), (-3, -3.6, "a step of an enzyme, about a millisecond"),
         (-2.5, -1.4, "a nerve signal, milliseconds"), (4.94, 4.6, "milk sours, about a day"),
         (7.0, 7.0, "iron rusts, months to years"), (11.2, 11.2, "radioactive carbon decays, thousands of years"),
         (18.6, 18.6, "diamond turns to graphite, far longer than the age of the Earth")]


@figure("f2-12-rates-across-scales", size=(w(1), 3.55),
        alt="A tall ladder of reaction times on a logarithmic scale, from a millionth of a billionth of a second at"
            " the bottom to beyond a billion years at the top, each step a factor of a thousand or so. Marks from the"
            " bottom up: a bond vibrating, about a femtosecond; a step of an enzyme, about a millisecond; a nerve"
            " signal, milliseconds; milk souring, about a day; iron rusting, months to years; radioactive carbon"
            " decaying, thousands of years; diamond turning to graphite, far longer than the age of the Earth. A note"
            " beside the ladder says a higher barrier moves a reaction up the ladder.")
def rates_across_scales(c):
    c.arrow((0, -15.8 * STEP), (0, 20.2 * STEP), width=0.9)
    c.text((0, 20.5 * STEP), "time", pos="above")
    for p, words in TICKS:
        c.tick((0, p * STEP), (1, 0))
        c.text((-0.04, p * STEP), words, pos="left", color="muted")
    for p, row, words in MARKS:
        c.point((0, p * STEP), color="accent", r=2.6)
        c.path([(0.05, p * STEP), (0.2, row * STEP)], color="muted", width=0.7)
        c.text((0.21, row * STEP), words, pos="right")
    c.arrow((3.0, -11.5 * STEP), (3.0, 3.5 * STEP), color="accent", width=1.4)
    lines(c, (3.08, -7.5 * STEP), r"a higher barrier\\moves a reaction\\up the ladder", pos="right", align="left", color="accent")
