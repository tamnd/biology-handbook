"""L5, Chapter 9, fig:l5-09-river-counts (06-three-questions-for-one-sign.md). The names "otter" at two rivers.

The counts come from the rates of error in the text: 0.63 of the otter prints and 0.26 of the similar prints get the name."""

from _l5_09 import head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.35
UNIT, COLS, BOX = 5, 10, 0.18
RIGHT, WRONG = tint("ink", 0.18), tint("rna", 0.62)
RIVERS = [("River A, few otters", 100, 900), ("River B, many otters", 500, 500)]


@figure("l5-09-river-counts", size=(W, H), aspect="equal",
        alt="Two panels of small squares for the prints called otter. River A: 63 right and 234 wrong. River B: 315 right and 130 wrong.")
def river_counts(c):
    c.view(0, W, 0, H)
    for x0, (name, otters, others) in zip((0.22, 3.02), RIVERS, strict=True):
        good, bad = round(0.63 * otters), round(0.26 * others)
        n, m = round(good / UNIT), round(bad / UNIT)
        head(c, x0, H - 0.13, name, pos="right")
        for k in range(n + m):
            x, y = x0 + BOX * (k % COLS), H - 0.48 - BOX * (k // COLS)
            c.polygon([(x, y), (x + BOX - 0.03, y), (x + BOX - 0.03, y + BOX - 0.03), (x, y + BOX - 0.03)], fill=RIGHT if k < n else WRONG, color=None)
        for x, words, fill in ((x0, f"{good} right", RIGHT), (x0 + 0.98, f"{bad} wrong", WRONG)):
            c.polygon([(x, 0.08), (x + 0.15, 0.08), (x + 0.15, 0.23), (x, 0.23)], fill=fill, color=None)
            say(c, x + 0.18, 0.155, words, pos="right")
