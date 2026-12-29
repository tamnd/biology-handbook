"""F5, Chapter 4, fig:f5-04-dish-strip (01-when-the-dish-fills.md). The rule of the free share in four dishes."""

from _f5_04 import CODE, dish, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.05)
R, K = 0.4, 200


@figure("f5-04-dish-strip", size=SIZE,
        alt="Four round dishes in a row, filled with small green discs, with numbers under each. Dish 1: 10 fronds, free"
            " 0.95, each 0.38, dish 3.8. Dish 2: 60 fronds, free 0.70, each 0.28, dish 16.8. Dish 3: 140 fronds, free"
            " 0.30, each 0.12, dish 16.8. Dish 4: 200 fronds, free 0, each 0, dish 0.")
def strip(c):
    sheet(c, *SIZE)
    rows = (0.76, 0.56, 0.32, 0.12)
    for y, name in zip(rows, ("fronds", "free share", "each frond, per day", "the dish, per day")):
        words(c, 0.02, y, name, pos="right")
    for k, n in enumerate((10, 60, 140, 200)):
        x = 1.84 + 0.95 * k
        free = 1 - n / K
        dish(c, x, 1.4, 0.4, n)
        for y, text in zip(rows, (str(n), f"{free:.2f}" if free else "0", f"{R * free:.2f}" if free else "0",
                                  f"{R * n * free:.1f}" if free else "0")):
            words(c, x, y, text)
    c.segment((0.02, 0.44), (5.1, 0.44), color="light", width=0.6)
