"""E4, Chapter 13, fig:e4-13-time-tree (01-an-ash-bed-and-the-first-dinosaurs.md). How long the groups of the chapter are known. Bars start at the finds
that the chapter names; the thin lines at the left are inferred. Periods after the International Chronostratigraphic Chart (ics2026)."""

from _e4_13 import CENO, CODE, CRETA, JURA, TRIAS, box, lead, periods, say, tint, ticks, w, when  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.58
at = when(0.3, 5.12, 252, 0)
STEP = 0.385
TOP = 3.09


@figure("e4-13-time-tree", size=(W, H), aspect="equal",
        alt="A chart of time from 252 million years ago to today with bars for crocodile line, pterosaurs, dinosaurs, birds, ichthyosaurs, line of mammals and flowering plants. The first four are joined as one tree.")
def tree(c):
    c.view(0, W, 0, H)
    periods(c, at, 0.45, 3.3, [("Triassic", 251.9, 201.4, TRIAS), ("Jurassic", 201.4, 143.1, JURA), ("Cretaceous", 143.1, 66, CRETA), ("Cenozoic", 66, 0, CENO)], 3.44)
    c.segment((at(66), 0.45), (at(66), 3.3), color="ink", width=0.8, dash="dashed")
    y = lambda k: TOP - 0.13 - STEP * k  # noqa: E731
    rows = [("crocodile line", 230, 0, 0, "series1"), ("pterosaurs", 210, 66, 1, "series1"), ("dinosaurs", 230, 66, 2, "series1"), ("birds", 150, 0, 3, "series1"),
            ("ichthyosaurs", 250, 105, 4, "series2"), ("line of mammals", 225, 0, 5, "series4"), ("flowering plants", 135, 0, 6, "series3")]
    # inferred lines
    a, b = at(246), at(239)
    lead(c, (at(230), y(0)), (a, y(0)), (a, y(1.5)), (b, y(1.5)), width=0.9)
    lead(c, (at(210), y(1)), (b, y(1)), (b, y(2)), (at(230), y(2)), width=0.9)
    lead(c, (at(150), y(2)), (at(150), y(3)), width=0.9)
    for words, start, end, k, color in rows:
        box(c, at(start), at(end), y(k) - 0.05, y(k) + 0.05, tint(color, 0.25), "ink", 0.7)
        say(c, at(start) - 0.02, y(k) + 0.155, words, pos="right")
    k = 4
    box(c, at(106), at(100), y(k) - 0.07, y(k) + 0.07, CRETA)
    c.path([(at(106), y(k) + 0.05), (at(92), y(k) + 0.05), (at(92), y(k) - 0.05), (at(106), y(k) - 0.05)], color="ink", width=0.8, dash="dashed")
    ticks(c, at, 0.45, [250, 200, 150, 100, 50, 0], words_y=0.09)
