"""B1, Chapter 6, fig:b1-06-doubling-times (section 7). Doubling times from ten minutes to more than a hundred years."""

import math

from _b1_06 import CODE, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.3
HOUR, DAY, YEAR = 60, 1440, 525960
ROWS = [(r"\emph{Vibrio natriegens}", 9.8, None), (r"\emph{E. coli} in rich broth", 20, None), ("baker's yeast", 85.8, None),
        (r"\emph{Colwellia} at 14 °C", 177.7, None), (r"\emph{Prochlorococcus} in the sea", DAY, None),
        (r"\emph{Planococcus} at $-15$ °C", 50 * DAY, None), ("methane eaters in sea mud", 7 * YEAR / 12, None),
        ("cells deep below the sea floor", 3 * YEAR / 12, 100 * YEAR)]
TICKS = [(1, "1 min"), (HOUR, "1 h"), (DAY, "1 day"), (YEAR / 12, "1 month"), (YEAR, "1 year"), (100 * YEAR, "100 years")]
X0, X1 = 2.10, W - 0.32
Y0, STEP = 0.48, 0.325


def at(t):
    return X0 + (X1 - X0) * math.log10(t) / math.log10(100 * YEAR)


@figure("b1-06-doubling-times", size=(W, H), aspect="equal",
        alt="A chart with a time axis at the bottom that goes from one minute to a hundred years, each step ten times the last, with marks at a minute, an hour, a "
            "day, a month, a year and a hundred years. Eight rows with a dot each, from fast to slow: Vibrio natriegens 10 minutes; Escherichia coli in rich broth "
            "20 minutes; baker's yeast 86 minutes; Colwellia at 14 degrees 3 hours; Prochlorococcus in the sea one day; Planococcus at minus 15 degrees 50 days; "
            "methane eaters in sea mud 7 months; and, as a bar, cells deep below the sea floor from several months to more than 100 years.")
def times(c):
    c.view(0, W, 0, H)
    top = Y0 + STEP * 8.35
    for t, word in TICKS:
        c.segment((at(t), Y0), (at(t), top), color="light", width=0.8)
        c.tick((at(t), Y0), (0, 1))
        low = word in ("1 month",)
        c.text((at(t), Y0 - (0.34 if low else 0.16)), word, size="footnotesize", tick=True)
    c.segment((X0, Y0), (X1 + 0.10, Y0), color="ink", width=1.0)
    for k, (name, t, end) in enumerate(ROWS):
        y = Y0 + STEP * (7.75 - k)
        c.text((X0 - 0.10, y), name, pos="left")
        if end:
            c.path([(at(t), y), (at(end), y)], color="accent", width=4.0)
            c.arrow((at(end), y), (X1 + 0.24, y), color="accent", width=1.8)
        else:
            c.path([(X0, y), (at(t), y)], color="light", width=1.0)
            c.point((at(t), y), color="accent", r=3.2)
