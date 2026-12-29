"""F7, Chapter 1, fig:f7-01-opening-plate. From the graph back to the cell, with a doubt at each arrow."""

from _f7_01 import CODE, COOL, PGK, WARM, X, ask, band, bar, frame, gel, inch, lines, mean, say, sd, tube, yeast  # noqa: F401
from bhb.figlib import figure

TOP = 1.95  # the foot of the upper row


@figure(
    "f7-01-opening-plate",
    size=(5.33, 3.55),
    alt=(
        "A graph with two dots with bars, at 1 for 25 degrees and at 3 for 37 degrees. Arrows lead from it to a "
        "pale sheet with two rows of bands, a gel, a small tube and a yeast cell. At the arrows stand four questions: "
        "is grey the same as amount, did all of it cross over, was the load equal, did all cells open."
    ))
def opening_plate(c):
    inch(c)
    # the graph on the poster
    c.rounded_rect(-0.25, TOP - 0.3, 1.0, TOP + 1.55, 0.03, fill="white", color="muted", width=0.8)
    at = frame(c, 0, TOP, 0.88, 1.18, (0, 2), (0, 4), (), (0, 1, 2, 3, 4))
    for u, v in ((0.5, COOL), (1.45, WARM)):
        x, y = at(u, mean(v))
        bar(c, x, at(u, mean(v) - sd(v))[1], at(u, mean(v) + sd(v))[1], "series1")
        c.point((x, y), color="series1", r=2.8)
    for u, one in ((0.5, "25"), (1.45, "37")):
        say(c, at(u, 0)[0], TOP - 0.14, one + " °C")
    say(c, 0.375, TOP + 1.38, "X divided by Pgk1")
    # the sheet
    sx, sy = 1.94, TOP + 0.12
    c.polygon([(sx, sy), (sx + 1.36, sy), (sx + 1.36, sy + 0.92), (sx, sy + 0.92)], fill="#F7F7F4", color="muted", width=0.8)
    for k in range(6):
        x = sx + 0.42 + 0.155 * k + (0.04 if k > 2 else 0)
        band(c, x, sy + 0.62, 0.125, X[k] / 330, "series1", 0.075)
        band(c, x, sy + 0.2, 0.125, 0.8 * PGK[k] / 110, "muted", 0.075)
    say(c, sx + 0.16, sy + 0.62, "X", color="series1")
    say(c, sx + 0.17, sy + 0.2, "Pgk1")
    say(c, sx + 0.68, sy - 0.16, "sheet")
    # the gel
    gel(c, 4.2, TOP, 0.86, 1.3)
    say(c, 4.63, TOP + 1.43, "gel")
    # the tube and the cell
    tube(c, 4.63, 0.02, 0.98, 0.6)
    say(c, 4.42, 0.12, "tube", pos="left")
    yeast(c, 1.72, 0.62, 0.56, dots=14, seed=4)
    say(c, 1.1, 0.2, "yeast cell", pos="left")
    # the way back, with its doubts
    c.arrow((1.08, TOP + 0.58), (1.86, TOP + 0.58), width=1.3)
    ask(c, 1.46, TOP + 0.58)
    lines(c, (1.46, TOP + 0.7), "Is grey|the same as|amount?", pos="above", gap=0)
    c.arrow((3.4, TOP + 0.58), (4.13, TOP + 0.58), width=1.3)
    ask(c, 3.75, TOP + 0.58)
    lines(c, (3.75, TOP + 0.7), "Did all|of it cross|over?", pos="above", gap=0)
    c.arrow((4.63, TOP - 0.06), (4.63, 1.15), width=1.3)
    ask(c, 4.63, 1.56)
    lines(c, (4.49, 1.56), "Was the load|equal?", pos="left", align="right", gap=0)
    c.arrow((4.36, 0.62), (2.62, 0.62), width=1.3)
    ask(c, 3.45, 0.62)
    lines(c, (3.45, 0.74), "Did all cells open?", pos="above", gap=0)
