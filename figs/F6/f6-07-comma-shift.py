"""F6, Chapter 7, fig:f6-07-comma-shift. Line 4 of the raw table, cut in two ways; the places count from 0."""

from _f6_07 import HOLE, RAW, code, head, rows, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.72
HIGH = 0.31


@figure("f6-07-comma-shift", size=(W, H), aspect="equal",
        alt="Two rows of boxes. In the upper row the cell Adult, 1 Egg Stage is cut into two pieces, so 18 stands "
            "under flipper and 195 under mass. In the lower row the stage is one cell, and 195 stands under "
            "flipper and 3250 under mass.")
def comma_shift(c):
    c.view(0, W, 0, H)
    line = open(RAW, encoding="utf8").read().split("\n")[3]
    cut = line.split(",")
    whole = list(rows()[2].values())
    assert cut[5:13] == ['"Adult', ' 1 Egg Stage"', "N2A1", "Yes", "2007-11-16", "40.3", "18", "195"]
    assert whole[5:13] == ["Adult, 1 Egg Stage", "N2A1", "Yes", "2007-11-16", "40.3", "18", "195", "3250"]
    right = W - 0.03
    for x0, x1 in ((right - 1.34, right - 0.68), (right - 0.68, right)):
        c.polygon([(x0 + 0.03, 0.14), (x1 - 0.03, 0.14), (x1 - 0.03, H - 0.02), (x0 + 0.03, H - 0.02)], fill=tint("ink", 0.93), color=None)
    say(c, right - 1.01, H - 0.15, "flipper")
    say(c, right - 0.34, H - 0.15, "mass")
    for y, title, words, widths, wrong in ((1.68, "cut at each comma", cut[5:13], (0.56, 0.98, 0.46, 0.38, 0.82, 0.44), True),
                                           (0.50, "the quotes keep the cell whole", ['"' + whole[5] + '"', *whole[6:13]], (1.50, 0.44, 0.35, 0.82, 0.44, 0.33), False)):
        head(c, 0.03, y + HIGH + 0.20, title, pos="right")
        widths = [*widths, 0.66, 0.68]
        x = right - sum(widths)
        for i, (word, wide) in enumerate(zip(words, widths)):
            split = wrong and i < 2
            c.polygon([(x, y), (x + wide, y), (x + wide, y + HIGH), (x, y + HIGH)], fill=HOLE if split or (not wrong and i == 0) else "white", color="ink", width=0.9)
            code(c, x + wide / 2, y + HIGH / 2, word.strip().replace('"', r"\textquotedbl{}"), color="accent" if wrong and i > 5 else "ink")
            c.text((x + wide / 2, y - 0.14), r"\strut " + str(5 + i), pos="center", color="muted")
            x += wide
