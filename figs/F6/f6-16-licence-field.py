"""F6, Chapter 16, fig:f6-16-licence-field. One small square for each of the 1,344 records, by licence."""

from _f6_16 import say, sparrow, w
from bhb.figlib import figure, tint

W, H = w(1), 2.72
ROWS, S = 21, 0.0815


@figure("f6-16-licence-field", size=(W, H), aspect="equal",
        alt="A field of 1,344 small squares, one for each record of a tree sparrow. The first 1,263 are light and stand "
            "for CC BY. The last 81 are dark and stand for CC BY-NC. A tree sparrow stands on the field.")
def licence_field(c):
    c.view(0, W, 0, H)
    for i in range(1344):
        x, y = 0.06 + S * (i // ROWS), 1.98 - S * (i % ROWS)
        far = i >= 1263
        c.polygon([(x, y), (x + 0.78 * S, y), (x + 0.78 * S, y + 0.78 * S), (x, y + 0.78 * S)], fill="series2" if far else tint("series1", 0.55), color=None)
    say(c, 0.06, 0.13, r"1,263 records under CC BY", pos="right", color="series1")
    say(c, W - 0.04, 0.13, r"81 under CC BY-NC", pos="left", color="series2")
    sparrow(c, 2.56, 2.055, 0.64)
