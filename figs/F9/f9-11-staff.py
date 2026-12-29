"""F9, Chapter 11, fig:f9-11-staff (Section 4). Seven people of one institute, in boxes of one size."""

from _f9_11 import STRAW, rect, w, words
from bhb.figlib import figure, tint

PEOPLE = [("N. I. Vavilov", "the homes of crops", ["died in prison, 1943"]), ("G. D. Karpechenko", "hybrids", ["shot, 1941"]),
          ("G. A. Levitsky", "chromosomes", ["died in prison, 1942"]), ("L. I. Govorov", "legumes", ["died in prison, 1941"]),
          ("K. A. Flyaksberger", "wheat", ["died in prison,", "year uncertain"]),
          ("A. I. Maltsev", "weeds", ["released,", "died 1948"]), ("N. V. Kovalev", "fruit", ["exiled,", "returned to work"])]
BW, BH = 3.75, 2.7


@figure("f9-11-staff", size=(w(1), 2.05), aspect="equal",
        alt="Seven boxes of equal size with a name, a field and what followed. Vavilov, homes of crops, died in prison "
            "1943. Karpechenko, hybrids, shot 1941. Levitsky, chromosomes, died in prison 1942. Govorov, legumes, died "
            "in prison 1941. Flyaksberger, wheat, died in prison, year uncertain. Maltsev, weeds, released, died 1948. "
            "Kovalev, fruit, exiled, returned to work.")
def staff(c):
    c.view(0, 15.87, 0, 6.1)
    for k, (name, field, end) in enumerate(PEOPLE):
        x = 0.1 + 3.97 * k if k < 4 else 2.08 + 3.97 * (k - 4)
        y = 3.25 if k < 4 else 0.15
        rect(c, x, y, x + BW, y + BH, width=0.9)
        rect(c, x, y + BH - 0.72, x + BW, y + BH, fill=tint(STRAW, 0.65), width=0.9)
        words(c, x + BW / 2, y + BH - 0.36, [name], color="ink")
        words(c, x + BW / 2, y + 1.52, [field], color="ink")
        words(c, x + BW / 2, y + 0.6, end)
